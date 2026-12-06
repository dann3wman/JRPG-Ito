(function(root){
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
const track=(t,items,start=0)=>{t-=start;if(t<0)return -1;for(const e of items){if(t<e.ms)return e.frame;t-=e.ms;}return -1;};
const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));
function pendulum(t,side){
 const u=clamp((t-1350)/1000,0,1.35),spread=ease((t-1350)/250),settle=1-ease((t-2350)/350);
 // Analytic phase integral: frequency rises from 0.9 to 2.6 Hz.
 const angle=20*Math.sin(2*Math.PI*(.9*u+.85*u*u)+side*Math.PI/2)*spread*settle;
 return {x:224+side*44*spread,y:82,angle,frame:t<1700?2:3};
}
function state(t,m){t=clamp(t,0,m.duration_ms);return {t,pose:Math.max(0,track(t,m.actor_track)),fx:track(t,m.effect_track,m.effect_start_ms),ax:224,tx:224,ty:0,ex:224,ey:132,
 pendulums:t>=1350&&t<2700?[-1,1].map(side=>pendulum(t,side)):[],light:env(t,1100,2000,2500,3400),
 phase:t<700?'PREPARE':t<1350?'SING':t<2000?'ACCELERATE':t<2500?'HASTE ACTIVE':t<3400?'RELEASE':'RECOVERY'};}
function create(make,images,m){const px=make(384,216),light=make(768,432),back=make(384,216),cache=new Map();
 const src=make(images.fx.width,images.fx.height);src.getContext('2d').drawImage(images.fx,0,0);const rgba=src.getContext('2d').getImageData(0,0,src.width,src.height).data;
 function rotated(frame,angle){angle=Math.round(angle);const key=frame+':'+angle;if(cache.has(key))return cache.get(key);
  const c=make(256,256),ctx=c.getContext('2d'),out=ctx.createImageData(256,256),a=angle*Math.PI/180,co=Math.cos(a),si=Math.sin(a);
  for(let y=0;y<256;y++)for(let x=0;x<256;x++){
   const dx=x-128,dy=y-128,sx=Math.round(co*dx+si*dy+64),sy=Math.round(-si*dx+co*dy+14);
   if(sx<0||sy<0||sx>=128||sy>=128)continue;const i=((Math.floor(frame/4)*128+sy)*src.width+frame%4*128+sx)*4,j=(y*256+x)*4;
   out.data.set(rgba.subarray(i,i+4),j);
  }ctx.putImageData(out,0,0);cache.set(key,c);return c;
 }
 function sprite(c,img,n,i,x,y,pv){c.drawImage(img,i%4*n,Math.floor(i/4)*n,n,n,Math.round(x-pv[0]),Math.round(y-pv[1]),n,n);}
 function render(out,t,bg='dark',pixelOnly=false){
  const s=state(t,m),p=px.getContext('2d'),l=light.getContext('2d'),b=back.getContext('2d'),o=out.getContext('2d');
  b.fillStyle=bg==='light'?'#C4C2B4':'#101D26';b.fillRect(0,0,384,216);b.fillStyle=bg==='light'?'#B5B4AB':'#14242B';b.fillRect(0,183,384,33);
  p.clearRect(0,0,384,216);p.imageSmoothingEnabled=false;
  p.fillStyle=bg==='light'?'#8D8D86':'#0B151C';p.fillRect(208,180,32,3);
  for(const a of s.pendulums)p.drawImage(rotated(a.frame,a.angle),Math.round(a.x)-128,Math.round(a.y)-128);
  sprite(p,images.actor,96,s.pose,s.ax,180,[48,86]);
  if(s.fx>=0&&s.fx!==2&&s.fx!==3)sprite(p,images.fx,128,s.fx,s.ex,s.ey,[64,64]);
  l.clearRect(0,0,768,432);l.save();l.scale(2,2);
  if(s.light){const g=l.createRadialGradient(224,132,0,224,132,55);g.addColorStop(0,`rgba(181,202,218,${s.light*.20})`);g.addColorStop(.4,`rgba(101,111,155,${s.light*.07})`);g.addColorStop(1,'rgba(40,40,60,0)');l.fillStyle=g;l.fillRect(169,77,110,110);}
  // Translucent echoes use their own 2x light canvas, never alter the pixel atlas.
  if(s.pendulums.length)for(const side of [-1,1])for(let j=3;j>=1;j--){const tt=Math.max(1350,t-j*45),a=pendulum(tt,side);l.save();l.globalAlpha=.07*(4-j)*env(t,1350,1550,2400,2700);l.translate(a.x,a.y);l.rotate(a.angle*Math.PI/180);l.imageSmoothingEnabled=true;l.drawImage(images.fx,a.frame%4*128,0,128,128,-64,-14,128,128);l.restore();}
  l.restore();
  o.clearRect(0,0,out.width,out.height);o.imageSmoothingEnabled=false;o.drawImage(back,0,0,out.width,out.height);
  if(!pixelOnly){o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);}
  o.imageSmoothingEnabled=false;o.drawImage(px,0,0,out.width,out.height);
  if(!pixelOnly&&s.light){o.save();o.globalCompositeOperation='screen';o.globalAlpha=.12*s.light;o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);o.restore();}
  if(!pixelOnly){o.save();o.scale(out.width/384,out.height/216);o.fillStyle=bg==='light'?'#302B31':'#CFC5BD';o.font='6px monospace';o.textAlign='center';o.fillText('SAYO / HASTE SELF',224,204);o.restore();}return s;
 }return {render,state:t=>state(t,m),pixelLayer:px,lightLayer:light};
}
class Playback{
 constructor(meta){this.meta=meta;this.reset();}
 reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}
 replay(){this.reset();this.playing=true;}
 seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}
 tick(ms){if(!this.playing)return [];let prev=this.time;this.time=clamp(prev+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues)if(c.ms>prev&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}
}
const api={create,state,Playback};if(typeof module!=='undefined')module.exports=api;else root.SayoHaste=api;
})(typeof window!=='undefined'?window:globalThis);
