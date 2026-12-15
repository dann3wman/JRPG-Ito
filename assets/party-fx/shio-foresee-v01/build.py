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

def source_cells(file):
    a=np.array(Image.open(P/'source'/file).convert('RGBA'))
    a[:,:,3]=np.where((a[:,:,3]>=128),255,0)
    a[a[:,:,3]==0]=0
    h,w=a.shape[:2]
    xs=[round(i*w/4) for i in range(5)];ys=[round(i*h/2) for i in range(3)]
    return [Image.fromarray(a[ys[i//4]:ys[i//4+1],xs[i%4]:xs[i%4+1]]) for i in range(8)]

def pack(cells,n):
    im=Image.new('RGBA',(n*4,n*2))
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

actor=[]
for src in source_cells('shio-foresee.generated.png'):
    out=Image.new('RGBA',(96,96));small=src.resize((84,90),NN);out.paste(small,(6,0));actor.append(out)
# Register only the central boot mass. Extended hands and robe tails remain authored.
anchor=actor[0].crop((24,74,72,90)).getbbox()
for i,im in enumerate(actor):
    box=im.crop((24,74,72,90)).getbbox();dx=0 if box is None else round((anchor[0]+anchor[2]-box[0]-box[2])/2)
    fixed=Image.new('RGBA',(96,96));fixed.paste(im,(dx,0));actor[i]=fixed
actor,pal_actor=palette_map(actor,24)

fx=[]
for i,src in enumerate(source_cells('foresee-omen.generated.png')):
    out=Image.new('RGBA',(128,128));small=src.resize((114,128),NN)
    out.paste(small,(7,0))
    fx.append(out)
fx,pal_fx=palette_map(fx,16)
for name,cells,n in [('shio-foresee',actor,96),('foresee-omen',fx,128)]:
    im=pack(cells,n);im.save(P/f'{name}.v01.png');im.resize((im.width*4,im.height*4),NN).save(P/f'{name}.v01.4x.png');ora(f'{name}.v01.ora',im)
review=Image.new('RGBA',(552,552),'#20262c');d=ImageDraw.Draw(review);font=ImageFont.load_default()
def text(x,y,s):
    mask=Image.new('1',(540,14));ImageDraw.Draw(mask).text((0,0),s,font=font,fill=1);review.paste('#ddd8cf',(x,y),mask)
text(8,4,'SHIO FORESEE V01 / PALM EYE AND BROKEN TURN OMEN KEYS')
for cells,n,oy,prefix in [(actor,96,24,'SS'),(fx,128,256,'SM')]:
    for i,c in enumerate(cells):
        x=8+(i%4)*136;y=oy+(i//4)*(n+16)
        d.rectangle((x-1,y-1,x+n,y+n),outline='#777777');review.alpha_composite(c,(x,y));text(x,y+n+2,f'{prefix}{i+1:02d}')
review.save(P/'review.v01.png');review.resize((2208,2208),NN).save(P/'review.v01.4x.png')
meta={'action':'Shio: Foresee','version':1,'duration_ms':4200,'fps':60,'loop':False,'terminal':'omen and smooth light hidden; Shio ready; lost-turn response remains removed only as review context','scene':{'native':[384,216],'output':[1536,864],'origin':'top-left','baseline':180,'safe_bounds_inclusive':[8,8,375,207],'actor_feet':[278,180],'effect_pivot':[164,108],'facing':'left'},'atlases':{},'actor_track':[{'frame':f,'ms':ms} for f,ms in [(0,350),(1,300),(2,300),(3,350),(4,500),(5,650),(6,300),(5,150),(4,200),(3,200),(2,200),(1,200),(7,200),(0,300)]],'effect_track':[{'frame':i,'ms':ms} for i,ms in enumerate([180,220,280,400,600,350,300,170])],'effect_start_ms':900,'effect_hide_ms':3400,'cues':[{'name':'cast','ms':900},{'name':'foresee_armed','ms':1800},{'name':'lost_turn_removed','ms':2100},{'name':'effect_clear','ms':3400},{'name':'action_complete','ms':4200}],'gameplay_events':'Cues expose Foresee activation and one lost_turn_removed request. Preview never edits turn order, HP, status, inventory or balance rules.','motion':{'actor_x_keys':[[0,278],[4200,278]],'omen_anchor':[164,108],'turn_response_ms':2100,'interpolation':'smoothstep integer native pixels'},'layers':[{'name':'background and turn-order context','resolution':[384,216],'alpha':'opaque','blend':'source-over','filter':'nearest','preview_scale':4},{'name':'rear omen light','resolution':[768,432],'alpha':'continuous','blend':'source-over','filter':'linear','preview_scale':2},{'name':'actor, omen, turn tokens','resolution':[384,216],'alpha':[0,255],'blend':'source-over','filter':'nearest','preview_scale':4},{'name':'activation light','resolution':[768,432],'alpha':'continuous','blend':'screen','filter':'linear','preview_scale':2}],'status':{'reference_available':True,'specified':True,'generated_built':True,'exported':True,'technically_checked':False,'artistically_approved':False,'engine_tested':False}}
for name,cells,n,palette,prefix in [('shio-foresee',actor,96,pal_actor,'SS'),('foresee-omen',fx,128,pal_fx,'SM')]:
        meta['atlases'][name]={'file':name+'.v01.png','size':[n*4,n*2],'cell':[n,n],'columns':4,'rows':2,'gutter':0,'outer_margin':0,'safe_bounds_inclusive':[4,4,n-5,n-5],'palette':palette,'alpha':[0,255],'frames':[{'id':f'{prefix}{i+1:02d}','row':i//4+1,'column':i%4+1,'rect':[i%4*n,i//4*n,n,n],'pivot':[48,86] if n==96 else [64,64],'bounds_exclusive':im.getbbox()} for i,im in enumerate(cells)]}
for name,labels in [('shio-foresee',['guarded ready','eyes stir','hand to sternum','palm turns','all eyes align','sustained focus','controlled recoil','eyes close']),('foresee-omen',['ticks and slit','partial eye clock','lost tooth caught','full omen','tooth tears free','missing turn hold','collapsing eye','last ticks'])]:
    for frame,label in zip(meta['atlases'][name]['frames'],labels):frame['state']=label
meta['motion'].update({'light_envelope_ms':[1080,2050,2600,3400],'light_radius_native':62,'runtime_transforms':'No actor or effect translation, rotation, camera shake or scale animation. Drawn keys provide body gesture and omen shape change; smoothstep changes only the separate light opacity. Turn-order tokens switch at the activation cue.'})
(P/'timeline.v01.json').write_text(json.dumps(meta,indent=2)+'\n')
print('Built eight new actor and eight new omen drawings with layered sources.')
