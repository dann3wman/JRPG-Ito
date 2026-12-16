/* Counter renderer shared by player and exports. Native pixels and smooth light stay separate. */
(function(root){
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
const track=(t,items,start=0)=>{t-=start;if(t<0)return -1;for(const e of items){if(t<e.ms)return e.frame;t-=e.ms;}return -1;};
const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));
function state(t,m){
 t=clamp(t,0,m.duration_ms);
 return {t,pose:Math.max(0,track(t,m.actor_track)),fx:track(t,m.effect_track,m.effect_start_ms),
  brace:env(t,700,1100,2300,3150),contact:env(t,1850,1900,2020,2260),
  phase:t<550?'READY':t<1300?'BRACE':t<1850?'WARD CLOSES':t<2350?'COUNTER ARMED':t<3150?'SETTLE':'RECOVERY'};
}
function create(makeCanvas,images,m){
 const px=makeCanvas(384,216),light=makeCanvas(768,432),back=makeCanvas(384,216);
 function sprite(c,img,n,i,x,y,pivot){c.drawImage(img,(i%4)*n,Math.floor(i/4)*n,n,n,Math.round(x-pivot[0]),Math.round(y-pivot[1]),n,n);}
 function render(out,t,bg='dark',pixelOnly=false){
  const s=state(t,m),p=px.getContext('2d'),l=light.getContext('2d'),b=back.getContext('2d'),o=out.getContext('2d');
  b.fillStyle=bg==='light'?'#C4C2B4':'#101D26';b.fillRect(0,0,384,216);
  b.fillStyle=bg==='light'?'#B5B4AB':'#14242B';b.fillRect(0,183,384,33);
  b.fillStyle=bg==='light'?'#999990':'#203039';b.fillRect(16,183,352,1);
  p.clearRect(0,0,384,216);p.imageSmoothingEnabled=false;
  p.fillStyle=bg==='light'?'#8D8D86':'#0B151C';p.fillRect(220,180,32,3);
  if(s.fx>=0){p.save();p.beginPath();p.rect(0,0,384,137);p.clip();sprite(p,images.fx,128,s.fx,236,137,[64,64]);p.restore();}
  sprite(p,images.actor,96,s.pose,236,180,[48,87]);
  if(s.fx>=0){p.save();p.beginPath();p.rect(0,137,384,79);p.clip();sprite(p,images.fx,128,s.fx,236,137,[64,64]);p.restore();}
  l.clearRect(0,0,768,432);l.save();l.scale(2,2);
  function glow(x,y,r,a,inner='239,225,202',outer='119,77,66'){
   if(a<=0)return;const g=l.createRadialGradient(x,y,0,x,y,r);
   g.addColorStop(0,`rgba(${inner},${a})`);g.addColorStop(.35,`rgba(${outer},${a*.42})`);g.addColorStop(1,`rgba(${outer},0)`);
   l.fillStyle=g;l.fillRect(x-r,y-r,r*2,r*2);
  }
  glow(236,137,54,s.brace*.16);
  glow(236,137,34,s.contact*.52,'255,238,213','142,70,48');
  // Four deterministic seam sparks converge at activation, then reverse as residue.
  for(let j=0;j<4;j++){
   const angle=j*Math.PI/2+Math.PI/4,u=clamp((t-(1120+j*45))/780),v=clamp((t-2050)/700);
   if(t>=1120+j*45&&t<2750){const radius=34*(1-ease(u))+26*ease(v);glow(236+Math.cos(angle)*radius,137+Math.sin(angle)*radius*.72,3,Math.sin(Math.PI*clamp((t-1120-j*45)/1630))*.38,'224,181,142','134,57,43');}
  }
  l.restore();
  o.clearRect(0,0,out.width,out.height);o.imageSmoothingEnabled=false;o.drawImage(back,0,0,out.width,out.height);
  if(!pixelOnly){o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);}
  o.imageSmoothingEnabled=false;o.drawImage(px,0,0,out.width,out.height);
  if(!pixelOnly&&s.contact){o.save();o.globalCompositeOperation='screen';o.globalAlpha=.18*s.contact;o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);o.restore();}
  if(!pixelOnly){o.save();o.scale(out.width/384,out.height/216);o.font='7px monospace';o.textAlign='center';o.fillStyle=bg==='light'?'#34313C':'#CDC3B5';o.fillText('TETSUGI / COUNTER STANCE',236,204);o.restore();}
  return s;
 }
 return {render,state:t=>state(t,m),pixelLayer:px,lightLayer:light};
}
class Playback{
 constructor(meta){this.meta=meta;this.reset();}
 reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}
 replay(){this.reset();this.playing=true;}
 seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}
 tick(ms){if(!this.playing)return[];const prev=this.time;this.time=clamp(prev+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues)if(c.ms>prev&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}
}
const api={create,state,Playback};if(typeof module!=='undefined')module.exports=api;else root.TetsugiCounter=api;
})(typeof window!=='undefined'?window:globalThis);
