const assert=require('assert'),fs=require('fs');
const m=require('./timeline.v01.json'),{state,Playback}=require('./render.js');
assert.equal(m.actor_track.reduce((a,b)=>a+b.ms,0),4000);
assert.equal(m.effect_start_ms+m.effect_track.reduce((a,b)=>a+b.ms,0),3150);
for(let t=0;t<=4000;t++){
 const s=state(t,m);assert(s.pose>=0&&s.pose<8);
 if(t>=3150)assert.equal(s.fx,-1);
}
assert.equal(state(1900,m).pose,5);assert.equal(state(1900,m).fx,4);
const p=new Playback(m);p.replay();p.tick(4000);
assert.deepEqual(p.history,m.cues.map(c=>c.name));assert.equal(p.playing,false);
p.seek(0);p.playing=true;p.tick(4000);assert.equal(p.history.length,4);
p.replay();assert.deepEqual(p.history,[]);assert.equal(p.time,0);
p.seek(2000);assert.deepEqual(p.history,[]);p.playing=true;p.tick(2000);
assert.deepEqual(p.history,['effect_clear','action_complete']);
p.replay();p.tick(700);p.playing=false;p.tick(500);assert.equal(p.time,700);
for(const speed of [1,.5]){
 p.replay();for(let i=0;i<600;i++){p.tick((1000/60)*speed);if(!p.playing)break;}
 assert.equal(p.time,4000);assert.equal(p.history.filter(x=>x==='counter_armed').length,1);
}
const result={track_totals:true,integer_states:4001,event_count:4,gameplay_event_count:1,counter_pose_and_effect_sync:true,seek_dispatches_events:false,replay_resets:true,pause_holds:true,normal_half_speed_logic:true,terminal_cleanup:true,ui_interactions_live_verified:false};
fs.writeFileSync(__dirname+'/runtime-validation.json',JSON.stringify(result,null,2)+'\n');console.log(result);
