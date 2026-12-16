(function(root){
  const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
  const ease=u=>{u=clamp(u);return u*u*(3-2*u);};
  const keys=(t,k)=>{for(let i=1;i<k.length;i++){if(t<k[i][0]){const a=k[i-1],b=k[i];return a[1]+(b[1]-a[1])*ease((t-a[0])/(b[0]-a[0]));}}return k.at(-1)[1];};
  const track=(t,items,start=0)=>{t-=start;if(t<0)return-1;for(let i=0;i<items.length;i++){if(t<items[i].duration_ms)return items[i].frame;t-=items[i].duration_ms;}return-1;};
  const env=(t,a,b,c,d)=>t<a||t>=d?0:t<b?ease((t-a)/(b-a)):t<c?1:1-ease((t-c)/(d-c));

  function state(t,m){
    t=clamp(t,0,m.duration_ms);
    return {t,pose:Math.max(0,track(t,m.actor_track)),fx:track(t,m.effect_track.frames,m.effect_track.start_ms),ax:Math.round(keys(t,m.motion.actor_x_keys)),tx:Math.round(keys(t,m.motion.target_x_keys)),flash:env(t,1020,1100,1140,1340),phase:t<580?'PREPARE':t<980?'BUILDUP':t<1240?'CONTACT':t<1800?'RESIDUE':'RECOVERY'};
  }

  function create(canvas,images,m){
    const ctx=canvas.getContext('2d');
    function sprite(img,size,frame,x,y,pivot){ctx.drawImage(img,frame%4*size,Math.floor(frame/4)*size,size,size,Math.round(x-pivot[0]),Math.round(y-pivot[1]),size,size);}
    function render(t,bg='dark'){
      const s=state(t,m);ctx.clearRect(0,0,384,216);ctx.imageSmoothingEnabled=false;
      ctx.fillStyle=bg==='light'?'#C4C2B4':'#101D26';ctx.fillRect(0,0,384,216);
      ctx.fillStyle=bg==='light'?'#B5B4AB':'#14242B';ctx.fillRect(0,183,384,33);
      ctx.fillStyle=bg==='light'?'#8D8D86':'#0B151C';ctx.fillRect(88,180,32,3);ctx.fillRect(274,180,32,3);
      if(s.flash){ctx.save();ctx.globalCompositeOperation='screen';const g=ctx.createRadialGradient(s.tx,140,0,s.tx,140,34);g.addColorStop(0,`rgba(239,218,206,${s.flash*.6})`);g.addColorStop(.35,`rgba(160,73,98,${s.flash*.28})`);g.addColorStop(1,'rgba(40,24,48,0)');ctx.fillStyle=g;ctx.fillRect(s.tx-34,106,68,68);ctx.restore();}
      if(s.fx>=0)sprite(images.fx,128,s.fx,s.tx+14,139,[64,64]);ctx.drawImage(images.target,s.tx-32,116);sprite(images.actor,96,s.pose,s.ax,180,[48,87]);
      ctx.fillStyle=bg==='light'?'#302B31':'#D7CEC5';ctx.font='6px monospace';ctx.fillText('TARGET / PLACEHOLDER',64,207);ctx.fillText('MIREN / QUICK HIT',238,207);
      return s;
    }
    return {render,state:t=>state(t,m)};
  }

  class Playback{
    constructor(meta){this.meta=meta;this.reset();}
    reset(){this.time=0;this.playing=false;this.history=[];this.armed=new Set(this.meta.cues.map(c=>c.name));}
    replay(){this.reset();this.playing=true;}
    seek(t){this.time=clamp(t,0,this.meta.duration_ms);for(const c of this.meta.cues)if(c.ms<=this.time)this.armed.delete(c.name);}
    tick(ms){if(!this.playing)return[];const before=this.time;this.time=clamp(this.time+ms,0,this.meta.duration_ms);const fired=[];for(const c of this.meta.cues){if(c.ms>before&&c.ms<=this.time&&this.armed.has(c.name)){this.armed.delete(c.name);this.history.push(c.name);fired.push(c.name);}}if(this.time===this.meta.duration_ms)this.playing=false;return fired;}
  }
  const api={state,create,Playback};if(typeof module!=='undefined')module.exports=api;else root.MirenQuickHit=api;
})(typeof window!=='undefined'?window:globalThis);
