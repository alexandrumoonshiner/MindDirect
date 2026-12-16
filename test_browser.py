"""Browser smoke/integration tests. Run with a local server on port 8765."""
import json, tempfile, pathlib
from playwright.sync_api import sync_playwright, expect
URL='http://127.0.0.1:8765/'
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    context=browser.new_context(viewport={'width':390,'height':664},is_mobile=True,has_touch=True,device_scale_factor=2,accept_downloads=True)
    page=context.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(URL);expect(page.locator('.label')).to_have_count(8)
    def bounds():
        data=page.evaluate('''() => ({height:innerHeight,scroll:document.documentElement.scrollHeight,width:innerWidth,scrollWidth:document.documentElement.scrollWidth,rows:[...document.querySelectorAll('.label')].map(e=>({h:e.getBoundingClientRect().height,b:e.getBoundingClientRect().bottom})),menu:document.querySelector('.menu-button').getBoundingClientRect().bottom})''')
        assert data['scroll']<=data['height'] and data['scrollWidth']<=data['width'] and data['menu']<=data['height'],data
        return data
    for w,h in [(390,664),(375,553),(320,480),(430,850)]:
        page.set_viewport_size({'width':w,'height':h});print('Viewport',w,h,'row height',bounds()['rows'][0]['h'])
    page.set_viewport_size({'width':390,'height':664})
    page.screenshot(path='/mnt/data/MindDirect-preview.png')
    def menu(label):
        page.get_by_role('button',name='Meniu',exact=True).click();page.get_by_role('menuitem',name=label,exact=True).click()
    def move(row,dx,dy=0):
        b=row.bounding_box();x=b['x']+b['width']/2;y=b['y']+b['height']/2
        page.mouse.move(x,y);page.mouse.down();page.mouse.move(x+dx,y+dy,steps=4);return x,y
    def swipe(row,dx,dy=0):move(row,dx,dy);page.mouse.up()
    row=page.locator('.label').first
    # Palette, reversal, and cancelled gesture.
    x,y=move(row,-20);expect(row).to_have_css('background-color','rgb(245, 166, 35)')
    for dx,color in [(-55,'rgb(220, 116, 29)'),(-100,'rgb(198, 40, 40)'),(20,'rgb(163, 207, 101)'),(55,'rgb(80, 166, 91)'),(100,'rgb(24, 118, 60)')]:
        page.mouse.move(x+dx,y);expect(row).to_have_css('background-color',color)
    page.mouse.move(x,y);page.mouse.up();expect(page.locator('.sper-cell.active')).to_contain_text('Stimul')
    row.click();expect(page.locator('.sper-cell.active')).to_contain_text('Stimul')
    swipe(row,5,50);expect(page.locator('.sper-cell.active')).to_contain_text('Stimul')
    # True touch events via Chrome DevTools.
    cdp=context.new_cdp_session(page)
    b=row.bounding_box();x=b['x']+b['width']/2;y=b['y']+b['height']/2
    for t,pts in [('touchStart',[{'x':x,'y':y}]),('touchMove',[{'x':x-55,'y':y}]),('touchEnd',[])]:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    expect(page.locator('.sper-cell.active')).to_contain_text('Percepție')
    expect(page.locator('.sper-cell').first).to_contain_text('Relații')
    page.reload();expect(page.locator('.sper-cell.active')).to_contain_text('Percepție')
    swipe(page.locator('.label').first,100);expect(page.locator('.sper-cell.active')).to_contain_text('Emoție')
    # Header correction while draft.
    page.locator('.sper-cell').first.click();swipe(page.locator('.label').nth(1),20);expect(page.locator('.sper-cell.active')).to_contain_text('Emoție')
    swipe(page.locator('.label').first,-100);expect(page.locator('.sper-cell.active')).to_contain_text('Reacție')
    swipe(page.locator('.label').first,55);expect(page.get_by_role('heading',name='History')).to_be_visible();expect(page.locator('.entry')).to_have_count(1)
    page.get_by_role('button',name='Adaugă reflecție').click();page.locator('#reflection-text').fill('Test, diacritice: învăț.');page.get_by_role('button',name='Salvează',exact=True).click();expect(page.locator('.reflection')).to_have_text('Test, diacritice: învăț.')
    page.get_by_role('button',name='Editează reflecția').click();page.locator('#reflection-text').fill('Nu salva');page.get_by_role('button',name='Anulează').click();expect(page.locator('.reflection')).to_have_text('Test, diacritice: învăț.')
    page.get_by_role('button',name='Corectează SPER').click();swipe(page.locator('.label').first,-20);expect(page.get_by_role('heading',name='History')).to_be_visible();expect(page.locator('.entry')).to_have_count(1)
    menu('Captează');expect(page.locator('.label')).to_have_count(8);swipe(page.locator('.label').first,20);expect(page.locator('.sper-cell.active')).to_contain_text('Percepție');menu('History');expect(page.locator('.entry')).to_have_count(2);expect(page.locator('.entry').first).to_contain_text('Parțială')
    page.get_by_role('button',name='Continuă SPER').click();expect(page.locator('.sper-cell.active')).to_contain_text('Percepție');swipe(page.locator('.label').first,-20);expect(page.locator('.sper-cell.active')).to_contain_text('Emoție');menu('Data');expect(page.get_by_role('heading',name='Data')).to_be_visible()
    with page.expect_download() as d:page.get_by_role('button',name='Exportă CSV').click()
    assert 'S_polarity' in pathlib.Path(d.value.path()).read_text(encoding='utf-8-sig')
    with page.expect_download() as d:page.get_by_role('button',name='Exportă JSON').click()
    data=json.loads(pathlib.Path(d.value.path()).read_text());assert len(data['experiences'])==2;assert data['experiences'][0]['S']['polarity']==-1
    with tempfile.TemporaryDirectory() as tmp:
        f=pathlib.Path(tmp)/'backup.json';f.write_text(json.dumps(data));page.locator('input[type=file]').set_input_files(f);expect(page.locator('#message-text')).to_contain_text('2 duplicate identice');page.get_by_role('button',name='OK').click()
        data['experiences'][0]['reflection']='Conflict';f.write_text(json.dumps(data));page.locator('input[type=file]').set_input_files(f);expect(page.locator('#message-text')).to_contain_text('1 conflicte de ID');page.get_by_role('button',name='OK').click()
        data['experiences'][0]['id']='new-test-id';f.write_text(json.dumps(data));page.locator('input[type=file]').set_input_files(f);expect(page.locator('#message-text')).to_contain_text('1 experiențe adăugate');page.get_by_role('button',name='OK').click()
        data['experiences'][0]['S']['intensity']=9;f.write_text(json.dumps(data));page.locator('input[type=file]').set_input_files(f);expect(page.locator('#message-text')).to_contain_text('selecție S nevalidă');page.get_by_role('button',name='OK').click()
    page.evaluate('navigator.serviceWorker.ready');page.wait_for_function('navigator.serviceWorker.controller !== null');context.set_offline(True);page.reload();expect(page.locator('.label')).to_have_count(8);swipe(page.locator('.label').first,20);expect(page.locator('.sper-cell.active')).to_contain_text('Percepție');menu('History');expect(page.locator('.entry')).to_have_count(4);page.get_by_role('button',name='Adaugă reflecție').first.click();page.locator('#reflection-text').fill('Offline OK');page.get_by_role('button',name='Salvează',exact=True).click();expect(page.locator('.reflection').first).to_have_text('Offline OK');page.reload();expect(page.locator('.label')).to_have_count(8);menu('History');expect(page.locator('.reflection').first).to_have_text('Offline OK');assert not errors,errors
    print('PASS: layout, six colors, cancel, touch, SPER, correction, partial, persistence, reflection, exports, restore, offline.');browser.close()
