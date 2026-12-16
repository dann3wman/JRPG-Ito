const fs=require("fs"),path=require("path");
const {createCanvas,loadImage}=require("@napi-rs/canvas");
const api=require("./render.js"),P=__dirname;
(async()=>{
  const metadata=JSON.parse(fs.readFileSync(path.join(P,"timeline.v01.json")));
  const names={actor:"ren-quick-shot-actor.v01.png",fx:"ren-quick-shot-fx.v01.png",target:"target-context.png"},images={};
  for(const[key,value]of Object.entries(names))images[key]=await loadImage(path.join(P,value));
  const renderer=api.create(createCanvas,images,metadata),output=createCanvas(1536,864),native=createCanvas(384,216);
  const destination=process.argv[2]||path.join(P,"frames");fs.mkdirSync(destination,{recursive:true});
  for(let index=0;index<168;index+=1){renderer.render(output,index*1000/60);fs.writeFileSync(path.join(destination,`${String(index).padStart(4,"0")}.png`),output.toBuffer("image/png"));}
  for(const theme of ["light","dark"]){renderer.render(output,950,theme);fs.writeFileSync(path.join(P,`scene.${theme}.v01.png`),output.toBuffer("image/png"));}
  renderer.render(native,950,"dark",true);fs.writeFileSync(path.join(P,"scene.pixel-native.v01.png"),native.toBuffer("image/png"));
  renderer.render(output,950,"dark",true);fs.writeFileSync(path.join(P,"scene.pixel-4x.v01.png"),output.toBuffer("image/png"));
  for(const [name,time]of [["anticipation",480],["contact",950],["residue",1240],["recovery",2100]]){renderer.render(output,time,"dark");fs.writeFileSync(path.join(P,`sample.${name}.v01.png`),output.toBuffer("image/png"));}
  let html=fs.readFileSync(path.join(P,"player.template.html"),"utf8");
  html=html.replace("/*RENDERER*/",fs.readFileSync(path.join(P,"render.js"),"utf8")).replace("/*METADATA*/",JSON.stringify(metadata));
  for(const[key,value]of Object.entries(names))html=html.replace(`__${key.toUpperCase()}__`,"data:image/png;base64,"+fs.readFileSync(path.join(P,value)).toString("base64"));
  fs.writeFileSync(path.join(P,"ren-quick-shot.v01.html"),html);
  console.log("Exported 168 frames, two backgrounds, four review samples, pixel-only checks, and a self-contained player.");
})();
