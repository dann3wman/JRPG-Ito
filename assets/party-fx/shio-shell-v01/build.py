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
    a[:,:,3]=np.where((a[:,:,3]>=200),255,0)
    a[a[:,:,3]==0]=0
    # Remove low-alpha generated haze, preserving all opaque colour clusters.
    return [Image.fromarray(a[(i//4)*512:(i//4+1)*512,(i%4)*384:(i%4+1)*384]) for i in range(8)]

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
for src in source_cells('shio-shellcast.generated.png'):
    out=Image.new('RGBA',(96,96));small=src.transpose(Image.Transpose.FLIP_LEFT_RIGHT).resize((72,76),NN); box=small.getbbox(); out.paste(small,(12,86-box[3]));actor.append(out)
# Align measured boot pair, not the shifting hair/hand silhouette.
anchor=actor[0].crop((20,80,76,86)).getbbox()
for i,im in enumerate(actor):
    box=im.crop((20,80,76,86)).getbbox();dx=round((anchor[0]+anchor[2]-box[0]-box[2])/2)
    fixed=Image.new('RGBA',(96,96));fixed.paste(im,(dx,0));actor[i]=fixed
# Only a central boot mask. Never copy the whole row, which copied a cape in PR60.
sole=actor[0].crop((30,80,66,86))
for im in actor: im.paste(sole,(30,80))
actor,pal_actor=palette_map(actor,24)
# Retain the reviewed SS02/03/04/06 hair-tip connections on every rebuild.
# Coordinates are native cell pixels; reuse each adjacent strand's own colour.
for i,x,y,sx,sy in [(1,64,42,65,42),(2,65,42,66,42),
                   (3,66,42,67,42),(5,69,40,70,40)]:
    actor[i].putpixel((x,y),actor[i].getpixel((sx,sy)))

fx=[]
for i,src in enumerate(source_cells('shell-membrane.generated.png')):
    out=Image.new('RGBA',(128,128));small=src.resize((84,112),NN)
    out.paste(small,(22,8))
    fx.append(out)
fx,pal_fx=palette_map(fx,16)
for name,cells,n in [('shio-shellcast',actor,96),('shell-membrane',fx,128)]:
    im=pack(cells,n);im.save(P/f'{name}.v01.png');im.resize((im.width*4,im.height*4),NN).save(P/f'{name}.v01.4x.png');ora(f'{name}.v01.ora',im)
review=Image.new('RGBA',(552,552),'#20262c');d=ImageDraw.Draw(review);font=ImageFont.load_default()
def text(x,y,s):
    mask=Image.new('1',(540,14));ImageDraw.Draw(mask).text((0,0),s,font=font,fill=1);review.paste('#ddd8cf',(x,y),mask)
text(8,4,'SHIO SHELL V01 / PALM GESTURE AND HOLLOW EYE MEMBRANE KEYS')
for cells,n,oy,prefix in [(actor,96,24,'SS'),(fx,128,256,'SM')]:
    for i,c in enumerate(cells):
        x=8+(i%4)*136;y=oy+(i//4)*(n+16)
        d.rectangle((x-1,y-1,x+n,y+n),outline='#777777');review.alpha_composite(c,(x,y));text(x,y+n+2,f'{prefix}{i+1:02d}')
review.save(P/'review.v01.png');review.resize((2208,2208),NN).save(P/'review.v01.4x.png')
meta={'action':'Shio: Shell','version':1,'duration_ms':4200,'fps':60,'loop':False,'terminal':'effects hidden; Shio ready; membrane hidden; status duration belongs to game','scene':{'native':[384,216],'output':[1536,864],'origin':'top-left','baseline':180,'safe_bounds_inclusive':[8,8,375,207],'actor_feet':[224,180],'effect_pivot':[224,132],'target_feet':[224,180],'facing':'left'},'atlases':{},'actor_track':[{'frame':f,'ms':ms} for f,ms in [(0,350),(1,250),(2,250),(3,300),(4,350),(5,700),(6,300),(3,200),(2,200),(1,150),(7,250),(0,900)]],'effect_track':[{'frame':i,'ms':ms} for i,ms in enumerate([180,220,250,350,600,300,250,250])],'effect_start_ms':800,'effect_hide_ms':3200,'cues':[{'name':'cast','ms':800},{'name':'shell_activate','ms':1800},{'name':'effect_clear','ms':3200},{'name':'action_complete','ms':4200}],'gameplay_events':'Visual cast and Shell activation cues only; no HP, status or combat rule mutation.','motion':{'actor_x_keys':[[0,224],[4200,224]],'target_x_keys':[[0,224],[4200,224]],'target_y_keys':[[0,0],[4200,0]],'ward':'fixed body anchor224,132; recipient is caster; no recoil', 'interpolation':'smoothstep integer native pixels'},'layers':[{'name':'background','resolution':[384,216],'alpha':'opaque','blend':'source-over','filter':'nearest','preview_scale':4},{'name':'rear ward light','resolution':[768,432],'alpha':'continuous','blend':'source-over','filter':'linear','preview_scale':2},{'name':'actor, front ward','resolution':[384,216],'alpha':[0,255],'blend':'source-over','filter':'nearest','preview_scale':4},{'name':'activation light','resolution':[768,432],'alpha':'continuous','blend':'screen','filter':'linear','preview_scale':2}],'status':{'reference_available':True,'specified':True,'generated_built':True,'exported':True,'technically_checked':False,'artistically_approved':False,'engine_tested':False}}
for name,cells,n,palette,prefix in [('shio-shellcast',actor,96,pal_actor,'SS'),('shell-membrane',fx,128,pal_fx,'SM')]:
    meta['atlases'][name]={'file':name+'.v01.png','size':[n*4,n*2],'cell':[n,n],'columns':4,'rows':2,'gutter':0,'outer_margin':0,'safe_bounds_inclusive':[8,8,n-9,n-9],'palette':palette,'alpha':[0,255],'frames':[{'id':f'{prefix}{i+1:02d}','row':i//4+1,'column':i%4+1,'rect':[i%4*n,i//4*n,n,n],'pivot':[48,86] if n==96 else [64,64],'bounds_exclusive':im.getbbox()} for i,im in enumerate(cells)]}
for name,labels in [('shio-shellcast',['ready','gather breath','open palm','cradle','unfold wrists','receive Shell','fold elbows','settle']),('shell-membrane',['seed','lower lobes','rising lobes','closed membrane','watching rim','peeling seams','loose ribbons','last fragments'])]:
    for frame,label in zip(meta['atlases'][name]['frames'],labels):frame['state']=label
meta['motion'].update({'light_envelope_ms':[980,1800,2400,3200],'light_radius_native':55,'runtime_transforms':'No actor or effect translation, rotation or scale animation. Drawn keys provide gestures and membrane shape change; smoothstep changes light opacity only.'})
(P/'timeline.v01.json').write_text(json.dumps(meta,indent=2)+'\n')
print('Built eight new actor and eight new ward drawings with layered sources.')
