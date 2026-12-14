(function(root){
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
const keys=(t,k)=>{for(let i=1;i<k.length;i++)if(t<k[i][0])return k[i-1][1]+(k[i][1]-k[i-1][1])*ease((t-k[i-1][0])/(k[i][0]-k[i-1][0]));return k.at(-1)[1];};
const track=(t,items,start=0)=>{t-=start;if(t<0)return -1;for(const e of items){if(t<e.ms)return e.frame;t-=e.ms;}return -1;};
const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));

function state(t,m){
  t=clamp(t,0,m.duration_ms);
  const contact1=env(t,820,860,900,1040),contact2=env(t,1490,1540,1600,1790);
  return {t,pose:Math.max(0,track(t,m.actor_track)),fx:track(t,m.effect_track,m.effect_start_ms),
    ax:Math.round(keys(t,m.motion.actor_x_keys)),tx:Math.round(keys(t,m.motion.target_x_keys)),
    contact1,contact2,flash:Math.max(contact1,contact2),
    phase:t<300?'PREPARE':t<700?'ANTICIPATION':t<1180?'FIRST CUT':t<2020?'SECOND CUT':'RECOVERY'};
}

function create(make,images,m){
  const pixels=make(384,216),light=make(768,432),back=make(384,216);
  function sprite(c,img,n,i,x,y,pv,alpha=1){c.save();c.globalAlpha=alpha;c.imageSmoothingEnabled=false;c.drawImage(img,i%4*n,Math.floor(i/4)*n,n,n,Math.round(x-pv[0]),Math.round(y-pv[1]),n,n);c.restore();}
  function render(out,t,bg='dark',pixelOnly=false){
    const s=state(t,m),p=pixels.getContext('2d'),l=light.getContext('2d'),b=back.getContext('2d'),o=out.getContext('2d');
    b.fillStyle=bg==='light'?'#C4C2B4':'#101D26';b.fillRect(0,0,384,216);
    b.fillStyle=bg==='light'?'#B5B4AB':'#14242B';b.fillRect(0,183,384,33);
    b.fillStyle=bg==='light'?'#8E8C84':'#23343B';b.fillRect(0,182,384,1);
    p.clearRect(0,0,384,216);p.imageSmoothingEnabled=false;
    p.fillStyle=bg==='light'?'#85847D':'#0B151C';p.fillRect(s.tx-16,180,32,3);p.fillRect(s.ax-16,180,32,3);
    p.drawImage(images.target,s.tx-32,123);
    sprite(p,images.actor,96,s.pose,s.ax,180,[48,87]);
    if(s.fx>=0)sprite(p,images.fx,128,s.fx,s.tx+12,139,[64,64]);
    l.clearRect(0,0,768,432);l.save();l.scale(2,2);
    function glow(x,y,r,a,inner='225,216,210',outer='104,55,73'){
      if(a<=0)return;const g=l.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${inner},${a})`);g.addColorStop(.38,`rgba(${outer},${a*.36})`);g.addColorStop(1,`rgba(${outer},0)`);l.fillStyle=g;l.fillRect(x-r,y-r,r*2,r*2);
    }
    function ghost(x,alpha){l.save();l.globalAlpha=alpha;l.imageSmoothingEnabled=false;l.drawImage(images.actor,s.pose%4*96,Math.floor(s.pose/4)*96,96,96,Math.round(x-48),93,96,96);l.restore();}
    if(t>=540&&t<800){ghost(s.ax+22,.18);ghost(s.ax+11,.3);}
    if(t>=1320&&t<1640)ghost(s.ax+16,.16);
    glow(s.tx+12,139,42,s.contact1*.6);glow(s.tx+12,139,54,s.contact2*.72);
    const trail=env(t,500,640,1580,1910);if(trail){l.strokeStyle=`rgba(119,57,75,${trail*.2})`;l.lineWidth=7;l.beginPath();l.moveTo(s.ax+34,120);l.quadraticCurveTo(220,100,s.tx+18,140);l.stroke();}
    l.restore();
    o.clearRect(0,0,out.width,out.height);o.imageSmoothingEnabled=false;o.drawImage(back,0,0,out.width,out.height);
    if(!pixelOnly){o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);}
    o.imageSmoothingEnabled=false;o.drawImage(pixels,0,0,out.width,out.height);
    if(!pixelOnly&&s.flash){o.save();o.globalCompositeOperation='screen';o.globalAlpha=.18*s.flash;o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);o.restore();}
    if(!pixelOnly){o.save();o.scale(out.width/384,out.height/216);o.fillStyle=bg==='light'?'#302B31':'#CFC5BD';o.font='6px monospace';o.textAlign='center';o.fillText('TARGET / PLACEHOLDER',104,204);o.fillText('HISUI / DOUBLE CUT',280,204);o.restore();}
    return s;
  }
  return {render,state:t=>state(t,m),pixelLayer:pixels,lightLayer:light};
}

class Playback{
  constructor(meta){this.meta=meta;this.reset();}
  reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}
  replay(){this.reset();this.playing=true;}
  seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}
  tick(ms){if(!this.playing)return[];const prev=this.time;this.time=clamp(prev+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues)if(c.ms>prev&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}
}
const api={create,state,Playback};if(typeof module!=='undefined')module.exports=api;else root.HisuiDoubleCut=api;
})(typeof window!=='undefined'?window:globalThis);
