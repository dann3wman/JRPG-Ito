const fs=require('fs'),path=require('path'),{createCanvas,loadImage}=require('@napi-rs/canvas');
const api=require('./render.js'),P=__dirname;
(async()=>{const m=JSON.parse(fs.readFileSync(path.join(P,'timeline.v01.json')));
const names={actor:'tetsugi-counter.v01.png',fx:'counter-ward.v01.png'},images={};
for(const[k,v]of Object.entries(names))images[k]=await loadImage(path.join(P,v));
const r=api.create(createCanvas,images,m),out=createCanvas(1536,864),native=createCanvas(384,216);
const dest=process.argv[2]||path.join(P,'frames');fs.mkdirSync(dest,{recursive:true});
for(let i=0;i<240;i++){r.render(out,i*1000/60);fs.writeFileSync(path.join(dest,`${String(i).padStart(4,'0')}.png`),out.toBuffer('image/png'));}
for(const bg of ['light','dark']){r.render(out,1900,bg);fs.writeFileSync(path.join(P,`scene.${bg}.v01.png`),out.toBuffer('image/png'));}
r.render(native,1900,'dark',true);fs.writeFileSync(path.join(P,'scene.pixel-native.v01.png'),native.toBuffer('image/png'));
r.render(out,1900,'dark',true);fs.writeFileSync(path.join(P,'scene.pixel-4x.v01.png'),out.toBuffer('image/png'));
fs.writeFileSync(path.join(P,'scene.pixel-layer.v01.png'),r.pixelLayer.toBuffer('image/png'));
fs.writeFileSync(path.join(P,'scene.light-layer.v01.png'),r.lightLayer.toBuffer('image/png'));
let html=fs.readFileSync(path.join(P,'player.template.html'),'utf8');
html=html.replace('/*RENDERER*/',fs.readFileSync(path.join(P,'render.js'),'utf8')).replace('/*METADATA*/',JSON.stringify(m));
for(const[k,v]of Object.entries(names))html=html.replace(`__${k.toUpperCase()}__`,'data:image/png;base64,'+fs.readFileSync(path.join(P,v)).toString('base64'));
fs.writeFileSync(path.join(P,'tetsugi-counter.v01.html'),html);
console.log('Exported 240 frames, two backgrounds, separated layers, and self-contained player.');})();
