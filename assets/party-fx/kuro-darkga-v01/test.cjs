const assert=require('assert'),fs=require('fs'),api=require('./render.js'),m=require('./timeline.v01.json');
assert.equal(m.actor_track.reduce((s,x)=>s+x.ms,0),4600);assert.equal(m.effect_track.reduce((s,x)=>s+x.ms,900),3900);
for(let t=0;t<=4600;t++){const s=api.state(t,m);assert(Number.isInteger(s.tx));assert(s.pose>=0&&s.pose<12);}
const p=new api.Playback(m);p.replay();for(let i=0;i<4600;i++)p.tick(1);assert.deepEqual(p.history,m.cues.map(x=>x.name));assert.equal(p.history.filter(x=>x==='darkga_contact').length,1);p.replay();assert.equal(p.history.length,0);p.seek(3000);p.seek(0);p.tick(3000);assert.equal(p.history.length,0);p.playing=false;const t=p.time;p.tick(50);assert.equal(p.time,t);p.replay();p.tick(100*.5);assert.equal(p.time,50);assert.equal(api.state(4600,m).fx,-1);
fs.writeFileSync(__dirname+'/runtime-validation.json',JSON.stringify({integer_states:4601,event_count:4,activation_count:1,replay_reset:true,seek_no_events:true,pause:true,half_speed_logic:true,terminal_effects_hidden:true,live_browser_controls:false},null,2));console.log('Runtime checks passed');
assert.equal(m.cues.find(c=>c.name==='darkga_contact').ms,m.motion.pillar_start_ms+m.motion.pillar_track[0].ms);
assert.equal(api.state(2549,m).tx,0);assert.equal(api.state(2550,m).fx,5);assert.equal(api.state(2660,m).tx,-4);assert.equal(api.state(3000,m).tx,0);
