/* One deterministic Darkga renderer shared by the player and all movie exports. */
(function(root){
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
const track=(t,items,start=0)=>{t-=start;if(t<0)return -1;for(const e of items){if(t<e.ms)return e.frame;t-=e.ms;}return -1;};
const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));
const keys=(t,k)=>{for(let i=1;i<k.length;i++)if(t<k[i][0]){const u=ease((t-k[i-1][0])/(k[i][0]-k[i-1][0]));return k[i-1][1]+u*(k[i][1]-k[i-1][1]);}return k[k.length-1][1];};
function state(t,m){t=clamp(t,0,m.duration_ms);return {t,pose:Math.max(0,track(t,m.actor_track)),fx:track(t,m.motion.pillar_track,2400),canopy:track(t,m.motion.canopy_track,900),tx:Math.round(keys(t,m.motion.target_x_keys)),ty:Math.round(keys(t,m.motion.target_y_keys)),hit:env(t,2550,2600,2700,3000),phase:t<900?'PREPARE':t<1900?'APPARITION':t<2400?'SUSPEND':t<2800?'CONTACT':t<3900?'RESIDUE':'RECOVERY'};}
function create(make,images,m){const px=make(384,216),light=make(768,432),back=make(384,216),cells=[];
 for(let i=0;i<8;i++){const c=make(128,128);c.getContext('2d').drawImage(images.fx,i%4*128,Math.floor(i/4)*128,128,128,0,0,128,128);cells.push(c);}
 const faded=make(128,128),fc=faded.getContext('2d'),bayer=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
 function effect(p,i,x,y,pivot,fade=0,reveal=1){let c=cells[i];if(fade>0){const data=c.getContext('2d').getImageData(0,0,128,128);for(let yy=0;yy<128;yy++)for(let xx=0;xx<128;xx++)if(bayer[yy%4*4+xx%4]<fade*16)data.data[(yy*128+xx)*4+3]=0;fc.putImageData(data,0,0);c=faded;}const h=Math.round(128*clamp(reveal));if(h)p.drawImage(c,0,0,128,h,Math.round(x-pivot[0]),Math.round(y-pivot[1]),128,h);}
 function render(out,t,bg='dark',pixelOnly=false){const s=state(t,m),p=px.getContext('2d'),l=light.getContext('2d'),b=back.getContext('2d'),o=out.getContext('2d');
 b.fillStyle=bg==='light'?'#C4C2B4':'#101D26';b.fillRect(0,0,384,216);b.fillStyle=bg==='light'?'#B5B4AB':'#14242B';b.fillRect(0,183,384,33);
 p.clearRect(0,0,384,216);p.imageSmoothingEnabled=false;p.fillStyle=bg==='light'?'#8D8D86':'#0B151C';for(const [x]of m.motion.targets)p.fillRect(x-14,180,28,3);p.fillRect(286,180,34,3);
 if(s.canopy>=0)effect(p,s.canopy,135,90-18*ease((t-900)/500),[64,64],clamp((t-2600)/400));
 for(const[x,y]of m.motion.targets)p.drawImage(images.target,x+s.tx-32,y+s.ty-57);
 p.drawImage(images.actor,s.pose%4*96,Math.floor(s.pose/4)*96,96,96,254,94,96,96);
 if(s.fx>=0)for(const[x,y]of m.motion.targets)effect(p,s.fx,x+s.tx,y+(s.fx===6?-Math.round(4*ease((t-2800)/400)):0),[64,104],s.fx===7?clamp((t-3200)/700):0,s.fx===4?ease((t-2400)/150):1);
 l.clearRect(0,0,768,432);l.save();l.scale(2,2);for(const[x]of m.motion.targets){const a=env(t,1800,2300,2650,3400)*.24,g=l.createRadialGradient(x,140,0,x,140,48);g.addColorStop(0,`rgba(136,177,210,${a})`);g.addColorStop(1,'rgba(45,60,110,0)');l.fillStyle=g;l.fillRect(x-48,92,96,96);}l.restore();
 o.clearRect(0,0,out.width,out.height);o.imageSmoothingEnabled=false;o.drawImage(back,0,0,out.width,out.height);if(!pixelOnly){o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);}o.imageSmoothingEnabled=false;o.drawImage(px,0,0,out.width,out.height);
 if(!pixelOnly&&s.hit){o.save();o.globalCompositeOperation='screen';o.globalAlpha=.6*s.hit;o.imageSmoothingEnabled=true;o.drawImage(light,0,0,out.width,out.height);o.restore();}
 if(!pixelOnly){o.save();o.scale(out.width/384,out.height/216);o.fillStyle=bg==='light'?'#302B31':'#CFC5BD';o.font='6px monospace';o.textAlign='center';o.fillText('THREE TRAINING TARGETS / PLACEHOLDERS',135,204);o.fillText('KURO / DARKGA',302,204);o.restore();}return s;
 }return {render,state:t=>state(t,m),pixelLayer:px,lightLayer:light};
}
class Playback{
 constructor(meta){this.meta=meta;this.reset();}
 reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}
 replay(){this.reset();this.playing=true;}
 seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}
 tick(ms){if(!this.playing)return [];let prev=this.time;this.time=clamp(prev+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues)if(c.ms>prev&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}
}
const api={create,state,Playback};if(typeof module!=='undefined')module.exports=api;else root.KuroDarkga=api;
})(typeof window!=='undefined'?window:globalThis);
