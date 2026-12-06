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
    if file=='doom-hourglass.generated.png':threshold[:,:]=180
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

im=Image.open(P/'source/kuro-cast.review72.png').convert('RGBA')
actor=[im.crop((i%4*96,i//4*96,i%4*96+96,i//4*96+96)) for i in range(12)]
pal_actor=sorted({'#%02X%02X%02X'%tuple(x[:3]) for x in np.array(im).reshape(-1,4) if x[3]})

fx=[]
for i,src in enumerate(source_cells('doom-hourglass.generated.png',2)):
    out=Image.new('RGBA',(128,128));size=(96,112)
    small=src.resize(size,NN)
    out.paste(small,((128-size[0])//2,(128-size[1])//2))
    fx.append(out)
fx,pal_fx=palette_map(fx,16)
for name,cells,n in [('kuro-cast',actor,96),('doom-hourglass',fx,128)]:
    im=pack(cells,n);im.save(P/f'{name}.v01.png');im.resize((im.width*4,im.height*4),NN).save(P/f'{name}.v01.4x.png');ora(f'{name}.v01.ora',im)
review=Image.new('RGBA',(552,664),'#20262c');d=ImageDraw.Draw(review);font=ImageFont.load_default()
def text(x,y,s):
    mask=Image.new('1',(540,14));ImageDraw.Draw(mask).text((0,0),s,font=font,fill=1);review.paste('#ddd8cf',(x,y),mask)
text(8,4,'KURO DOOM V01 / HOURGLASS ACTIVATION AND COUNTDOWN SEAL')
for cells,n,oy,prefix in [(actor,96,24,'KR'),(fx,128,368,'DF')]:
    for i,c in enumerate(cells):
        x=8+(i%4)*136;y=oy+(i//4)*(n+16)
        d.rectangle((x-1,y-1,x+n,y+n),outline='#777777');review.alpha_composite(c,(x,y));text(x,y+n+2,f'{prefix}{i+1:02d}')
review.save(P/'review.v01.png');review.resize((2208,2656),NN).save(P/'review.v01.4x.png')
meta={'action':'Kuro: Doom','version':1,'duration_ms':4600,'fps':60,'loop':False,'terminal':'effects hidden; actors ready; no persistent HP or status mutation','scene':{'native':[384,216],'output':[1536,864],'origin':'top-left','baseline':180,'safe_bounds_inclusive':[8,8,375,207],'actor_feet':[302,180],'target_feet':[104,180],'facing':'left'},'atlases':{},'actor_track':[{'frame':f,'ms':ms} for f,ms in [(0,300),(1,200),(2,200),(3,250),(4,150),(5,200),(6,200),(7,800),(8,300),(9,250),(10,250),(11,300),(0,1200)]],'effect_track':[{'frame':i,'ms':ms} for i,ms in enumerate([200,250,250,200,900,250,250,200])],'effect_start_ms':900,'effect_hide_ms':3400,'cues':[{'name':'cast','ms':900},{'name':'drain_contact','ms':1600},{'name':'drain_heal','ms':2700},{'name':'effect_clear','ms':3400},{'name':'action_complete','ms':4600}],'gameplay_events':'Visual cues only. No HP, status or balance rules changed. Contact and return cues illustrate Doom damage and half-damage healing; no numeric values simulated.','motion':{'actor_x_keys':[[0,302],[4600,302]],'target_x_keys':[[0,104],[1600,104],[1700,98],[1950,104],[4600,104]],'target_y_keys':[[0,180],[1600,180],[1700,178],[1950,180],[4600,180]],'return_path':{'start_ms':1800,'end_ms':2700,'from':[104,140],'to':[300,138],'arc_height':32,'ease':'smoothstep','position':'rounded integer native pixels','effect_frame':4,'pearl_pivot':[96,64]},'light_envelope_ms':[1100,1500,1800,2050],'runtime_transforms':'Twelve unique actor drawings with fixed feet, no runtime actor transform. Target has one eased recoil. Return pearl translates on one deterministic arc, three separate smooth echoes follow by45/90/135ms. No camera shake. Aperture draws at target-relative anchor and clears before flight.'},'layers':[{'name':'background','resolution':[384,216],'alpha':'opaque','blend':'source-over','filter':'nearest','preview_scale':4},{'name':'rear light and return echoes','resolution':[768,432],'alpha':'continuous','blend':'source-over','filter':'linear','preview_scale':2},{'name':'target, aperture, actor, return pearl and palm bloom','resolution':[384,216],'alpha':[0,255],'blend':'source-over','filter':'nearest','preview_scale':4},{'name':'contact and receipt light','resolution':[768,432],'alpha':'continuous','blend':'screen','filter':'linear','preview_scale':2}],'status':{'reference_available':True,'specified':True,'generated_built':True,'exported':False,'technically_checked':False,'artistically_approved':False,'engine_tested':False}}
for name,cells,n,palette,prefix in [('kuro-cast',actor,96,pal_actor,'KR'),('doom-hourglass',fx,128,pal_fx,'DF')]:
    meta['atlases'][name]={'file':name+'.v01.png','size':[n*4,n*((len(cells)+3)//4)],'cell':[n,n],'columns':4,'rows':(len(cells)+3)//4,'gutter':0,'outer_margin':0,'safe_bounds_inclusive':[8,8,n-9,n-9],'palette':palette,'alpha':[0,255],'frames':[{'id':f'{prefix}{i+1:02d}','row':i//4+1,'column':i%4+1,'rect':[i%4*n,i//4*n,n,n],'pivot':[48,86] if n==96 else [64,64],'bounds_exclusive':im.getbbox()} for i,im in enumerate(cells)]}
for name,labels in [('kuro-cast',['ready','inhale','raise elbow','open palm','extend halfway','extend full','draw inward','pull','receive','close palm','lower hand','settle']),('doom-hourglass',['seed','slit','aperture','collapse','return pearl','receiving loops','unravel','residue'])]:
    for frame,label in zip(meta['atlases'][name]['frames'],labels):frame['state']=label
# Measured after cleanup in the native actor cells. Used for local attachment only.
palms=[[36,56],[37,58],[37,48],[32,42],[28,43],[24,42],[30,42],[32,44],[46,44],[46,44],[37,57],[36,56]]
for f,point in zip(meta['atlases']['kuro-cast']['frames'],palms):f['palm']=point

meta['effect_track']=[{'frame':i,'ms':d} for i,d in enumerate([200,300,500,300,400,300,400,1300])]
meta['effect_hide_ms']=None
meta['terminal']='Transient hourglass and light hidden; small countdown seal held. Preview does not advance turns or KO target.'
meta['cues']=[{'name':n,'ms':t} for n,t in [('cast',900),('doom_applied',2600),('seal_settled',3300),('action_complete',4600)]]
meta['gameplay_events']='Visual activation cues only. No turn countdown, HP or KO dispatch.'
meta['motion']={'target_x_keys':[[0,104],[2600,104],[2700,101],[3000,104],[4600,104]],'target_y_keys':[[0,180],[4600,180]],'hourglass_center':[104,112],'seal_center':[104,88],'rotation_degrees':[[1400,0],[1900,45],[2200,180]],'rotation_filter':'inverse nearest on native pixel grid','runtime_transforms':'Hourglass turns clockwise using drawn tilt plus native nearest rotation; seal stays on target. No actor translation. One eased target recoil.'}
meta['layers'][1]['name']='rear hourglass glow';meta['layers'][2]['name']='target, actor, hourglass or persistent seal';meta['layers'][3]['name']='activation light'
labels=['grains','forming cage','upright','tilting','inverted sand','fracture','smoke ring','countdown seal']
for f,label in zip(meta['atlases']['doom-hourglass']['frames'],labels):f['state']=label
(P/'timeline.v01.json').write_text(json.dumps(meta,indent=2)+'\n')
print('Built eight new effect drawings; twelve corrected casting poses reused.')
