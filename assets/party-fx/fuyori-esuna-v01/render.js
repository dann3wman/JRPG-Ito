(function(root){
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
const keys=(t,k)=>{for(let i=1;i<k.length;i++)if(t<k[i][0])return k[i-1][1]+(k[i][1]-k[i-1][1])*ease((t-k[i-1][0])/(k[i][0]-k[i-1][0]));return k.at(-1)[1];};
const track=(t,items,start=0)=>{t-=start;if(t<0)return-1;for(const e of items){if(t<e.ms)return e.frame;t-=e.ms;}return-1;};
const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));
function state(t,m){
 t=clamp(t,0,m.duration_ms);const tx=Math.round(keys(t,m.motion.target_x_keys)),ty=Math.round(keys(t,m.motion.target_y_keys));
 return {t,pose:Math.max(0,track(t,m.actor_track)),fx:track(t,m.effect_track,m.effect_start_ms),ax:270,ay:180,tx,ty,ex:tx,ey:ty-48,
  light:env(t,1600,2200,2450,3000),phase:t<550?'PREPARE':t<1000?'OPEN':t<1800?'UNBIND':t<2200?'LIFT':t<2450?'ACTIVATE':t<3400?'CLEANSE':'RECOVER'};
}
function create(make,images,m){const pixel=make(384,216),light=make(768,432),back=make(384,216);
 function sprite(c,img,n,i,x,y,pv){c.drawImage(img,i%4*n,Math.floor(i/4)*n,n,n,Math.round(x-pv[0]),Math.round(y-pv[1]),n,n);}
 function render(out,t,bg='dark',pixelOnly=false){const s=state(t,m),p=pixel.getContext('2d'),l=light.getContext('2d'),b=back.getContext('2d'),o=out.getContext('2d');
  b.fillStyle=bg==='light'?'#C4C2B4':'#101D26';b.fillRect(0,0,384,216);b.fillStyle=bg==='light'?'#B4B2A8':'#14242B';b.fillRect(0,183,384,33);
  p.clearRect(0,0,384,216);p.imageSmoothingEnabled=false;p.fillStyle=bg==='light'?'#85837D':'#0A151A';p.fillRect(94,180,36,3);p.fillRect(251,180,38,3);
  sprite(p,images.target,96,0,s.tx,s.ty,[48,86]);sprite(p,images.actor,96,s.pose,s.ax,s.ay,[48,86]);if(s.fx>=0)sprite(p,images.fx,128,s.fx,s.ex,s.ey,[64,64]);
  l.clearRect(0,0,768,432);l.save();l.scale(2,2);if(s.light){const g=l.createRadialGradient(s.ex,s.ey,0,s.ex,s.ey,58);g.addColorStop(0,`rgba(230,224,204,${.32*s.light})`);g.addColorStop(.38,`rgba(128,151,165,${.18*s.light})`);g.addColorStop(1,'rgba(25,34,46,0)');l.fillStyle=g;l.fillRect(s.ex-58,s.ey-58,116,116);}l.restore();
  o.clearRect(0,0,out.width,out.height);o.imageSmoothingEnabled=false;o.drawImage(back,0,0,out.width,out.height);if(!pixelOnly){o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);}o.imageSmoothingEnabled=false;o.drawImage(pixel,0,0,out.width,out.height);if(!pixelOnly&&s.light){o.save();o.globalCompositeOperation='screen';o.globalAlpha=.42;o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);o.restore();}
  if(!pixelOnly){o.save();o.scale(out.width/384,out.height/216);o.font='6px monospace';o.textAlign='center';o.fillStyle=bg==='light'?'#302B31':'#D8D0C7';o.fillText('KURO / REUSED TARGET',112,204);o.fillText('FUYORI / ESUNA',270,204);o.restore();}return s;
 }
 return {render,state:t=>state(t,m),pixelLayer:pixel,lightLayer:light};
}
class Playback{constructor(meta){this.meta=meta;this.reset();}reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}replay(){this.reset();this.playing=true;}seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}tick(ms){if(!this.playing)return[];const prev=this.time;this.time=clamp(prev+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues)if(c.ms>prev&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}}
const api={create,state,Playback};if(typeof module!=='undefined')module.exports=api;else root.FuyoriEsuna=api;
})(typeof window!=='undefined'?window:globalThis);
