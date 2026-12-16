"""Rebuild compact native atlases, exact 4x previews, layers, review, and metadata."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import json

P=Path(__file__).resolve().parent
NN=Image.Resampling.NEAREST

def exact_index(image):
    a=np.array(image.convert("RGBA"));colours=np.unique(a.reshape(-1,4),axis=0)
    if len(colours)>256:raise ValueError("indexed export exceeds 256 colours")
    lookup={tuple(c):i for i,c in enumerate(colours)}
    indices=np.fromiter((lookup[tuple(c)] for c in a.reshape(-1,4)),dtype=np.uint8,count=a.shape[0]*a.shape[1]).reshape(a.shape[:2])
    out=Image.fromarray(indices,"P");palette=[]
    for colour in colours:palette.extend(colour[:3])
    palette.extend([0]*(768-len(palette)));out.putpalette(palette)
    out.info["transparency"]=bytes(int(c[3]) for c in colours)
    return out

def save_png(image,path):
    exact_index(image).save(path,optimize=True,compress_level=9)

def palette(image):
    a=np.array(image.convert("RGBA"))
    return sorted({"#%02X%02X%02X"%tuple(c[:3]) for c in a.reshape(-1,4) if c[3]})

actor=Image.open(P/"source/tetsugi-counter.cleaned-source.png").convert("RGBA")
ward=Image.open(P/"source/counter-ward.cleaned-source.png").convert("RGBA")
if actor.size!=(384,192) or ward.size!=(512,256):raise ValueError("cleaned source geometry changed")

for basename,image in [("tetsugi-counter",actor),("counter-ward",ward)]:
    save_png(image,P/f"{basename}.v01.png")
    image.resize((image.width*4,image.height*4),NN).save(P/f"{basename}.v01.4x.webp","WEBP",lossless=True,method=6,quality=100,exact=True)
    a=np.array(image);lum=a[:,:,:3].mean(2);layers={}
    for label,mask in [("highlights",lum>=130),("midtones",(lum>=50)&(lum<130)),("ink",lum<50)]:
        b=a.copy();b[~mask]=0;path=P/"source/layers"/f"{basename}.{label}.png";path.parent.mkdir(parents=True,exist_ok=True);save_png(Image.fromarray(b),path);layers[label]=str(path.relative_to(P))
    (P/"source/layers"/f"{basename}.layers.json").write_text(json.dumps({"canvas":list(image.size),"blend":"source-over","order":["ink","midtones","highlights"],"files":layers},indent=2)+"\n")

review=Image.new("RGBA",(424,436),"#20262C");draw=ImageDraw.Draw(review);font=ImageFont.load_default()
draw.text((8,4),"TETSUGI COUNTER V01 / STANCE AND WARD KEYS",font=font,fill="#DDD8CF")
for atlas,n,y0,prefix in [(actor,96,24,"TC"),(ward,128,232,"CW")]:
    for i in range(8):
        cell=atlas.crop(((i%4)*n,(i//4)*n,(i%4+1)*n,(i//4+1)*n)).resize((88,88),NN)
        x=8+(i%4)*104;y=y0+(i//4)*104
        draw.rectangle((x-1,y-1,x+88,y+88),outline="#777777");review.alpha_composite(cell,(x,y))
        draw.text((x,y+90),f"{prefix}{i+1:02d}",font=font,fill="#DDD8CF")
review.save(P/"review.v01.webp","WEBP",lossless=True,method=6,quality=100,exact=True)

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
 "editable_source":"cleaned native source plus separate ink, midtone, and highlight PNG layers",
 "raw_generation_source":"inspected during build but not published because the authenticated GitHub connector rejected blobs above its limit",
 "status":{"reference_available":True,"specified":True,"generated_built":True,"exported":True,"technically_checked":False,"artistically_approved":False,"engine_tested":False}}

for basename,image,n,prefix,pivot in [("tetsugi-counter",actor,96,"TC",[48,87]),("counter-ward",ward,128,"CW",[64,64])]:
    cells=[image.crop(((i%4)*n,(i//4)*n,(i%4+1)*n,(i//4+1)*n)) for i in range(8)]
    meta["atlases"][basename]={"file":f"{basename}.v01.png","preview_4x":f"{basename}.v01.4x.webp","size":[n*4,n*2],"cell":[n,n],"columns":4,"rows":2,"gutter":0,"outer_margin":0,"safe_bounds_inclusive":[8,8,n-9,n-9],"palette":palette(image),"alpha":[0,255],"frames":[{"id":f"{prefix}{i+1:02d}","row":i//4+1,"column":i%4+1,"rect":[i%4*n,i//4*n,n,n],"pivot":pivot,"bounds_exclusive":list(cell.getbbox())} for i,cell in enumerate(cells)]}
(P/"timeline.v01.json").write_text(json.dumps(meta,indent=2)+"\n")
print("Rebuilt compact actor, ward, exact 4x previews, editable layers, and metadata.")
