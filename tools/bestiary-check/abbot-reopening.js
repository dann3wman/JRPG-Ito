#!/usr/bin/env node
const assert=require('node:assert/strict');
const {loadBattle}=require('../lib/load-game');
function setup(hp=1000,phase='p1',coffin='sealed'){
 const B=loadBattle({seed:17});
 B.run(`cfg.enc='listeners';G={party:ORDER.map(makePC),active:['kiri','hisui','natsu'],enemies:[],log:[],fx:{},pending:[],hum:25,void:{ct:null},melody:false};const e=makeFoe('abbot');G.enemies.push(e);e.hp=${hp};e.phase='${phase}';e.count=0;e.plan={skill:'chant',rule:'Every turn',ttype:'all',target:null};const c=makeFoe('listener');G.enemies.push(c);c.alive=${coffin!=='sealed'};c.coffin=${coffin==='open'};c.sealed=${coffin==='sealed'};`);
 B.ctx.__rand=()=>.99;return B;
}
const crossing=setup();crossing.run('execScripted(e);execScripted(e)');
assert.equal(crossing.run('c.alive'),true,'reopen on second phase-two action including entry');
let cases=0;
for(const hp of [999,1000,1001])for(const phase of ['p1','p2'])for(const coffin of ['sealed','open','standing']){
 const B=setup(hp,phase,coffin);
 for(let turn=1;turn<=2;turn++){
  B.run('execScripted(e)');assert.equal(B.run('e.reopen||0'),hp<=1000?turn:0);
  assert.equal(B.run('c.alive'),coffin!=='sealed'||(hp<=1000&&turn===2));
  if(coffin==='open'){assert.equal(B.run('c.coffin'),false);assert.equal(B.run('c.hp===c.maxhp'),true);}
 }
 cases++;
}
const sleep=setup();sleep.run('e.sleep=1;execScripted(e)');assert.equal(sleep.run('e.reopen||0'),0);sleep.run('execScripted(e);execScripted(e)');assert.equal(sleep.run('c.alive'),true);
const heal=setup();heal.run('execScripted(e);e.hp=1001;execScripted(e)');assert.equal(heal.run('e.reopen'),1);assert.equal(heal.run('c.alive'),false);heal.run('e.hp=1000;execScripted(e)');assert.equal(heal.run('c.alive'),true);
const sound=setup();sound.ctx.__rand=()=>.1;sound.run('G.melody=true');const before=sound.run('G.party.map(a=>a.stress).join()');sound.run('execScripted(e)');assert.equal(sound.run('G.party.map(a=>a.stress).join()'),before);assert.equal(sound.run('G.melody'),false);
const preview=setup();const state=preview.run('JSON.stringify(G)');preview.ctx.__rand=()=>{throw Error('preview RNG');};preview.run('planName(e);planText(e)');assert.equal(preview.run('JSON.stringify(G)'),state);
console.log(`Abbot reopening: ${cases} boundary/coffin cases, crossing, sleep, healing, Counter-Melody and preview purity passed.`);
