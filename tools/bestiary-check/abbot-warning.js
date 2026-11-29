#!/usr/bin/env node
const assert=require('node:assert/strict');
const {loadBattle}=require('../lib/load-game');
function setup(hp=1000,phase='p1',coffin='sealed'){
 const B=loadBattle({seed:17});
 B.run(`cfg.enc='listeners';G={party:ORDER.map(makePC),active:['kiri','hisui','natsu'],enemies:[],log:[],fx:{},pending:[],hum:25,void:{ct:null},melody:false};const e=makeFoe('abbot');G.enemies.push(e);e.hp=${hp};e.phase='${phase}';e.count=0;e.plan={skill:'chant',rule:'Every turn',ttype:'all',target:null};const c=makeFoe('listener');G.enemies.push(c);c.alive=${coffin!=='sealed'};c.coffin=${coffin==='open'};c.sealed=${coffin==='sealed'};`);
 return B;
}
assert.equal(setup().run('planName(e)'),'Phase change','must disclose pending action replacement');
let cases=0;
for(const hp of [999,1000,1001])for(const phase of ['p1','p2'])for(const coffin of ['sealed','open','standing']){
 const B=setup(hp,phase,coffin),pending=(hp<=1000?'p2':'p1')!==phase;
 const state=B.run('JSON.stringify(G)');B.ctx.__rand=()=>{throw Error('preview RNG');};
 assert.equal(B.run('planName(e)'),pending?'Phase change':'Chant');
 assert.equal(B.run('planText(e)'),pending?'Next: Phase change → Chant or Prayer Staff chosen when it acts':'Next: Chant → all');
 assert.equal(B.run('JSON.stringify(G)'),state);cases++;
}
for(const coffin of ['sealed','open','standing']){
 const B=setup(1000,'p1',coffin);B.ctx.__rand=()=>.99;B.run('execScripted(e)');assert.equal(B.run('e.last'),'staff');
 if(coffin==='open'){assert.equal(B.run('c.coffin'),false);assert.equal(B.run('c.hp===c.maxhp'),true);}
 if(coffin==='sealed')assert.equal(B.run('c.alive'),false);
}
const control=setup(1001);control.ctx.__rand=()=>.99;control.run('execScripted(e)');assert.equal(control.run('e.last'),'chant');
const heal=setup();heal.run('e.hp=1001');assert.equal(heal.run('planName(e)'),'Chant');
const sleep=setup();sleep.run('e.sleep=1');assert.equal(sleep.run('planName(e)'),'Asleep');sleep.run('execScripted(e)');assert.equal(sleep.run('e.count'),0);
const empty=setup();empty.run('e.plan=null');assert.equal(empty.run('planName(e)'),'Phase change');
const sound=setup();sound.run('G.melody=true');sound.ctx.__rand=()=>.1;const stress=sound.run('G.party.map(x=>x.stress).join()');sound.run('execScripted(e)');assert.equal(sound.run('G.party.map(x=>x.stress).join()'),stress);assert.equal(sound.run('G.melody'),false);
const reopen=setup(999,'p2');reopen.run('e.reopen=1');reopen.ctx.__rand=()=>.99;reopen.run('execScripted(e)');assert.equal(reopen.run('c.alive'),true);assert.equal(reopen.run('c.sealed'),false);
console.log(`Abbot: ${cases} boundary/coffin cases, execution, reopening, healing, sleep, empty plan, preview purity and Counter-Melody passed.`);
