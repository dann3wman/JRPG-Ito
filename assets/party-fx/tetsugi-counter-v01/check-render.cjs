const fs=require('fs'),{createCanvas,loadImage}=require('@napi-rs/canvas'),api=require('./render.js'),m=require('./timeline.v01.json');
(async()=>{const images={};
for(const[k,file]of Object.entries({actor:'tetsugi-counter.v01.png',fx:'counter-ward.v01.png'}))images[k]=await loadImage(__dirname+'/'+file);
const r=api.create(createCanvas,images,m),out=createCanvas(384,216);let samples=0;
for(let t=0;t<=4000;t+=10){r.render(out,t);
 for(const[canvas,res]of[[r.pixelLayer,1],[r.lightLayer,2]]){const d=canvas.getContext('2d').getImageData(0,0,canvas.width,canvas.height).data;
  for(let i=3;i<d.length;i+=4)if(d[i]){const q=(i-3)/4,x=q%canvas.width,y=Math.floor(q/canvas.width);
   if(x<8*res||y<8*res||x>=376*res||y>=208*res)throw Error('clipped layer '+t);
   if(res===1&&d[i]!==255)throw Error('nonbinary pixel layer '+t);
  }
 }samples++;
}
fs.writeFileSync(__dirname+'/render-validation.json',JSON.stringify({samples,step_ms:10,pixel_alpha_binary:true,pixel_and_light_within_scene_safe_bounds:true},null,2)+'\n');
console.log('401 rendered states: pixel alpha and layer bounds pass.');})();
