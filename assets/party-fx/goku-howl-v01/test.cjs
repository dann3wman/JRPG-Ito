const assert=require('assert'),fs=require('fs'),api=require('./render.js'),m=require('./timeline.v01.json');
assert.equal(m.actor_track.reduce((a,x)=>a+x.ms,0),4200);
assert.equal(m.effect_track.reduce((a,x)=>a+x.ms,0)+m.effect_start_ms,3300);
for(let t=0;t<=4200;t++){const s=api.state(t,m);assert(Number.isInteger(s.ax)&&Number.isInteger(s.ex)&&Number.isInteger(s.groupX));assert(s.pose>=0&&s.pose<8);}
let p=new api.Playback(m);p.replay();for(let i=0;i<4200;i++)p.tick(1);
assert.deepEqual(p.history,m.cues.map(x=>x.name));assert.equal(p.history.filter(x=>x==='attack_down').length,1);
p.replay();assert.equal(p.history.length,0);p.seek(2200);assert.equal(p.history.length,0);p.seek(0);p.tick(2200);assert.equal(p.history.length,0);
p.playing=false;let t=p.time;p.tick(200);assert.equal(p.time,t);p.replay();p.tick(100*.5);assert.equal(p.time,50);assert.equal(api.state(4200,m).fx,-1);
fs.writeFileSync(__dirname+'/runtime-validation.json',JSON.stringify({duration_ms:4200,integer_states:4201,event_count:5,attack_down_count:1,replay_reset:true,seek_no_events:true,pause:true,half_speed_logic:true,terminal_cleanup:true,live_browser_controls:fs.existsSync(__dirname+'/browser-validation.json')},null,2)+'\n');
console.log('Runtime checks pass');
