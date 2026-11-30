/* One deterministic Drain renderer shared by the player and all movie exports. */
(function(root){
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
const track=(t,items,start=0)=>{t-=start;if(t<0)return -1;for(const e of items){if(t<e.ms)return e.frame;t-=e.ms;}return -1;};
const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));
const keys=(t,k)=>{for(let i=1;i<k.length;i++)if(t<k[i][0]){const u=ease((t-k[i-1][0])/(k[i][0]-k[i-1][0]));return k[i-1][1]+u*(k[i][1]-k[i-1][1]);}return k[k.length-1][1];};
function flight(t,m){const q=m.motion.return_path,u=clamp((t-q.start_ms)/(q.end_ms-q.start_ms)),e=ease(u);return {x:q.from[0]+(q.to[0]-q.from[0])*e,y:q.from[1]+(q.to[1]-q.from[1])*e-q.arc_height*Math.sin(Math.PI*e)};}
function state(t,m){t=clamp(t,0,m.duration_ms);const pose=Math.max(0,track(t,m.actor_track)),palm=m.atlases['kuro-draincast'].frames[pose].palm;
return {t,pose,fx:track(t,m.effect_track,m.effect_start_ms),ax:302,tx:Math.round(keys(t,m.motion.target_x_keys)),ty:Math.round(keys(t,m.motion.target_y_keys)),hx:254+palm[0],hy:94+palm[1],flight:flight(t,m),hit:env(t,1600,1630,1660,1810),heal:env(t,2700,2750,2850,3150),phase:t<700?'PREPARE':t<1350?'OPEN':t<1800?'EXTRACT':t<2700?'RETURN':t<3400?'RECEIVE':'RECOVERY'};}
function create(make,images,m){const px=make(384,216),light=make(768,432),back=make(384,216),mask=make(64,64);
 function sprite(c,img,n,i,x,y,pv){c.drawImage(img,i%4*n,Math.floor(i/4)*n,n,n,Math.round(x-pv[0]),Math.round(y-pv[1]),n,n);}
 function render(out,t,bg='dark',pixelOnly=false){
  const s=state(t,m),p=px.getContext('2d'),l=light.getContext('2d'),b=back.getContext('2d'),o=out.getContext('2d');
  b.fillStyle=bg==='light'?'#C4C2B4':'#101D26';b.fillRect(0,0,384,216);b.fillStyle=bg==='light'?'#B5B4AB':'#14242B';b.fillRect(0,183,384,33);
  p.clearRect(0,0,384,216);p.imageSmoothingEnabled=false;p.fillStyle=bg==='light'?'#8D8D86':'#0B151C';p.fillRect(90,180,28,3);p.fillRect(286,180,34,3);
  p.drawImage(images.target,s.tx-32,s.ty-57);
  if(s.fx>=1&&s.fx<=3)sprite(p,images.fx,128,s.fx,s.tx,s.ty-40,[64,64]);
  // Let the recipient emerge through the contracted aperture at contact.
  if(s.fx===3){p.drawImage(images.target,s.tx-32,s.ty-57);if(s.hit>.35){const c=mask.getContext('2d');c.clearRect(0,0,64,64);c.drawImage(images.target,0,0);c.globalCompositeOperation='source-in';c.fillStyle='#c8b6d4';c.fillRect(0,0,64,64);c.globalCompositeOperation='source-over';p.drawImage(mask,s.tx-32,s.ty-57);}}
  sprite(p,images.actor,96,s.pose,302,180,[48,86]);
  if(s.fx===0)sprite(p,images.fx,128,0,s.hx,s.hy-8,[64,64]);
  if(s.fx===4)sprite(p,images.fx,128,4,s.flight.x,s.flight.y,[96,64]);
  if(s.fx>=5)sprite(p,images.fx,128,s.fx,s.hx,s.hy,[64,64]);
  l.clearRect(0,0,768,432);l.save();l.scale(2,2);
  function glow(x,y,r,a){if(a<=0)return;const g=l.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(218,205,209,${a})`);g.addColorStop(.4,`rgba(124,92,150,${a*.4})`);g.addColorStop(1,'rgba(60,45,80,0)');l.fillStyle=g;l.fillRect(x-r,y-r,r*2,r*2);}
  glow(s.hx,s.hy-8,26,env(t,700,950,1100,1300)*.24);
  glow(s.tx,s.ty-40,55,env(t,1100,1500,1800,2050)*.23);
  if(s.fx===4){for(let j=3;j>=1;j--){const a=flight(Math.max(1800,t-j*45),m);l.globalAlpha=.06*(4-j)*env(t,1800,1950,2500,2700);l.imageSmoothingEnabled=true;l.drawImage(images.fx,0,128,128,128,a.x-96,a.y-64,128,128);}l.globalAlpha=1;glow(s.flight.x,s.flight.y,21,.28);}
  glow(s.hx,s.hy,40,s.heal*.32);l.restore();
  o.clearRect(0,0,out.width,out.height);o.imageSmoothingEnabled=false;o.drawImage(back,0,0,out.width,out.height);
  if(!pixelOnly){o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);}
  o.imageSmoothingEnabled=false;o.drawImage(px,0,0,out.width,out.height);
  if(!pixelOnly&&(s.hit||s.heal)){o.save();o.globalCompositeOperation='screen';o.globalAlpha=.18*Math.max(s.hit,s.heal);o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);o.restore();}
  if(!pixelOnly){o.save();o.scale(out.width/384,out.height/216);o.fillStyle=bg==='light'?'#302B31':'#CFC5BD';o.font='6px monospace';o.textAlign='center';o.fillText('TRAINING TARGET / PLACEHOLDER',104,204);o.fillText('KURO / DRAIN',302,204);o.restore();}return s;
 }return {render,state:t=>state(t,m),pixelLayer:px,lightLayer:light};
}
class Playback{
 constructor(meta){this.meta=meta;this.reset();}
 reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}
 replay(){this.reset();this.playing=true;}
 seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}
 tick(ms){if(!this.playing)return [];let prev=this.time;this.time=clamp(prev+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues)if(c.ms>prev&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}
}
const api={create,state,Playback};if(typeof module!=='undefined')module.exports=api;else root.KuroDrain=api;
})(typeof window!=='undefined'?window:globalThis);
