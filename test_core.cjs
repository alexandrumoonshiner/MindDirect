'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const root=path.join(__dirname,'..');
const stub={addEventListener(){}};
const sandbox={document:{querySelector(){return {...stub}},addEventListener(){}},window:stub,console,crypto:require('node:crypto').webcrypto,Date,JSON,Intl};
// Load the production functions without booting the browser-dependent PWA.
const source=fs.readFileSync(path.join(root,'app.js'),'utf8').replace(/\ninit\(\);\n\}\)\(\);\s*$/,'\nglobalThis.core={level,score,nextMissing,initialActive,hasAny,isComplete,validateBackup,csvCell,empty,paint,COLORS,bindGesture};\n})();');
vm.createContext(sandbox);vm.runInContext(source,sandbox);const c=sandbox.core;
assert(c,'test hook');
for(const [dx,expected] of [[0,0],[15,0],[-15,0],[16,1],[-16,-1],[43,1],[-43,-1],[44,2],[-44,-2],[79,2],[-79,-2],[80,3],[-80,-3],[200,3],[-200,-3]])assert.equal(c.level(dx),expected);
assert.equal(Object.keys(c.COLORS).length,6);
for(const [s,color] of [[-3,'#C62828'],[-2,'#DC741D'],[-1,'#F5A623'],[1,'#A3CF65'],[2,'#50A65B'],[3,'#18763C']]){const n={style:{}};c.paint(n,s);assert.equal(n.style.backgroundColor,color);assert.equal(c.score({polarity:Math.sign(s),intensity:Math.abs(s)}),s)}
const e=c.empty();assert.equal(c.initialActive(e),'S');assert.equal(c.hasAny(e),false);const v={elementId:'relations',labelSnapshot:'Relații',catalogVersion:'1.0-draft.1',polarity:-1,intensity:2};e.S=v;e.P=v;assert.equal(c.nextMissing(e,'S'),'E');assert.equal(c.nextMissing(e,'P'),'E');assert.equal(c.isComplete(e),false);e.E=v;e.R=v;assert.equal(c.nextMissing(e,'R'),null);assert.equal(c.isComplete(e),true);e.status='complete';
const backup={app:'MindDirect',schemaVersion:1,experiences:[e]};assert.equal(c.validateBackup(backup).length,1);assert.throws(()=>c.validateBackup({...backup,schemaVersion:9}));assert.throws(()=>c.validateBackup({...backup,experiences:[e,e]}));assert.throws(()=>c.validateBackup({...backup,experiences:[{...e,S:{...v,intensity:4}}]}));assert.throws(()=>c.validateBackup({...backup,experiences:[{...e,status:'partial'}]}));assert.throws(()=>c.validateBackup({...backup,experiences:[{...e,S:null}]}));assert.throws(()=>c.validateBackup({...backup,resumeId:'unknown'}));assert.equal(c.csvCell('a,"b"'),'"a,""b"""');assert.equal(c.csvCell('=2+2'),'"\'=2+2"');assert.equal(c.csvCell(-1),'"-1"');
for(const [k,name] of Object.entries({S:'stimulus',P:'perception',E:'emotion',R:'reaction'})){const cat=JSON.parse(fs.readFileSync(path.join(root,'catalogs',name+'.json')));assert.equal(cat.component,k);assert.equal(cat.elements.length,8);assert.equal(new Set(cat.elements.map(e=>e.id)).size,8);assert.equal(new Set(cat.elements.map(e=>e.label)).size,8);assert(cat.elements.every((e,i)=>e.active&&e.rank===i+1&&e.description&&e.negative&&e.positive));}
const manifest=JSON.parse(fs.readFileSync(path.join(root,'manifest.webmanifest')));assert.equal(manifest.display,'standalone');for(const i of manifest.icons)assert(fs.existsSync(path.join(root,i.src)));const sw=fs.readFileSync(path.join(root,'sw.js'),'utf8');const list=sw.match(/const ASSETS=(\[.*?\]);/)[1];for(const asset of vm.runInNewContext(list))assert(fs.existsSync(path.join(root,asset)));console.log('PASS: gesture thresholds, six colors, SPER sequence, backup validation, CSV escaping, catalogs, PWA assets.');
