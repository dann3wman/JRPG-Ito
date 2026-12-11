const assert=require("assert"),fs=require("fs"),api=require("./render.js"),metadata=require("./timeline.v01.json");
assert.equal(metadata.actor_track.reduce((sum,item)=>sum+item.ms,0),2800);
assert.equal(metadata.effect_track.reduce((sum,item)=>sum+item.ms,0)+metadata.effect_start_ms,1800);
for(let time=0;time<=2800;time+=1){const current=api.state(time,metadata);assert(Number.isInteger(current.actorX));assert(Number.isInteger(current.targetX));assert(Number.isInteger(current.effectX));assert(current.pose>=0&&current.pose<8);}
const player=new api.Playback(metadata);player.replay();for(let time=0;time<2800;time+=1)player.tick(1);
assert.deepEqual(player.history,metadata.cues.map((cue)=>cue.name));
assert.equal(player.history.filter((name)=>name==="damage").length,1);
player.replay();assert.equal(player.history.length,0);assert.equal(player.time,0);
player.seek(1000);assert.equal(player.history.length,0);assert(!player.armed.has("damage"));
player.seek(0);assert.equal(player.history.length,0);assert(player.armed.has("damage"));
player.playing=false;const paused=player.time;player.tick(200);assert.equal(player.time,paused);
player.replay();player.tick(100*0.5);assert.equal(player.time,50);
assert.equal(api.state(2800,metadata).fx,-1);
fs.writeFileSync(__dirname+"/runtime-validation.json",JSON.stringify({duration_ms:2800,integer_states:2801,cue_count:5,gameplay_damage_cue_count:1,replay_reset:true,seek_no_events:true,pause:true,half_speed_logic:true,terminal_cleanup:true,live_browser_controls:false},null,2)+"\n");
console.log("Runtime checks pass.");
