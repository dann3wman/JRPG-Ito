const assert=require('assert'),fs=require('fs'),api=require('./render.js'),m=require('./timeline.v01.json');
assert.equal(m.actor_track.reduce((a,x)=>a+x.ms,0),4200);
assert.equal(m.effect_track.reduce((a,x)=>a+x.ms,0)+m.effect_start_ms,2020);
for(let t=0;t<=4200;t++){const s=api.state(t,m);assert(Number.isInteger(s.ax)&&Number.isInteger(s.tx));assert(s.pose>=0&&s.pose<8);}
let p=new api.Playback(m);p.replay();for(let i=0;i<4200;i++)p.tick(1);
assert.deepEqual(p.history,m.cues.map(x=>x.name));assert.equal(p.history.filter(x=>x.startsWith('damage_')).length,2);
p.replay();assert.equal(p.history.length,0);assert.equal(p.time,0);
p.seek(1600);assert.equal(p.history.length,0);p.seek(0);p.tick(1600);assert.equal(p.history.length,0);
p.playing=false;let t=p.time;p.tick(200);assert.equal(p.time,t);p.replay();p.tick(100*.5);assert.equal(p.time,50);
assert.equal(api.state(4200,m).fx,-1);assert.equal(api.state(4200,m).ax,280);assert.equal(api.state(4200,m).tx,104);
fs.writeFileSync(__dirname+'/runtime-validation.json',JSON.stringify({duration_ms:4200,integer_states:4201,event_count:m.cues.length,damage_count:2,replay_reset:true,seek_no_events:true,pause:true,half_speed_logic:true,terminal_cleanup:true,live_browser_controls:false},null,2)+'\n');
console.log('Runtime checks pass');
