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
    a[:,:,3]=np.where((a[:,:,3]>=200),255,0)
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

actor=[]
for src in source_cells('sayo-hastecast.generated.png',3):
    out=Image.new('RGBA',(96,96));small=src.resize((60,80),NN); box=small.getbbox(); out.paste(small,(18,86-box[3]));actor.append(out)
# Align measured boot pair, not the shifting hair/hand silhouette.
anchor=actor[0].crop((20,80,76,86)).getbbox()
for i,im in enumerate(actor):
    box=im.crop((20,80,76,86)).getbbox();dx=round((anchor[0]+anchor[2]-box[0]-box[2])/2)
    fixed=Image.new('RGBA',(96,96));fixed.paste(im,(dx,0));actor[i]=fixed
# Only a central boot mask. Never copy the whole row, which copied a cape in PR60.
sole=actor[0].crop((30,80,66,86))
for im in actor: im.paste(sole,(30,80))
actor,pal_actor=palette_map(actor,24)

fx=[]
for i,src in enumerate(source_cells('haste-pendulum.generated.png',2)):
    out=Image.new('RGBA',(128,128));small=src.resize((96,112),NN)
    out.paste(small,(16,8))
    fx.append(out)
fx,pal_fx=palette_map(fx,16)
for name,cells,n in [('sayo-hastecast',actor,96),('haste-pendulum',fx,128)]:
    im=pack(cells,n);im.save(P/f'{name}.v01.png');im.resize((im.width*4,im.height*4),NN).save(P/f'{name}.v01.4x.png');ora(f'{name}.v01.ora',im)
review=Image.new('RGBA',(552,664),'#20262c');d=ImageDraw.Draw(review);font=ImageFont.load_default()
def text(x,y,s):
    mask=Image.new('1',(540,14));ImageDraw.Draw(mask).text((0,0),s,font=font,fill=1);review.paste('#ddd8cf',(x,y),mask)
text(8,4,'SAYO HASTE V01 / SUNG GESTURE AND SPECTRAL PENDULUM PARTS')
for cells,n,oy,prefix in [(actor,96,24,'SH'),(fx,128,368,'HP')]:
    for i,c in enumerate(cells):
        x=8+(i%4)*136;y=oy+(i//4)*(n+16)
        d.rectangle((x-1,y-1,x+n,y+n),outline='#777777');review.alpha_composite(c,(x,y));text(x,y+n+2,f'{prefix}{i+1:02d}')
review.save(P/'review.v01.png');review.resize((2208,2656),NN).save(P/'review.v01.4x.png')
meta={'action':'Sayo: Haste','version':1,'duration_ms':4600,'fps':60,'loop':False,'terminal':'effects hidden; Sayo ready; pendulums hidden; status duration belongs to game','scene':{'native':[384,216],'output':[1536,864],'origin':'top-left','baseline':180,'safe_bounds_inclusive':[8,8,375,207],'actor_feet':[224,180],'effect_pivot':[224,132],'target_feet':[224,180],'facing':'left'},'atlases':{},'actor_track':[{'frame':f,'ms':ms} for f,ms in [(0,300),(1,200),(2,200),(3,250),(4,150),(5,200),(6,200),(7,800),(8,300),(9,250),(10,250),(11,300),(0,1200)]],'effect_track':[{'frame':i,'ms':ms} for i,ms in enumerate([200,250,350,300,700,300,250,150])],'effect_start_ms':900,'effect_hide_ms':3400,'cues':[{'name':'cast','ms':900},{'name':'haste_activate','ms':2000},{'name':'effect_clear','ms':3400},{'name':'action_complete','ms':4600}],'gameplay_events':'Visual cast and Haste activation cues only; no HP, status or combat rule mutation.','motion':{'actor_x_keys':[[0,224],[4600,224]],'target_x_keys':[[0,224],[4600,224]],'target_y_keys':[[0,0],[4600,0]],'pendulums':'Two articulated generated parts. Roots split from224,82 to180,82 and268,82 over1350..1600ms. Increasing angular frequency, amplitude20degrees, settle then hide at2700ms; recipient is caster.', 'interpolation':'smoothstep integer native pixels'},'layers':[{'name':'background','resolution':[384,216],'alpha':'opaque','blend':'source-over','filter':'nearest','preview_scale':4},{'name':'rear pendulum trails and light','resolution':[768,432],'alpha':'continuous','blend':'source-over','filter':'linear','preview_scale':2},{'name':'rear crisp pendulums, actor, front crest','resolution':[384,216],'alpha':[0,255],'blend':'source-over','filter':'nearest','preview_scale':4},{'name':'activation light','resolution':[768,432],'alpha':'continuous','blend':'screen','filter':'linear','preview_scale':2}],'status':{'reference_available':True,'specified':True,'generated_built':True,'exported':True,'technically_checked':False,'artistically_approved':False,'engine_tested':False}}
for name,cells,n,palette,prefix in [('sayo-hastecast',actor,96,pal_actor,'SH'),('haste-pendulum',fx,128,pal_fx,'SM')]:
    meta['atlases'][name]={'file':name+'.v01.png','size':[n*4,n*((len(cells)+3)//4)],'cell':[n,n],'columns':4,'rows':(len(cells)+3)//4,'gutter':0,'outer_margin':0,'safe_bounds_inclusive':[8,8,n-9,n-9],'palette':palette,'alpha':[0,255],'frames':[{'id':f'{prefix}{i+1:02d}','row':i//4+1,'column':i%4+1,'rect':[i%4*n,i//4*n,n,n],'pivot':[48,86] if n==96 else [64,64],'bounds_exclusive':im.getbbox()} for i,im in enumerate(cells)]}
for name,labels in [('sayo-hastecast',['ready','inhale','hand to chest','sing','extend elbow','extend fork','raise wrist','resonant apex','soften song','return fork','lower hand','settle']),('haste-pendulum',['seed','awakening','pendulum','pendulum tension','resonant crest','release ribbons','falling fragments','last residue'])]:
    for frame,label in zip(meta['atlases'][name]['frames'],labels):frame['state']=label
meta['motion'].update({'light_envelope_ms':[1100,2000,2500,3400],'light_radius_native':55,'pendulum_pivot':[64,14], 'pendulum_active_ms':[1350,2700], 'pendulum_root_x':[180,268], 'pendulum_root_y':82, 'rotation_degrees':{'amplitude':20,'phase_radians':'2*pi*(0.9*u+0.85*u*u)+side*pi/2; u=clamp((t-1350)/1000,0,1.35)','spread_ms':[1350,1600],'settle_ms':[2350,2700],'quantization':'integer angle and position, inverse nearest sample'}, 'trail_delays_ms':[45,90,135], 'runtime_transforms':'No actor translation or scale. Twelve drawn gestures. Pendulum part rotation and root translation follow analytic deterministic curves; generated crest changes drawn keys. Separate light opacity and aftertrails use continuous alpha.'})
(P/'timeline.v01.json').write_text(json.dumps(meta,indent=2)+'\n')
print('Built twelve new actor drawings and eight new effect parts with layered sources.')
