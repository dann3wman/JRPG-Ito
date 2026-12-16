(function(root){
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
const keys=(t,k)=>{for(let i=1;i<k.length;i++)if(t<k[i][0])return k[i-1][1]+(k[i][1]-k[i-1][1])*ease((t-k[i-1][0])/(k[i][0]-k[i-1][0]));return k.at(-1)[1];};
const track=(t,items,start=0)=>{t-=start;if(t<0)return -1;for(const e of items){if(t<e.ms)return e.frame;t-=e.ms;}return -1;};
const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));

function state(t,m){
 t=clamp(t,0,m.duration_ms);
 return {t,pose:Math.max(0,track(t,m.actor_track)),fx:track(t,m.effect_track,m.effect_start_ms),ax:278,
 ex:164,ey:108,removed:t>=m.motion.turn_response_ms,
 light:env(t,1080,2050,2600,3400),
 phase:t<650?'PREPARE':t<900?'READ PALM':t<1800?'OMEN FORMS':t<2100?'FUTURE CAUGHT':t<2600?'LOST TURN REMOVED':t<3400?'RESIDUE':'RECOVERY'};
}
function create(make,images,m){const px=make(384,216),light=make(768,432),back=make(384,216);
 function sprite(c,img,n,i,x,y,pv,sy=1){const h=Math.round(n*sy);c.drawImage(img,i%4*n,Math.floor(i/4)*n,n,n,Math.round(x-pv[0]),Math.round(y-pv[1]*sy),n,h);}
 function render(out,t,bg='dark',pixelOnly=false){
  const s=state(t,m),p=px.getContext('2d'),l=light.getContext('2d'),b=back.getContext('2d'),o=out.getContext('2d');
  b.fillStyle=bg==='light'?'#C4C2B4':'#101D26';b.fillRect(0,0,384,216);b.fillStyle=bg==='light'?'#B5B4AB':'#14242B';b.fillRect(0,183,384,33);
  p.clearRect(0,0,384,216);p.imageSmoothingEnabled=false;
  p.fillStyle=bg==='light'?'#8D8D86':'#0B151C';p.fillRect(250,180,56,3);
  // Minimal battle response: a four-slot turn rail with one Lost Turn knot.
  p.fillStyle=bg==='light'?'#7B7975':'#53616A';p.fillRect(70,27,162,2);
  for(let i=0;i<4;i++){
    const x=82+i*42;
    p.fillStyle=bg==='light'?'#D7D2C8':'#AEB7B9';p.fillRect(x,22,13,13);
    p.fillStyle=bg==='light'?'#6A6370':'#4F5365';p.fillRect(x+3,25,7,7);
  }
  if(!s.removed){
    p.fillStyle=bg==='light'?'#302936':'#1D1425';p.fillRect(160,19,19,19);
    p.fillStyle='#A78E9F';p.fillRect(164,23,11,11);
    p.fillStyle=bg==='light'?'#302936':'#1D1425';p.fillRect(166,25,7,7);p.fillRect(160,27,19,3);
  }else{
    p.fillStyle=bg==='light'?'#A9A49B':'#38454D';p.fillRect(164,25,11,7);
  }
  sprite(p,images.actor,96,s.pose,s.ax,180,[48,86]);

  if(s.fx>=0)sprite(p,images.fx,128,s.fx,s.ex,s.ey,[64,64]);
  l.clearRect(0,0,768,432);l.save();l.scale(2,2);
  function glow(x,y,r,a){if(a<=0)return;const g=l.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(190,203,222,${a})`);g.addColorStop(.4,`rgba(112,96,144,${a*.3})`);g.addColorStop(1,'rgba(40,40,60,0)');l.fillStyle=g;l.fillRect(x-r,y-r,r*2,r*2);}
  glow(164,108,62,s.light*.24);l.restore();
  o.clearRect(0,0,out.width,out.height);o.imageSmoothingEnabled=false;o.drawImage(back,0,0,out.width,out.height);
  if(!pixelOnly){o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);}
  o.imageSmoothingEnabled=false;o.drawImage(px,0,0,out.width,out.height);
  if(!pixelOnly&&s.light){o.save();o.globalCompositeOperation='screen';o.globalAlpha=.18*s.light;o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);o.restore();}
  if(!pixelOnly){o.save();o.scale(out.width/384,out.height/216);o.fillStyle=bg==='light'?'#302B31':'#CFC5BD';o.font='6px monospace';o.textAlign='center';o.fillText('TURN ORDER / LOST TURN',151,14);o.fillText('SHIO / FORESEE',278,204);o.restore();}
  return s;
 }
 return {render,state:t=>state(t,m),pixelLayer:px,lightLayer:light};
}
  class Playback {
    constructor(meta){this.meta=meta;this.reset();}
    reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}
    replay(){this.reset();this.playing=true;}
    seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}
    tick(ms){if(!this.playing)return [];let prev=this.time;this.time=clamp(prev+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues)if(c.ms>prev&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}
  }
const api={create,state,Playback};if(typeof module!=='undefined')module.exports=api;else root.ShioForesee=api;
})(typeof window!=='undefined'?window:globalThis);
