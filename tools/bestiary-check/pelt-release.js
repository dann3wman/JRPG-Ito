#!/usr/bin/env node
// Exercise real Pelt planning and execution when its hound hold loses Goku.
const assert = require('node:assert/strict');
const { loadBattle } = require('../lib/load-game');
function setup(count, hold = 2) {
  const B = loadBattle({ seed:17 });
  B.run(`
    cfg.enc = 'pelt';
    G = {party:ORDER.map(makePC), active:['goku','natsu','kiri'], enemies:[], log:[], fx:{}, pending:[], hum:15, void:{ct:null}, melody:false};
    const e = makeFoe('pelt'); G.enemies.push(e); SCRIPTS.pelt.init(e);
    e.count = ${count}; e.hold = ${hold}; e.plan = planNext(e);
    const g = byId('goku'), n = byId('natsu'), k = byId('kiri');
    n.hp = Math.round(n.maxhp*.6); k.hp = k.maxhp;
    const originalPlan = e.plan;
  `);
  return B;
}
let cases = 0;
for (const count of [0,1,2,3,4,6,7,10,11]) for (const hold of [1,2]) for (const lost of ['ko','reserve','fled']) {
  const B = setup(count, hold), wear = (count + 1)%4 === 0;
  // KO, removal from the active party, and fleeing all invalidate the hound's target.
  B.run(lost === 'ko' ? 'g.hp=0; g.alive=false;' : lost === 'reserve' ? "G.active=['hisui','natsu','kiri'];" : "g.fled=true; g.alive=false; G.active=['natsu','kiri'];");
  const before = B.run('JSON.stringify(G)');
  const rand = B.ctx.__rand;
  B.ctx.__rand = () => { throw new Error('preview consumed RNG'); };
  for (let i=0; i<3; i++) {
    assert.equal(B.run('planName(e)'), wear ? 'Put On' : 'Empty Sleeve');
    assert.match(B.run('planText(e)'), wear ? /hound lets go: Put On → lowest-HP% ally/ : /hound lets go: Empty Sleeve → random ally/);
  }
  assert.equal(B.run('JSON.stringify(G)'), before);
  assert.equal(B.run('e.plan === originalPlan'), true);
  B.ctx.__rand = rand;
  B.run('execScripted(e)');
  assert.equal(B.run('e.count'), count + 1);
  assert.equal(B.run('e.last'), wear ? 'wear' : 'sleeve');
  assert.equal(B.run('e.hold'), 0);
  assert.equal(B.run('e.worn === n'), wear);
  assert.equal(B.run('!!peltOpen(e)'), wear);
  assert.equal(B.run('e.plan.skill'), (count + 2)%4 === 0 ? 'wear' : 'sleeve');
  cases++;
}
// A lethal hit through the real damage path produces the same release boundary.
{
  const B = setup(3);
  B.run('hitParty(g, 10000);');
  assert.equal(B.run('g.alive'), false);
  assert.equal(B.run('planName(e)'), 'Put On');
  B.run('execScripted(e)');
  assert.equal(B.run('e.last'), 'wear');
  assert.equal(B.run('e.worn === n'), true);
}
// Ordinary held turns still Thrash, ignore Provoke, and consume exactly two turns.
{
  const B = setup(2);
  B.run("G.active=['goku','natsu','kugai']; const guard=byId('kugai'); guard.provoke=3; g.hp=g.maxhp=10000;");
  assert.equal(B.run('planText(e)'), 'Next: Thrash → Goku');
  B.run('execScripted(e)');
  assert.equal(B.run('e.last'), 'thrash'); assert.equal(B.run('e.hold'), 1);
  assert.equal(B.run('guard.provoke'), 3); assert.ok(B.run('g.hp < g.maxhp'));
  B.run('execScripted(e)');
  assert.equal(B.run('e.last'), 'thrash'); assert.equal(B.run('e.hold'), 0);
  assert.equal(B.run('!!peltOpen(e)'), false);
}
// Reviving Goku before execution restores the held plan without consuming a target roll.
{
  const B = setup(3);
  B.run('g.alive=false;'); assert.equal(B.run('planName(e)'), 'Put On');
  B.run('g.alive=true;'); assert.equal(B.run('planText(e)'), 'Next: Thrash → Goku');
  B.run('execScripted(e)'); assert.equal(B.run('e.last'), 'thrash');
}
// Sleep takes precedence, does not advance the action count, and preserves turn-four Put On.
{
  const B = setup(3);
  B.run('g.alive=false; e.sleep=1;');
  assert.equal(B.run('planName(e)'), 'Asleep');
  assert.equal(B.run('planText(e)'), 'Next: Asleep (1 more of its turns)');
  B.run('execScripted(e)'); assert.equal(B.run('e.count'), 3);
  assert.equal(B.run('e.plan.skill'), 'wear');
  B.run('const wakingTarget=e.plan.target; k.hp=1; execScripted(e)'); assert.equal(B.run('e.last'), 'wear');
  assert.equal(B.run('e.worn === wakingTarget'), true);
}
// The ordinary fourth-turn fallback and Blink counterplay still work without a hold.
{
  const B = setup(3, 0);
  B.run('n.blink=true; e.plan=planNext(e); execScripted(e)');
  assert.equal(B.run('e.last'), 'wear'); assert.equal(B.run('e.worn'), null);
  assert.equal(B.run('!!peltOpen(e)'), false);
}
// Default arguments and existing custom previews retain their behavior.
{
  const B = setup(3, 0);
  assert.equal(B.run('planNext(e).skill'), 'wear');
  assert.equal(B.run('planNext(e, 3).skill'), 'sleeve');
  assert.equal(B.run('e.count'), 3);
  B.run("const t=makeFoe('tracks'); G.enemies.push(t); SCRIPTS.tracks.init(t,0); t.plan=planNext(t);");
  assert.equal(B.run('planName(t)'), 'Wait');
  assert.equal(B.run('planText(t)'), 'Next: Wait');
}
console.log(`Pelt release: ${cases} count/hold/availability cases passed; pure previews, sleep, revival, Provoke, Blink and normal hold checked.`);
