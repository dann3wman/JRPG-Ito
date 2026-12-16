(function(root){
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
const keys=(t,k)=>{for(let i=1;i<k.length;i++)if(t<k[i][0])return k[i-1][1]+(k[i][1]-k[i-1][1])*ease((t-k[i-1][0])/(k[i][0]-k[i-1][0]));return k.at(-1)[1];};
const track=(t,items,start=0)=>{t-=start;if(t<0)return-1;for(const e of items){if(t<e.ms)return e.frame;t-=e.ms;}return-1;};
const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));
function state(t,m){
 t=clamp(t,0,m.duration_ms);const ex=Math.round(keys(t,m.motion.effect_x_keys)),ey=Math.round(keys(t,m.motion.effect_y_keys));
 return {t,pose:Math.max(0,track(t,m.actor_track)),fx:track(t,m.effect_track,m.effect_start_ms),ax:280,ay:180,ex,ey,
  light:env(t,1300,2250,2750,3650),wake:env(t,750,1250,1850,2300),phase:t<450?'PREPARE':t<1000?'LISTEN':t<1450?'GUARD':t<2250?'COUNTER':t<2750?'ARM':t<3850?'WARD':'RECOVER'};
}
function create(make,images,m){const pixel=make(384,216),light=make(768,432),back=make(384,216);
 function sprite(c,img,n,i,x,y,pv){c.drawImage(img,i%4*n,Math.floor(i/4)*n,n,n,Math.round(x-pv[0]),Math.round(y-pv[1]),n,n);}
 function render(out,t,bg='dark',pixelOnly=false){const s=state(t,m),p=pixel.getContext('2d'),l=light.getContext('2d'),b=back.getContext('2d'),o=out.getContext('2d');
  b.fillStyle=bg==='light'?'#C4C2B4':'#101D26';b.fillRect(0,0,384,216);b.fillStyle=bg==='light'?'#B4B2A8':'#14242B';b.fillRect(0,183,384,33);
  p.clearRect(0,0,384,216);p.imageSmoothingEnabled=false;p.fillStyle=bg==='light'?'#85837D':'#0A151A';p.fillRect(260,180,40,3);
  if(s.fx>=0)sprite(p,images.fx,128,s.fx,s.ex,s.ey,[64,64]);sprite(p,images.actor,96,s.pose,s.ax,s.ay,[48,86]);
  l.clearRect(0,0,768,432);l.save();l.scale(2,2);
  if(s.wake){const g=l.createLinearGradient(20,s.ey,190,s.ey);g.addColorStop(0,'rgba(47,31,72,0)');g.addColorStop(.55,`rgba(92,72,116,${.16*s.wake})`);g.addColorStop(1,'rgba(226,220,208,0)');l.fillStyle=g;l.fillRect(20,s.ey-26,180,52);}
  if(s.light){const g=l.createRadialGradient(s.ex,s.ey,0,s.ex,s.ey,62);g.addColorStop(0,`rgba(239,234,220,${.30*s.light})`);g.addColorStop(.4,`rgba(126,111,151,${.18*s.light})`);g.addColorStop(1,'rgba(29,21,43,0)');l.fillStyle=g;l.fillRect(s.ex-62,s.ey-62,124,124);}l.restore();
  o.clearRect(0,0,out.width,out.height);o.imageSmoothingEnabled=false;o.drawImage(back,0,0,out.width,out.height);if(!pixelOnly){o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);}o.imageSmoothingEnabled=false;o.drawImage(pixel,0,0,out.width,out.height);
  if(!pixelOnly&&s.light){o.save();o.globalCompositeOperation='screen';o.globalAlpha=.38;o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);o.restore();}
  if(!pixelOnly){o.save();o.scale(out.width/384,out.height/216);o.font='6px monospace';o.textAlign='center';o.fillStyle=bg==='light'?'#302B31':'#D8D0C7';o.fillText('INCOMING SOUND',52,204);o.fillText('SAYO / COUNTER-MELODY',280,204);o.restore();}return s;
 }
 return {render,state:t=>state(t,m),pixelLayer:pixel,lightLayer:light};
}
class Playback{constructor(meta){this.meta=meta;this.reset();}reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}replay(){this.reset();this.playing=true;}seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}tick(ms){if(!this.playing)return[];const prev=this.time;this.time=clamp(prev+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues)if(c.ms>prev&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}}
const api={create,state,Playback};if(typeof module!=='undefined')module.exports=api;else root.SayoCounterMelody=api;
})(typeof window!=='undefined'?window:globalThis);
