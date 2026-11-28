#!/usr/bin/env node
const assert = require('node:assert/strict');
const {loadBattle} = require('../lib/load-game');
function setup(copies=2, phase='p1', leap=false, air=false) {
 const B=loadBattle({seed:17});
 B.run(`cfg.enc='mirens';G={party:ORDER.map(makePC),active:['miren','kuro','natsu'],enemies:[],log:[],fx:{},pending:[],hum:25,void:{ct:null},melody:false};const e=makeFoe('mirenslot');G.enemies.push(e);for(let i=0;i<${copies};i++)G.enemies.push(makeFoe('mirencopy'));SCRIPTS.mirenslot.init(e);e.phase='${phase}';e.leap=${leap};e.count=0;e.plan=planNext(e);const c=nextCopy(e);if(c){c.air=${air};c.landOn=byId('natsu');}`);
 return B;
}
assert.equal(setup().run('planName(e)'), 'Jump', 'two-copy phase entry must preview Jump');
let cases=0;
for(const copies of [0,1,2,3,4]) for(const phase of ['p1','p2']) for(const leap of [false,true]) for(const air of [false,true]) {
 const B=setup(copies,phase,leap,air), expected=!copies?'':air?'Land':copies<=2||leap?'Jump':'Spear';
 const state=B.run('JSON.stringify(G)');B.ctx.__rand=()=>{throw Error('preview RNG');};
 assert.equal(B.run('planName(e)'),expected);
 if(copies) assert.ok(B.run('planText(e)').includes(expected));
 if(copies&&air) assert.match(B.run('planText(e)'), /Land → Natsu/);
 assert.equal(B.run('JSON.stringify(G)'),state);
 B.ctx.__rand=()=>.99;
 if(copies){B.run('execScripted(e)');assert.equal(B.run('!!c.air'),expected==='Jump');assert.equal(B.run('e.rot'),1);}
 cases++;
}
const crossing=setup(3);crossing.run('mirenCopies()[2].alive=false');assert.equal(crossing.run('planName(e)'),'Jump');
crossing.run('execScripted(e)');assert.equal(crossing.run('reachable(c)'),false);
const sleep=setup();sleep.run('e.sleep=1');assert.equal(sleep.run('planName(e)'),'Asleep');sleep.run('execScripted(e)');assert.equal(sleep.run('e.rot'),0);
const response=setup();response.run('e.ct=100;SCRIPTS.mirenslot.onPartyAct(e,byId("miren"))');assert.equal(response.run('e.ct'),1);
response.run('e.ct=100;byId("miren").airborne=true;SCRIPTS.mirenslot.onPartyAct(e,byId("miren"))');assert.equal(response.run('e.ct'),100);
console.log(`Mirens: ${cases} copy/phase/leap/air cases, live execution, copy loss, landing precedence, rotation, sleep and Miren response passed.`);
