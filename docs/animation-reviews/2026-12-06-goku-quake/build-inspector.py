from pathlib import Path
import json,base64
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parents[3];out=root/'docs/animation-reviews/2026-12-06-goku-quake';src=root/'assets/party-fx/goku-quake-v01'
im=Image.open(src/'goku-casting.v01.png').convert('RGBA');t=json.loads((src/'timeline.v01.json').read_text());track=t['actor_track']
canvas=Image.new('RGB',(1152,360),(65,70,75));d=ImageDraw.Draw(canvas)
for i in range(8):
 f=im.crop((i%4*96,i//4*96,i%4*96+96,i//4*96+96));head=f.crop((28,18,76,46));bg=Image.new('RGBA',head.size,(65,70,75,255));bg.alpha_composite(head);x=i%4*288;y=i//4*180;canvas.paste(bg.convert('RGB').resize((288,168),Image.Resampling.NEAREST),(x,y+12));d.text((x+3,y),f'GQ{i+1:02} hood / face / cords',fill='white')
canvas.save(out/'goku-head-continuity.6x.png')
html='''<!doctype html><meta charset="utf-8"><title>Goku Quake frame review</title>
<style>body{font:16px system-ui;background:#222;color:#eee;max-width:950px;margin:24px auto}canvas{width:384px;height:384px;image-rendering:pixelated;border:1px solid #aaa}button,select,input{margin:8px;padding:8px}p{line-height:1.5}</style>
<h1>Goku Quake: continuity inspection</h1><p>Unchanged source. Partial review, not animation approval. Left: current exposure. Right: previous exposure for comparison. Original one-shot timing; no smoothing or interpolation.</p>
<button id="play">Play from start</button><button id="pause">Pause</button><button id="prev">Previous pose</button><button id="next">Next pose</button>
<label>Speed<select id="speed"><option value="1">Normal</option><option value="0.5">Half speed</option></select></label><label>Background<select id="bg"><option value="#3a4148">Dark</option><option value="#ddd6c5">Light</option></select></label>
<p id="status"></p><canvas id="current" width="96" height="96"></canvas> <canvas id="previous" width="96" height="96"></canvas>
<p><input id="seek" type="range" min="0" max="3600" value="0" step="1" style="width:90%"></p>
<p>One sequence: ready, brace, raise claw, extend, press, hold pressure, withdraw, settle, ready. 3600ms; terminal ready holds. Source SHA256: e7f2087312d7c409fd775312967be40a69efbea1187c32d019d3c2476437949c.</p>
<script>
const track=TRACK;const image=new Image();image.src='data:image/png;base64,IMAGE';
const $=id=>document.getElementById(id);let time=0,running=false,last=0;const starts=[];let sum=0;for(const e of track){starts.push(sum);sum+=e.ms;}
function exposure(t){let i=0;while(i+1<track.length&&t>=starts[i+1])i++;return i;}
function draw(id,frame){const c=$(id),ctx=c.getContext('2d');ctx.imageSmoothingEnabled=false;ctx.fillStyle=$('bg').value;ctx.fillRect(0,0,96,96);ctx.drawImage(image,frame%4*96,Math.floor(frame/4)*96,96,96,0,0,96,96);}
function render(){const i=exposure(time);draw('current',track[i].frame);draw('previous',track[Math.max(0,i-1)].frame);$('status').textContent=`GQ${String(track[i].frame+1).padStart(2,'0')} | exposure ${i+1}/9 | ${Math.round(time)} / 3600ms | hold ${track[i].ms}ms`;$('seek').value=time;}
function tick(now){if(running){time=Math.min(sum,time+(now-last)*Number($('speed').value));if(time===sum)running=false;render();}last=now;requestAnimationFrame(tick);}
$('play').onclick=()=>{time=0;last=performance.now();running=true;render();};$('pause').onclick=()=>running=false;
for(const [id,delta] of [['prev',-1],['next',1]])$(id).onclick=()=>{running=false;time=starts[Math.max(0,Math.min(track.length-1,exposure(time)+delta))];render();};
$('seek').oninput=()=>{running=false;time=Number($('seek').value);render();};$('bg').onchange=render;image.onload=()=>{render();requestAnimationFrame(tick);};
</script>'''.replace('TRACK',json.dumps(track)).replace('IMAGE',base64.b64encode((src/'goku-casting.v01.png').read_bytes()).decode())
(out/'goku-frame-review.html').write_text(html)
