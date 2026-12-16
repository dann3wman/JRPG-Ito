(function(root){
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
const track=(t,items,start=0)=>{t-=start;if(t<0)return -1;for(const e of items){if(t<e.ms)return e.frame;t-=e.ms;}return -1;};
const tween=(t,keys)=>{if(t<=keys[0][0])return keys[0][1];for(let i=1;i<keys.length;i++){if(t<=keys[i][0]){const a=keys[i-1],b=keys[i],u=ease((t-a[0])/(b[0]-a[0]));return a[1]+(b[1]-a[1])*u;}}return keys[keys.length-1][1];};
const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));
function state(t,m){
 t=clamp(t,0,m.duration_ms);const mm=m.motion;
 return {t,pose:Math.max(0,track(t,m.actor_track)),fx:track(t,m.effect_track,m.effect_start_ms),ax:280,tx:92,
  ty:Math.round(tween(t,mm.target_bob_keys)),ex:Math.round(tween(t,mm.effect_x_keys)),ey:118,
  tokenX:Math.round(tween(t,mm.turn_token_x_keys)),light:env(t,...mm.light_envelope_ms),
  phase:t<500?'PREPARE':t<1100?'OPENING NOTE':t<1800?'BUILDUP':t<2300?'QUICK SONG':t<3050?'RESIDUE':'RECOVERY'};
}
function create(make,images,m){
 const px=make(384,216),light=make(768,432),back=make(384,216);
 function sprite(c,img,n,i,x,y,pv){c.drawImage(img,i%4*n,Math.floor(i/4)*n,n,n,Math.round(x-pv[0]),Math.round(y-pv[1]),n,n);}
 function render(out,t,bg='dark',pixelOnly=false){
  const s=state(t,m),p=px.getContext('2d'),l=light.getContext('2d'),b=back.getContext('2d'),o=out.getContext('2d');
  b.fillStyle=bg==='light'?'#C6C1B5':'#101A24';b.fillRect(0,0,384,216);
  b.fillStyle=bg==='light'?'#B1ADA4':'#162733';b.fillRect(0,183,384,33);
  b.strokeStyle=bg==='light'?'#89877F':'#314553';b.lineWidth=1;for(let x=8;x<376;x+=16){b.beginPath();b.moveTo(x,184);b.lineTo(x-8,215);b.stroke();}
  p.clearRect(0,0,384,216);p.imageSmoothingEnabled=false;
  p.fillStyle=bg==='light'?'#77756E':'#08131B';p.fillRect(75,180,34,3);p.fillRect(263,180,34,3);
  // Review-only queue strip. Its three-slot translation visualises the established gameplay effect.
  const border=bg==='light'?'#777079':'#675E6A',slot=bg==='light'?'#8C858A':'#504956';p.fillStyle=border;p.fillRect(24,30,140,1);p.fillRect(24,45,140,1);p.fillRect(24,30,1,16);p.fillRect(163,30,1,16);
  for(let i=0;i<7;i++){const x=26+i*20;p.fillStyle=slot;p.fillRect(x,32,16,1);p.fillRect(x,43,16,1);p.fillRect(x,32,1,12);p.fillRect(x+15,32,1,12);}
  p.fillStyle='#E8DFD4';p.fillRect(s.tokenX,34,10,8);p.fillStyle='#554B66';p.fillRect(s.tokenX+2,36,6,4);
  sprite(p,images.ally,64,0,s.tx,180+s.ty,[32,58]);
  sprite(p,images.actor,96,s.pose,s.ax,180,[48,86]);
  if(s.fx>=0)sprite(p,images.fx,128,s.fx,s.ex,s.ey,[64,64]);
  l.clearRect(0,0,768,432);l.save();l.scale(2,2);
  if(s.light){
   const g=l.createRadialGradient(160,118,4,160,118,82);g.addColorStop(0,`rgba(238,224,235,${s.light*.22})`);g.addColorStop(.48,`rgba(149,120,166,${s.light*.10})`);g.addColorStop(1,'rgba(57,40,69,0)');l.fillStyle=g;l.fillRect(78,36,164,164);
   for(let i=0;i<3;i++){const u=clamp((t-(1350+i*90))/800);const x=244+(100-244)*ease(u),y=116-Math.sin(u*Math.PI)*(14+i*3);l.fillStyle=`rgba(242,235,218,${s.light*(1-u)*.38})`;l.fillRect(x-2,y-2,4,4);}
  }
  l.restore();o.clearRect(0,0,out.width,out.height);o.imageSmoothingEnabled=false;o.drawImage(back,0,0,out.width,out.height);
  if(!pixelOnly){o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);}
  o.imageSmoothingEnabled=false;o.drawImage(px,0,0,out.width,out.height);
  if(!pixelOnly&&s.light){o.save();o.globalCompositeOperation='screen';o.globalAlpha=.14*s.light;o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);o.restore();}
  if(!pixelOnly){o.save();o.scale(out.width/384,out.height/216);o.fillStyle=bg==='light'?'#302B31':'#D8CFCA';o.font='6px monospace';o.textAlign='center';o.fillText('TURN ORDER / 3 SLOT REVIEW',94,24);o.fillText('ALLY / REVIEW CONTEXT',92,204);o.fillText('SAYO / QUICK SONG',280,204);o.restore();}
  return s;
 }
 return {render,state:t=>state(t,m),pixelLayer:px,lightLayer:light};
}
class Playback{
 constructor(meta){this.meta=meta;this.reset();}
 reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}
 replay(){this.reset();this.playing=true;}
 seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}
 tick(ms){if(!this.playing)return [];const prev=this.time;this.time=clamp(prev+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues)if(c.ms>prev&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}
}
const api={create,state,Playback};if(typeof module!=='undefined')module.exports=api;else root.SayoQuickSong=api;
})(typeof window!=='undefined'?window:globalThis);
