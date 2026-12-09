"""Build Tetsugi Counter native atlases, layered sources, review, and metadata."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import json, io, zipfile, xml.etree.ElementTree as ET

P=Path(__file__).resolve().parent
NN=Image.Resampling.NEAREST

def source_cells(name):
    image=Image.open(P/"source"/name).convert("RGBA")
    if image.size!=(1536,1024): raise ValueError(f"unexpected source size {image.size}")
    a=np.array(image);a[:,:,3]=np.where(a[:,:,3]>=200,255,0);a[a[:,:,3]==0]=0
    return [Image.fromarray(a[(i//4)*512:(i//4+1)*512,(i%4)*384:(i%4+1)*384]) for i in range(8)]

def palette_map(cells,colours):
    px=np.concatenate([np.array(im).reshape(-1,4) for im in cells]);rgb=px[px[:,3]>0,:3]
    pal=Image.fromarray(rgb.reshape(1,-1,3)).quantize(colors=colours,method=Image.Quantize.MEDIANCUT)
    raw=pal.getpalette()[:colours*3];result=[]
    for im in cells:
        out=im.convert("RGB").quantize(palette=pal,dither=Image.Dither.NONE).convert("RGBA")
        out.putalpha(im.getchannel("A"));a=np.array(out);a[a[:,:,3]==0]=0;result.append(Image.fromarray(a))
    return result,["#%02X%02X%02X"%tuple(raw[i:i+3]) for i in range(0,len(raw),3)]

def pack(cells,n):
    out=Image.new("RGBA",(n*4,n*2))
    for i,cell in enumerate(cells):out.paste(cell,((i%4)*n,(i//4)*n))
    return out

def write_ora(filename,title,image):
    a=np.array(image);lum=a[:,:,:3].mean(2)
    root=ET.Element("image",w=str(image.width),h=str(image.height),name=title);stack=ET.SubElement(root,"stack");layers=[]
    for label,mask in [("Highlights",lum>=130),("Midtones",(lum>=50)&(lum<130)),("Ink and cavities",lum<50)]:
        b=a.copy();b[~mask]=0;layers.append(Image.fromarray(b))
        ET.SubElement(stack,"layer",name=label,src=f"data/layer{len(layers)}.png",opacity="1.0",visibility="visible",x="0",y="0",**{"composite-op":"svg:src-over"})
    with zipfile.ZipFile(P/filename,"w") as z:
        z.writestr("mimetype","image/openraster",compress_type=zipfile.ZIP_STORED);z.writestr("stack.xml",ET.tostring(root))
        for i,layer in enumerate(layers,1):
            b=io.BytesIO();layer.save(b,format="PNG");z.writestr(f"data/layer{i}.png",b.getvalue())
        b=io.BytesIO();image.save(b,format="PNG");z.writestr("mergedimage.png",b.getvalue())

# One fixed full-cell transform preserves the generator's registration.
actor=[]
for src in source_cells("tetsugi-counter.generated.png"):
    out=Image.new("RGBA",(96,96));out.paste(src.resize((60,80),NN),(18,10));actor.append(out)
actor,pal_actor=palette_map(actor,24)
ward=[]
for src in source_cells("counter-ward.generated.png"):
    out=Image.new("RGBA",(128,128));out.paste(src.resize((96,128),NN),(16,0));ward.append(out)
ward,pal_ward=palette_map(ward,16)
for basename,title,cells,n in [("tetsugi-counter","Tetsugi Counter actor keys",actor,96),("counter-ward","Counter ward effect keys",ward,128)]:
    atlas=pack(cells,n);atlas.save(P/f"{basename}.v01.png");atlas.resize((atlas.width*4,atlas.height*4),NN).save(P/f"{basename}.v01.4x.png");write_ora(f"{basename}.v01.ora",title,atlas)

review=Image.new("RGBA",(552,552),"#20262C");draw=ImageDraw.Draw(review);font=ImageFont.load_default()
def label(x,y,value):
    mask=Image.new("1",(540,14));ImageDraw.Draw(mask).text((0,0),value,font=font,fill=1);review.paste("#DDD8CF",(x,y),mask)
label(8,4,"TETSUGI COUNTER V01 / STANCE AND WARD KEYS")
for cells,n,y0,prefix in [(actor,96,24,"TC"),(ward,128,256,"CW")]:
    for i,cell in enumerate(cells):
        x=8+(i%4)*136;y=y0+(i//4)*(n+16);draw.rectangle((x-1,y-1,x+n,y+n),outline="#777777");review.alpha_composite(cell,(x,y));label(x,y+n+2,f"{prefix}{i+1:02d}")
review.save(P/"review.v01.png");review.resize((2208,2208),NN).save(P/"review.v01.4x.png")

meta={
 "action":"Tetsugi: Counter","version":1,"duration_ms":4000,"fps":60,"loop":False,
 "terminal":"ward hidden; actor returned to ready; persistent Counter state remains engine-owned",
 "scene":{"native":[384,216],"output":[1536,864],"origin":"top-left","baseline":180,"safe_bounds_inclusive":[8,8,375,207],"actor_feet":[236,180],"effect_pivot":[236,137],"facing":"left"},
 "atlases":{},
 "actor_track":[{"frame":f,"ms":ms} for f,ms in [(0,300),(1,250),(2,300),(3,450),(4,500),(5,550),(6,350),(7,300),(0,1000)]],
 "effect_track":[{"frame":f,"ms":ms} for f,ms in enumerate([200,250,300,400,450,350,300,200])],
 "effect_start_ms":700,"effect_hide_ms":3150,
 "cues":[{"name":"brace","ms":850,"kind":"visual"},{"name":"counter_armed","ms":1900,"kind":"gameplay"},{"name":"effect_clear","ms":3150,"kind":"visual"},{"name":"action_complete","ms":4000,"kind":"visual"}],
 "gameplay_events":[{"name":"counter_armed","ms":1900,"policy":"arms existing Counter-until-next-turn rule; retaliation remains engine-owned"}],
 "motion":{"caster":"fixed feet; eight distinct drawn keys and nine exposures; no runtime actor transform","ward":"eight distinct drawn keys at fixed integer pivot; no runtime scale, rotation, or random offset","smooth_light":"deterministic opacity envelopes only"},
 "layers":[
  {"name":"background","resolution":[384,216],"alpha":"opaque","blend":"source-over","filter":"nearest","preview_scale":4},
  {"name":"rear ward light","resolution":[768,432],"alpha":"continuous","blend":"source-over","filter":"linear","preview_scale":2},
  {"name":"actor and counter ward","resolution":[384,216],"alpha":[0,255],"blend":"source-over","filter":"nearest","preview_scale":4},
  {"name":"activation glint","resolution":[768,432],"alpha":"continuous","blend":"screen","filter":"linear","preview_scale":2}],
 "status":{"reference_available":True,"specified":True,"generated_built":True,"exported":True,"technically_checked":False,"artistically_approved":False,"engine_tested":False}}
for basename,cells,n,palette,prefix,pivot in [("tetsugi-counter",actor,96,pal_actor,"TC",[48,87]),("counter-ward",ward,128,pal_ward,"CW",[64,64])]:
    meta["atlases"][basename]={"file":f"{basename}.v01.png","size":[n*4,n*2],"cell":[n,n],"columns":4,"rows":2,"gutter":0,"outer_margin":0,"safe_bounds_inclusive":[8,8,n-9,n-9],"palette":palette,"alpha":[0,255],"frames":[{"id":f"{prefix}{i+1:02d}","row":i//4+1,"column":i%4+1,"rect":[i%4*n,i//4*n,n,n],"pivot":pivot,"bounds_exclusive":list(cell.getbbox())} for i,cell in enumerate(cells)]}
(P/"timeline.v01.json").write_text(json.dumps(meta,indent=2)+"\n")
print("Built eight new actor drawings and eight new ward drawings with layered sources.")
