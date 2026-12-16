# MindDirect v1.0 — One Gesture Capture

**Textul identifică. Culoarea exprimă. Gestul înregistrează.**

PWA independentă, în limba română, fără biblioteci externe, conturi, analytics sau backend. Specificația de referință: MindDirect v1.0 – Document de execuție.

## Deployment GitHub Pages

1. Creează un repository **separat**, de exemplu `minddirect`.
2. Dezarhivează pachetul și încarcă **conținutul** lui la rădăcina repository-ului (index.html, styles.css, app.js, sw.js, manifest.webmanifest, folderele catalogs și icons). Poți păstra și documentația/testele.
3. În Settings → Pages, alege Deploy from a branch, `main`, `/(root)` și Save.
4. Deschide URL-ul HTTPS afișat de GitHub Pages, în Safari pe iPhone.
5. Meniul de partajare Safari → Adăugați la ecranul principal (Add to Home Screen). Dacă iOS afișează opțiunea de deschidere ca aplicație web, las-o activă.
6. După prima încărcare online, verifică funcționarea în modul Avion. Cache-ul offline necesită finalizarea instalării service worker-ului.

Nu deschide `index.html` direct din Files prin `file://`: cataloagele sunt citite prin fetch, iar service worker necesită HTTPS (sau localhost pentru dezvoltare). Pachetul nu este publicat pe GitHub și nu conține un URL de producție.

## Utilizare

- Captarea pornește cu Stimul. Atinge o etichetă și deplasează degetul **orizontal**, fără să-l ridici. Stânga = negativ; dreapta = pozitiv. Culoarea se actualizează continuu în șase trepte discrete. Eticheta rămâne fixă. Ridică degetul pentru a salva.
- Distanța este raportată la locul inițial al atingerii. Praguri inițiale (CSS px): sub 16 = anulare; 16–43 = 1; 44–79 = 2; 80+ = 3. Întoarcerea la origine anulează; inversarea direcției inversează polaritatea. Atingerea simplă și gestul predominant vertical nu salvează.
- Următoarea componentă necompletată apare automat. Headerul SPER permite schimbarea sau corectarea componentei. După patru valori se deschide History. Orice gest valid este salvat în IndexedDB înainte de avans.
- Meniul `…` din colț permite accesarea History, Captează, Data (în funcție de pagina curentă). Ieșirea dintr-o captare cu valori către History **sau Data** închide sesiunea ca experiență parțială; ieșirea dintr-o captare goală nu creează nimic. Relansarea aplicației după întrerupere reia sesiunea existentă, dacă există.
- History: Adaugă reflecție / Editează reflecția; Continuă SPER / Corectează SPER păstrează ID-ul. Captarea completă editată revine la History după fiecare corecție; pentru mai multe corecții, se redeschide intrarea.
- Data: export CSV, backup JSON, restaurare JSON. Importul validează întregul fișier înaintea salvării, adaugă doar ID-urile noi și raportează duplicatele/conflictele; nu suprascrie înregistrările locale. Drafturile importate devin parțiale; o sesiune locală existentă rămâne prioritară.
- Alternativ, pe desktop și pentru accesibilitate cu tastatură, focalizează eticheta și apasă ←/→ pentru nivelul 1; Shift + săgeată pentru nivelul 2; Alt + săgeată pentru nivelul 3. Nu există controale suplimentare vizibile în ecranul de captare.

## Cataloage — conținut provizoriu

`catalogs/stimulus.json`, `perception.json`, `emotion.json`, `reaction.json`: fiecare are exact opt elemente active și versiunea `1.0-draft.1`. Stimul și Percepție folosesc listele discutate; Emoție și Reacție sunt propuneri bipolare, care necesită aprobare semantică. Toate conțin descriere și definiții la persoana întâi pentru fiecare polaritate. Nu sunt prezentate ca nomenclatoare finale și nu reprezintă un instrument clinic validat.

Pentru actualizare, modifică JSON-urile, păstrează ID-urile stabile dacă sensul nu se schimbă și actualizează versiunea catalogului. Crește și versiunea cache-ului în `sw.js` la fiecare release. Înregistrările vechi păstrează eticheta și versiunea de la captare. Nu schimba sensul unui ID existent fără a-i acorda o identitate nouă.

## Date și confidențialitate

Datele sunt salvate în IndexedDB în browserul/dispozitivul curent. Datele nu se sincronizează automat între dispozitive sau între Safari și aplicația instalată; disponibilitatea stocării depinde de iOS. Ștergerea datelor site-ului poate șterge istoricul. Exportă backup JSON înainte de actualizări importante și periodic. Backupul și CSV-ul nu sunt criptate; păstrează-le într-un loc sigur. CSV-ul include BOM UTF-8 și protejează câmpurile text care pot fi interpretate ca formule de spreadsheet; JSON-ul păstrează textul original.

## Testare

Local: din rădăcina pachetului, `python -m http.server 8765` și deschide `http://localhost:8765/`. `node tests/test_core.cjs` verifică praguri, paletă, secvență, validarea backupului, CSV și fișierele PWA. `python tests/test_browser.py` este un test de integrare Playwright/Chromium (necesită Python, Playwright, Chromium la `/usr/bin/chromium` și portul 8765; folosește un profil de test gol).

Rezultat la livrare: verificarea sintactică JavaScript și testele de logică au trecut. Testul browser nu a putut fi executat în mediul de dezvoltare, deoarece Chromium a blocat navigarea locală prin politica de administrator (`ERR_BLOCKED_BY_ADMINISTRATOR`). Nu a fost verificat pe iPhone fizic. Vezi `TESTARE.md` pentru acceptanța pe dispozitiv.
