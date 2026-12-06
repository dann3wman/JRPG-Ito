"""Deterministic raster cleanup, registration, packing and editable layer exports."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np, json, io, zipfile, xml.etree.ElementTree as ET, hashlib
P=Path(__file__).resolve().parent
NN=Image.Resampling.NEAREST

def palette_map(cells, colours):
    pixels=np.concatenate([np.array(im).reshape(-1,4) for im in cells]); rgb=pixels[pixels[:,3]>0,:3]
    pal=Image.fromarray(rgb.reshape(1,-1,3)).quantize(colors=colours,method=Image.Quantize.MEDIANCUT)
    palette=pal.getpalette()[:colours*3]
    result=[]
    for im in cells:
        out=im.convert('RGB').quantize(palette=pal,dither=Image.Dither.NONE).convert('RGBA');out.putalpha(im.getchannel('A'))
        a=np.array(out);a[a[:,:,3]==0]=0;result.append(Image.fromarray(a))
    return result,['#%02X%02X%02X'%tuple(palette[i:i+3]) for i in range(0,len(palette),3)]

def source_cells(file,rows):
    a=np.array(Image.open(P/'source'/file).convert('RGBA'))
    threshold=np.full(a.shape[:2],200)
    if file=='cura-hands.generated.png':threshold[:,:]=220
    a[:,:,3]=np.where(a[:,:,3]>=threshold,255,0)
    a[a[:,:,3]==0]=0
    # Remove low-alpha generated haze, preserving all opaque colour clusters.
    h,w=a.shape[:2]
    return [Image.fromarray(a[round(i//4*h/rows):round((i//4+1)*h/rows),round(i%4*w/4):round((i%4+1)*w/4)]) for i in range(rows*4)]

def pack(cells,n):
    im=Image.new('RGBA',(n*4,n*((len(cells)+3)//4)))
    for i,c in enumerate(cells):im.paste(c,((i%4)*n,(i//4)*n))
    return im

def ora(name,im):
    a=np.array(im);lum=a[:,:,:3].mean(2)
    root=ET.Element('image',w=str(im.width),h=str(im.height),name=name);stack=ET.SubElement(root,'stack')
    layers=[]
    for label,mask in [('Highlights',lum>=100),('Midtones',(lum>=40)&(lum<100)),('Ink and cavities',lum<40)]:
        b=a.copy();b[~mask]=0;layer=Image.fromarray(b);layers.append(layer)
        ET.SubElement(stack,'layer',name=label,src=f'data/layer{len(layers)}.png',opacity='1.0',visibility='visible',x='0',y='0',**{'composite-op':'svg:src-over'})
    with zipfile.ZipFile(P/name,'w') as z:
        z.writestr('mimetype','image/openraster',compress_type=zipfile.ZIP_STORED)
        z.writestr('stack.xml',ET.tostring(root))
        for i,l in enumerate(layers):
            b=io.BytesIO();l.save(b,format='PNG');z.writestr(f'data/layer{i+1}.png',b.getvalue())
        b=io.BytesIO();im.save(b,format='PNG');z.writestr('mergedimage.png',b.getvalue())

im=Image.open(P/'source/natsu-cast.review81.png').convert('RGBA')
actor=[im.crop((i%4*96,i//4*96,i%4*96+96,i//4*96+96)) for i in range(8)]
pal_actor=sorted({'#%02X%02X%02X'%tuple(x[:3]) for x in np.array(im).reshape(-1,4) if x[3]})

fx=[]
for i,src in enumerate(source_cells('cura-hands.generated.png',2)):
    out=Image.new('RGBA',(128,128));size=(96,96)
    small=src.resize(size,NN)
    out.paste(small,((128-size[0])//2,(128-size[1])//2))
    fx.append(out)
fx,pal_fx=palette_map(fx,16)
for name,cells,n in [('natsu-cast',actor,96),('cura-hands',fx,128)]:
    im=pack(cells,n);im.save(P/f'{name}.v01.png');im.resize((im.width*4,im.height*4),NN).save(P/f'{name}.v01.4x.png');ora(f'{name}.v01.ora',im)
review=Image.new('RGBA',(552,664),'#20262c');d=ImageDraw.Draw(review);font=ImageFont.load_default()
def text(x,y,s):
    mask=Image.new('1',(540,14));ImageDraw.Draw(mask).text((0,0),s,font=font,fill=1);review.paste('#ddd8cf',(x,y),mask)
text(8,4,'NATSU CURA V01 / SPECTRAL HANDS / SINGLE HEAL')
for cells,n,oy,prefix in [(actor,96,24,'NR'),(fx,128,368,'RL')]:
    for i,c in enumerate(cells):
        x=8+(i%4)*136;y=oy+(i//4)*(n+16)
        d.rectangle((x-1,y-1,x+n,y+n),outline='#777777');review.alpha_composite(c,(x,y));text(x,y+n+2,f'{prefix}{i+1:02d}')
review.save(P/'review.v01.png');review.resize((2208,2656),NN).save(P/'review.v01.4x.png')
meta={'action':'Natsu: Cura','version':1,'duration_ms':4600,'fps':60,'loop':False,
 'terminal':'All effects and light hidden; actors return to ready. No gameplay mutation.',
 'scene':{'native':[384,216],'output':[1536,864],'origin':'top-left','baseline':180,'safe_bounds_inclusive':[8,8,375,207],'actor_feet':[302,180],'target_feet':[104,180],'facing':'left'},
 'atlases':{},
 'actor_track':[{'frame':f,'ms':ms} for f,ms in [(0,300),(1,200),(2,600),(3,900),(4,400),(5,400),(6,500),(7,1300)]],
 'effect_track':[{'frame':i,'ms':d} for i,d in enumerate([300,350,450,500,200,300,400,400])],
 'effect_start_ms':800,'effect_hide_ms':3700,
 'cues':[{'name':n,'ms':t} for n,t in [('cast',800),('cura_activation',2400),('effect_clear',3700),('action_complete',4600)]],
 'gameplay_events':'Visual cues only. Canon Cura heals one ally about twice Cure. One visual healing contact only; no HP calculation or dispatch, status or balance changes.',
 'motion':{'target_x_keys':[[0,104],[4600,104]],'target_y_keys':[[0,180],[2400,180],[2650,179],[3150,180],[4600,180]],'effect_center':[104,140],'effect_light_center':[104,140],
 'effect_transforms':[{'start_ms':a,'end_ms':b,'scale':[c,d],'rotation_deg':[e,f]} for a,b,c,d,e,f in [(800,1100,.75,.85,0,0),(1100,1450,.85,.9,0,0),(1450,1900,.9,1,0,0),(1900,2400,1,.88,0,0),(2400,2600,.88,1,0,0),(2600,2900,1,1.02,0,0),(2900,3300,1,.95,0,-8),(3300,3700,.95,1,0,0)]],
 'runtime_transforms':'Eight new spectral hand drawings. Centre pivot64,64; hands expand then gently compress for contact, open to ribbons, rise and dissolve by fixed Bayer mask. Ally breath lift1px and settle. Eight unchanged Natsu poses. No camera shake.',
 'light_envelope_ms':[1000,1900,2650,3500]},
 'layers':[{'name':'background','resolution':[384,216],'alpha':'opaque','blend':'source-over','filter':'nearest','preview_scale':4},
 {'name':'rear ivory-rose light','resolution':[768,432],'alpha':'continuous','blend':'source-over','filter':'linear','preview_scale':2},
 {'name':'native shadow, hands, ally, actor; healing hands above ally','resolution':[384,216],'alpha':[0,255],'blend':'source-over','filter':'nearest','preview_scale':4},
 {'name':'ivory-rose activation light','resolution':[768,432],'alpha':'continuous','blend':'screen','filter':'linear','preview_scale':2}],
 'status':{'reference_available':True,'specified':True,'generated_built':True,'exported':False,'technically_checked':False,'artistically_approved':False,'engine_tested':False}}
for name,cells,n,palette,prefix,labels in [('natsu-cast',actor,96,pal_actor,'NR',['ready','anticipation','prayer','charge','release','follow through','recovery','settle']),('cura-hands',fx,128,pal_fx,'RL',['curled fingers','unfold','cradle','enclose','healing contact','release','ribbons','residue'])]:
 meta['atlases'][name]={'file':name+'.v01.png','size':[n*4,n*((len(cells)+3)//4)],'cell':[n,n],'columns':4,'rows':(len(cells)+3)//4,'gutter':0,'outer_margin':0,'safe_bounds_inclusive':[8,8,n-9,n-9],'palette':palette,'alpha':[0,255],'frames':[{'id':f'{prefix}{i+1:02d}','state':labels[i],'row':i//4+1,'column':i%4+1,'rect':[i%4*n,i//4*n,n,n],'pivot':[48,87] if n==96 else [64,64],'bounds_exclusive':im.getbbox()} for i,im in enumerate(cells)]}
(P/'timeline.v01.json').write_text(json.dumps(meta,indent=2)+'\n')
print('Built eight new Cura effect drawings; eight corrected Natsu poses reused.')
