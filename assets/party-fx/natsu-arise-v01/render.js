/* One deterministic Arise renderer shared by the player and all movie exports. */
(function(root){
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
const track=(t,items,start=0)=>{t-=start;if(t<0)return -1;for(const e of items){if(t<e.ms)return e.frame;t-=e.ms;}return -1;};
const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));
const keys=(t,k)=>{for(let i=1;i<k.length;i++)if(t<k[i][0]){const u=ease((t-k[i-1][0])/(k[i][0]-k[i-1][0]));return k[i-1][1]+u*(k[i][1]-k[i-1][1]);}return k[k.length-1][1];};
function state(t,m){t=clamp(t,0,m.duration_ms);const pose=Math.max(0,track(t,m.actor_track));return {t,pose,targetPose:Math.max(0,track(Math.min(t,4599),m.target_track)),fx:track(t,m.effect_track,m.effect_start_ms),ax:302,tx:Math.round(keys(t,m.motion.target_x_keys)),ty:Math.round(keys(t,m.motion.target_y_keys)),hit:env(t,2400,2420,2480,2670),phase:t<900?'PREPARE':t<1500?'UNWRAP':t<1900?'WINGS':t<2400?'HOLD':t<2650?'REVIVE':t<3600?'RESIDUE':'RECOVERY'};}
function create(make,images,m){const px=make(384,216),light=make(768,432),back=make(384,216),cells=[];
 for(let i=0;i<8;i++){const c=make(128,128),ctx=c.getContext('2d');ctx.drawImage(images.fx,i%4*128,Math.floor(i/4)*128,128,128,0,0,128,128);cells.push(ctx.getImageData(0,0,128,128));}
 const transformed=make(128,128),tc=transformed.getContext('2d');
 function sprite(c,img,n,i,x,y,pv){c.drawImage(img,i%4*n,Math.floor(i/4)*n,n,n,Math.round(x-pv[0]),Math.round(y-pv[1]),n,n);}
 function effect(p,s){if(s.fx<0)return;const k=m.motion.effect_transforms[s.fx],u=ease((s.t-k.start_ms)/(k.end_ms-k.start_ms)),scale=k.scale[0]+u*(k.scale[1]-k.scale[0]),angle=(k.rotation_deg[0]+u*(k.rotation_deg[1]-k.rotation_deg[0]))*Math.PI/180,c=Math.cos(angle),q=Math.sin(angle),src=cells[s.fx],out=tc.createImageData(128,128),bayer=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
 for(let y=0;y<128;y++)for(let x=0;x<128;x++){if(s.fx===7&&bayer[y%4*4+x%4]<u*16)continue;const xx=Math.round((c*(x-64)+q*(y-106))/scale+64),yy=Math.round((-q*(x-64)+c*(y-106))/scale+106);if(xx>=0&&xx<128&&yy>=0&&yy<128){const j=(yy*128+xx)*4,k=(y*128+x)*4;for(let z=0;z<4;z++)out.data[k+z]=src.data[j+z];}}
 tc.putImageData(out,0,0);p.drawImage(transformed,s.tx-64,180-106-(s.fx>=5?Math.round(u*5):0));}
 function render(out,t,bg='dark',pixelOnly=false){const s=state(t,m),p=px.getContext('2d'),l=light.getContext('2d'),b=back.getContext('2d'),o=out.getContext('2d');
 b.fillStyle=bg==='light'?'#C4C2B4':'#101D26';b.fillRect(0,0,384,216);b.fillStyle=bg==='light'?'#B5B4AB':'#14242B';b.fillRect(0,183,384,33);
 p.clearRect(0,0,384,216);p.imageSmoothingEnabled=false;p.fillStyle=bg==='light'?'#8D8D86':'#0B151C';p.fillRect(90,180,28,3);p.fillRect(286,180,34,3);
 if(s.fx>=0&&s.fx<=3)effect(p,s);
 sprite(p,images.target,96,s.targetPose,s.tx,s.ty,[48,87]);sprite(p,images.actor,96,s.pose,302,180,[48,87]);
 if(s.fx>=4)effect(p,s);
 l.clearRect(0,0,768,432);l.save();l.scale(2,2);const strength=env(t,1000,1900,2650,3500)*.22;
 const g=l.createRadialGradient(s.tx,140,0,s.tx,140,60);g.addColorStop(0,`rgba(217,205,179,${strength})`);g.addColorStop(1,'rgba(96,100,119,0)');l.fillStyle=g;l.fillRect(s.tx-60,80,120,120);l.restore();
 o.clearRect(0,0,out.width,out.height);o.imageSmoothingEnabled=false;o.drawImage(back,0,0,out.width,out.height);
 if(!pixelOnly){o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);}o.imageSmoothingEnabled=false;o.drawImage(px,0,0,out.width,out.height);
 if(!pixelOnly&&s.hit){o.save();o.globalCompositeOperation='screen';o.globalAlpha=.65*s.hit;o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);o.restore();}
 if(!pixelOnly){o.save();o.scale(out.width/384,out.height/216);o.fillStyle=bg==='light'?'#302B31':'#CFC5BD';o.font='6px monospace';o.textAlign='center';o.fillText('KURO / ALLY',104,204);o.fillText('NATSU / ARISE',302,204);o.restore();}return s;
 }return {render,state:t=>state(t,m),pixelLayer:px,lightLayer:light};
}
class Playback{
 constructor(meta){this.meta=meta;this.reset();}
 reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}
 replay(){this.reset();this.playing=true;}
 seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}
 tick(ms){if(!this.playing)return [];let prev=this.time;this.time=clamp(prev+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues)if(c.ms>prev&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}
}
const api={create,state,Playback};if(typeof module!=='undefined')module.exports=api;else root.NatsuArise=api;
})(typeof window!=='undefined'?window:globalThis);
