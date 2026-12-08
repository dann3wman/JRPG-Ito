"""Clean generated Counter-Melody art, register it, and export editable sources."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np, json, io, zipfile, xml.etree.ElementTree as ET

P = Path(__file__).resolve().parent
NN = Image.Resampling.NEAREST

def source_cells(name):
    source = Image.open(P / "source" / name).convert("RGBA"); w, h = source.size
    return [source.crop((round((i%4)*w/4), round((i//4)*h/2), round((i%4+1)*w/4), round((i//4+1)*h/2))) for i in range(8)]

def clean_and_fit(cells, size, inset, threshold, bottom=None):
    cleaned=[]; boxes=[]
    for cell in cells:
        a=np.array(cell); a[:,:,3]=np.where(a[:,:,3]>=threshold,255,0); a[a[:,:,3]==0]=0
        im=Image.fromarray(a); cleaned.append(im); boxes.append(im.getbbox())
    max_w=max(b[2]-b[0] for b in boxes if b); max_h=max(b[3]-b[1] for b in boxes if b)
    scale=min((size-inset*2)/max_w,(size-inset*2)/max_h); result=[]
    for cell in cleaned:
        resized=cell.resize((max(1,round(cell.width*scale)),max(1,round(cell.height*scale))),NN); box=resized.getbbox()
        out=Image.new("RGBA",(size,size)); x=size//2-round((box[0]+box[2])/2)
        y=(bottom-box[3]) if bottom is not None else size//2-round((box[1]+box[3])/2)
        out.alpha_composite(resized,(x,y)); result.append(out)
    return result

def palette_map(cells,colours):
    pixels=np.concatenate([np.array(im).reshape(-1,4) for im in cells]); rgb=pixels[pixels[:,3]>0,:3]
    pal=Image.fromarray(rgb.reshape(1,-1,3)).quantize(colors=colours,method=Image.Quantize.MEDIANCUT); palette=pal.getpalette()[:colours*3]; result=[]
    for im in cells:
        out=im.convert("RGB").quantize(palette=pal,dither=Image.Dither.NONE).convert("RGBA"); out.putalpha(im.getchannel("A"))
        a=np.array(out); a[a[:,:,3]==0]=0; result.append(Image.fromarray(a))
    return result,["#%02X%02X%02X"%tuple(palette[i:i+3]) for i in range(0,len(palette),3)]

def pack(cells,n):
    atlas=Image.new("RGBA",(n*4,n*2))
    for i,cell in enumerate(cells): atlas.alpha_composite(cell,((i%4)*n,(i//4)*n))
    return atlas

def ora(name,im,layer_names):
    a=np.array(im); lum=a[:,:,:3].mean(2); masks=[lum<55,(lum>=55)&(lum<150),lum>=150]
    root=ET.Element("image",w=str(im.width),h=str(im.height),name=name); stack=ET.SubElement(root,"stack"); layers=[]
    for label,mask in zip(layer_names,masks):
        b=a.copy(); b[~mask]=0; layers.append(Image.fromarray(b))
        ET.SubElement(stack,"layer",name=label,src=f"data/layer{len(layers)}.png",opacity="1.0",visibility="visible",x="0",y="0",**{"composite-op":"svg:src-over"})
    with zipfile.ZipFile(P/name,"w") as z:
        z.writestr("mimetype","image/openraster",compress_type=zipfile.ZIP_STORED); z.writestr("stack.xml",ET.tostring(root))
        for i,layer in enumerate(layers):
            b=io.BytesIO(); layer.save(b,format="PNG"); z.writestr(f"data/layer{i+1}.png",b.getvalue())
        b=io.BytesIO(); im.save(b,format="PNG"); z.writestr("mergedimage.png",b.getvalue())

actor=clean_and_fit(source_cells("sayo-counter-cast.generated.png"),96,10,220,bottom=86)
# All poses remain planted. Copy only the measured boots, never the skirt or hair.
boot=actor[0].crop((25,78,72,87))
for im in actor:
    im.paste((0,0,0,0),(25,78,72,87)); im.alpha_composite(boot,(25,78))
actor,actor_palette=palette_map(actor,24)
fx=clean_and_fit(source_cells("counter-seal.generated.png"),128,8,220); fx,fx_palette=palette_map(fx,16)

for name,cells,n,layers in [("sayo-counter-cast",actor,96,["Ink and cavities","Choir dress and skin","Silver highlights"]),("counter-seal",fx,128,["Trapped voice","Slate counter-arcs","Ivory seal"])]:
    atlas=pack(cells,n); atlas.save(P/f"{name}.v01.png"); atlas.resize((atlas.width*4,atlas.height*4),NN).save(P/f"{name}.v01.4x.png"); ora(f"{name}.v01.ora",atlas,layers)

review=Image.new("RGBA",(552,552),"#20262c"); d=ImageDraw.Draw(review); font=ImageFont.load_default()
def label(x,y,value):
    mask=Image.new("1",(540,14)); ImageDraw.Draw(mask).text((0,0),value,font=font,fill=1); review.paste("#ddd8cf",(x,y),mask)
label(8,4,"SAYO COUNTER-MELODY V01 / CATCH AND CLOSE THE VOICE")
for cells,n,oy,prefix in [(actor,96,24,"SC"),(fx,128,256,"CM")]:
    for i,cell in enumerate(cells):
        x=8+(i%4)*136; y=oy+(i//4)*(n+16); d.rectangle((x-1,y-1,x+n,y+n),outline="#777777")
        review.alpha_composite(cell,(x,y)); label(x,y+n+2,f"{prefix}{i+1:02d}")
review.save(P/"review.v01.png"); review.resize((2208,2208),NN).save(P/"review.v01.4x.png")

meta={"action":"Sayo: Counter-Melody","version":1,"duration_ms":4600,"fps":60,"loop":False,
 "preview_loop":"none; Replay resets actor, effect, ward and cue history","gameplay_policy":"one-shot activation; persistent combat state belongs to the engine","terminal":"effect hidden; Sayo ready; preview ward cleared",
 "scene":{"native":[384,216],"output":[1536,864],"origin":"top-left","baseline":180,"safe_bounds_inclusive":[8,8,375,207],"caster_feet":[280,180],"effect_pivot":[170,126],"facing":"left"},"atlases":{},
 "actor_track":[{"frame":f,"ms":ms} for f,ms in [(0,350),(1,300),(2,350),(3,450),(4,500),(5,550),(6,500),(7,400),(0,1200)]],
 "effect_track":[{"frame":i,"ms":ms} for i,ms in enumerate([300,350,400,450,500,450,350,300])],"effect_start_ms":750,"effect_hide_ms":3850,
 "cues":[{"name":"listen","ms":450,"kind":"visual"},{"name":"counter_armed","ms":2250,"kind":"gameplay","count":1,"effect":"cancel the next enemy sound attack on the party"},{"name":"effect_clear","ms":3850,"kind":"visual"},{"name":"action_complete","ms":4600,"kind":"visual"}],
 "gameplay_events":"Exactly one counter_armed cue. No damage, HP, MP, target, status-duration, or balance mutation.",
 "motion":{"caster":"fixed integer position; eight distinct drawn poses and held exposures","effect_x_keys":[[0,40],[750,40],[1400,110],[1800,170],[4600,170]],"effect_y_keys":[[0,126],[4600,126]],"effect":"incoming waveform translates left-to-right, then authored seal drawings hold at the counter point","interpolation":"smoothstep rounded to native integer pixels; no random offsets"},
 "layers":[{"name":"background","resolution":[384,216],"alpha":"opaque","blend":"source-over","filter":"nearest","preview_scale":4},{"name":"counter seal and caster","resolution":[384,216],"alpha":[0,255],"blend":"source-over","filter":"nearest","preview_scale":4},{"name":"rear voice wake","resolution":[768,432],"alpha":"continuous","blend":"source-over","filter":"linear","preview_scale":2},{"name":"activation light","resolution":[768,432],"alpha":"continuous","blend":"screen","filter":"linear","preview_scale":2}],
 "reuse":{"art":"none","runtime":"deterministic player/export structure adapted from the established party-fx pipeline"},
 "status":{"reference_available":True,"specified":True,"generated_built":True,"exported":True,"technically_checked":False,"artistically_approved":False,"engine_tested":False}}

for name,cells,n,palette,prefix,pivot in [("sayo-counter-cast",actor,96,actor_palette,"SC",[48,86]),("counter-seal",fx,128,fx_palette,"CM",[64,64])]:
    meta["atlases"][name]={"file":name+".v01.png","size":[n*4,n*2],"cell":[n,n],"columns":4,"rows":2,"gutter":0,"outer_margin":0,"safe_bounds_inclusive":[8,8,n-9,n-9],"palette":palette,"alpha":[0,255],"frames":[{"id":f"{prefix}{i+1:02d}","row":i//4+1,"column":i%4+1,"rect":[i%4*n,i//4*n,n,n],"pivot":pivot,"bounds_exclusive":cell.getbbox()} for i,cell in enumerate(cells)]}
states={"sayo-counter-cast":["ready","listen","compressed anticipation","throat guard","fork strike","counter-note apex","sustained ward","recovery"],"counter-seal":["incoming voice","voice folds","counter-arcs widen","fork lattice clamps","closed-mouth activation","trapped voice fractures","hollow ward","residue"]}
for name,labels in states.items():
    for frame,state in zip(meta["atlases"][name]["frames"],labels): frame["state"]=state
(P/"timeline.v01.json").write_text(json.dumps(meta,indent=2)+"\n")
print("Built eight new Sayo keys and eight new Counter-Melody effect keys.")
