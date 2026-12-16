(function(root){
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
const keys=(t,k)=>{for(let i=1;i<k.length;i++)if(t<k[i][0])return k[i-1][1]+(k[i][1]-k[i-1][1])*ease((t-k[i-1][0])/(k[i][0]-k[i-1][0]));return k.at(-1)[1];};
const track=(t,items,start=0)=>{t-=start;if(t<0)return -1;for(const e of items){if(t<e.ms)return e.frame;t-=e.ms;}return -1;};
const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));
function state(t,m){
 t=clamp(t,0,m.duration_ms);
 return {t,pose:Math.max(0,track(t,m.actor_track)),fx:track(t,m.effect_track,m.effect_start_ms),ax:280,
  ex:Math.round(keys(t,m.motion.effect_x_keys)),ey:Math.round(keys(t,m.motion.effect_y_keys)),
  groupX:Math.round(keys(t,m.motion.target_group_x_keys)),groupY:Math.round(keys(t,m.motion.target_group_y_keys)),
  light:env(t,900,1280,2450,3300),status:env(t,1820,1900,2520,2900),
  phase:t<700?'PREPARE':t<900?'INHALE':t<1530?'HOWL GROWS':t<1900?'APPARITION':t<2520?'ATTACK DOWN':t<3300?'RESIDUE':'RECOVERY'};
}
function create(make,images,m){
 const px=make(384,216),light=make(768,432),back=make(384,216),targets=m.scene.target_feet;
 function sprite(c,img,n,i,x,y,pv){c.drawImage(img,i%4*n,Math.floor(i/4)*n,n,n,Math.round(x-pv[0]),Math.round(y-pv[1]),n,n);}
 function drawTargets(c,s,front=false){
  targets.forEach((p,i)=>{const x=p[0]+s.groupX+(i===0?-1:i===2?1:0),y=p[1]+s.groupY+(i===1?-1:0);c.drawImage(images.target,x-32,y-57);
   if(front&&s.status>.08){c.fillStyle='#D8C3E8';c.fillRect(x-6,y-70,12,2);c.fillRect(x-4,y-73,8,2);c.fillRect(x-2,y-76,4,2);}
  });
 }
 function render(out,t,bg='dark',pixelOnly=false){
  const s=state(t,m),p=px.getContext('2d'),l=light.getContext('2d'),b=back.getContext('2d'),o=out.getContext('2d');
  b.fillStyle=bg==='light'?'#C8C5B8':'#101923';b.fillRect(0,0,384,216);b.fillStyle=bg==='light'?'#B8B6AE':'#18242B';b.fillRect(0,183,384,33);
  p.clearRect(0,0,384,216);p.imageSmoothingEnabled=false;p.fillStyle=bg==='light'?'#8D8B84':'#0A131A';
  for(const [x,y]of targets)p.fillRect(x-14,y,28,3);p.fillRect(264,180,32,3);
  drawTargets(p,s,false);sprite(p,images.actor,96,s.pose,s.ax,180,[48,86]);if(s.fx>=0)sprite(p,images.fx,128,s.fx,s.ex,s.ey,[64,64]);if(s.status>0)drawTargets(p,s,true);
  l.clearRect(0,0,768,432);l.save();l.scale(2,2);
  function glow(x,y,r,a){if(a<=0)return;const g=l.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(222,202,239,${a})`);g.addColorStop(.42,`rgba(137,92,161,${a*.38})`);g.addColorStop(1,'rgba(35,20,50,0)');l.fillStyle=g;l.fillRect(x-r,y-r,r*2,r*2);}
  glow(s.ex,s.ey,56,s.light*.28);glow(250,134,25,env(t,900,1100,1500,2100)*.18);l.restore();
  o.clearRect(0,0,out.width,out.height);o.imageSmoothingEnabled=false;o.drawImage(back,0,0,out.width,out.height);
  if(!pixelOnly){o.save();o.globalCompositeOperation='screen';o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);o.restore();}
  o.imageSmoothingEnabled=false;o.drawImage(px,0,0,out.width,out.height);
  if(!pixelOnly){o.save();o.scale(out.width/384,out.height/216);o.fillStyle=bg==='light'?'#302B31':'#CFC5BD';o.font='6px monospace';o.textAlign='center';o.fillText('TARGET GROUP / PLACEHOLDERS',120,204);o.fillText('GOKU / HOWL',280,204);o.restore();}
  return s;
 }
 return {render,state:t=>state(t,m),pixelLayer:px,lightLayer:light};
}
class Playback {
 constructor(meta){this.meta=meta;this.reset();}
 reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}
 replay(){this.reset();this.playing=true;}
 seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}
 tick(ms){if(!this.playing)return [];const prev=this.time;this.time=clamp(prev+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues)if(c.ms>prev&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}
}
const api={create,state,Playback};if(typeof module!=='undefined')module.exports=api;else root.GokuHowl=api;
})(typeof window!=='undefined'?window:globalThis);
