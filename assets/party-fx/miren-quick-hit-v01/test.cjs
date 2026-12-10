const fs=require('fs'),path=require('path'),assert=require('assert');
const P=__dirname,m=JSON.parse(fs.readFileSync(path.join(P,'timeline.v01.json'))),api=require('./render.js');
assert.equal(m.duration_ms,3800);assert.equal(m.actor_track.reduce((a,x)=>a+x.duration_ms,0),3800);
assert.equal(m.effect_track.frames.reduce((a,x)=>a+x.duration_ms,0)+m.effect_track.start_ms,m.effect_track.hide_ms);
assert.equal(m.cues.filter(c=>c.kind==='gameplay').length,1);assert.equal(m.cues.find(c=>c.kind==='gameplay').ms,1100);
for(let t=0;t<=3800;t++){const s=api.state(t,m);assert(Number.isInteger(s.ax)&&Number.isInteger(s.tx));assert(s.pose>=0&&s.pose<8);if(t>=1800)assert.equal(s.fx,-1);}
const p=new api.Playback(m);p.replay();assert.deepEqual(p.tick(1100),['dash_start','delay_applied']);assert.deepEqual(p.tick(2700),['effect_clear','action_complete']);assert.equal(p.playing,false);
p.replay();p.seek(2000);assert.deepEqual(p.tick(100),[]);assert.equal(p.history.length,0);p.replay();assert.equal(p.time,0);assert.equal(p.history.length,0);
console.log('Miren Quick Hit runtime checks passed');
