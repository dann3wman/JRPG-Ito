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
    if file=='darkga-veil.generated.png':threshold[:,:]=180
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
for i,src in enumerate(source_cells('darkga-veil.generated.png',2)):
    out=Image.new('RGBA',(128,128));size=(96,96)
    small=src.resize(size,NN)
    out.paste(small,((128-size[0])//2,(128-size[1])//2))
    fx.append(out)
fx,pal_fx=palette_map(fx,16)
for name,cells,n in [('kuro-cast',actor,96),('darkga-veil',fx,128)]:
    im=pack(cells,n);im.save(P/f'{name}.v01.png');im.resize((im.width*4,im.height*4),NN).save(P/f'{name}.v01.4x.png');ora(f'{name}.v01.ora',im)
review=Image.new('RGBA',(552,664),'#20262c');d=ImageDraw.Draw(review);font=ImageFont.load_default()
def text(x,y,s):
    mask=Image.new('1',(540,14));ImageDraw.Draw(mask).text((0,0),s,font=font,fill=1);review.paste('#ddd8cf',(x,y),mask)
text(8,4,'KURO DARKGA V01 / HOLLOW VEIL / THREE TARGET PILLARS')
for cells,n,oy,prefix in [(actor,96,24,'KR'),(fx,128,368,'DF')]:
    for i,c in enumerate(cells):
        x=8+(i%4)*136;y=oy+(i//4)*(n+16)
        d.rectangle((x-1,y-1,x+n,y+n),outline='#777777');review.alpha_composite(c,(x,y));text(x,y+n+2,f'{prefix}{i+1:02d}')
review.save(P/'review.v01.png');review.resize((2208,2656),NN).save(P/'review.v01.4x.png')
meta={'action':'Kuro: Darkga','version':1,'duration_ms':4600,'fps':60,'loop':False,
 'terminal':'All effects and light hidden; actors return to ready. No gameplay mutation.',
 'scene':{'native':[384,216],'output':[1536,864],'origin':'top-left','baseline':180,'safe_bounds_inclusive':[8,8,375,207],'actor_feet':[302,180],'target_feet':[60,180],'facing':'left'},
 'atlases':{},
 'actor_track':[{'frame':f,'ms':ms} for f,ms in [(0,300),(1,200),(2,200),(3,250),(4,150),(5,200),(6,200),(7,800),(8,300),(9,250),(10,250),(11,300),(0,1200)]],
 'effect_track':[{'frame':i,'ms':d} for i,d in enumerate([200,300,400,400,200,200,350,450])],
 'effect_start_ms':900,'effect_hide_ms':3400,
 'cues':[{'name':n,'ms':t} for n,t in [('cast',900),('darkga_contact',2550),('effect_clear',3400),('action_complete',4600)]],
 'gameplay_events':'Visual cues only. Darkga is canon heavy magic damage to one enemy. No damage calculation, HP or status dispatch.',
 'motion':{'target_x_keys':[[0,104],[2400,104],[2500,98],[2900,104],[4600,104]],'target_y_keys':[[0,180],[2400,180],[2500,182],[2900,180],[4600,180]],'effect_center':[104,140],
 'effect_transforms':[{'start_ms':a,'end_ms':b,'scale':[c,d],'rotation_deg':[e,f]} for a,b,c,d,e,f in [(900,1100,.8,1,0,0),(1100,1400,.75,1,-8,0),(1400,1800,.9,1,0,20),(1800,2200,1,.65,20,50),(2200,2400,.9,.7,0,0),(2400,2600,.65,1,0,0),(2600,2950,1,1.08,0,8),(2950,3400,1,1,0,0)]],
 'runtime_transforms':'Eight new drawn shapes with smoothstep scale/rotation inverse-sampled on native pixel grid. Final ash falls 4 native pixels and dissolves with a fixed 4x4 Bayer mask. Target has one eased recoil. Twelve unchanged actor drawings; fixed feet. No camera shake.',
 'light_envelope_ms':[1000,1600,2400,3100]},
 'layers':[{'name':'background','resolution':[384,216],'alpha':'opaque','blend':'source-over','filter':'nearest','preview_scale':4},
 {'name':'rear violet light','resolution':[768,432],'alpha':'continuous','blend':'source-over','filter':'linear','preview_scale':2},
 {'name':'native shadow, flower, target, actor; closing cage and fragments above target','resolution':[384,216],'alpha':[0,255],'blend':'source-over','filter':'nearest','preview_scale':4},
 {'name':'violet activation light','resolution':[768,432],'alpha':'continuous','blend':'screen','filter':'linear','preview_scale':2}],
 'status':{'reference_available':True,'specified':True,'generated_built':True,'exported':False,'technically_checked':False,'artistically_approved':False,'engine_tested':False}}
for name,cells,n,palette,prefix,labels in [('kuro-cast',actor,96,pal_actor,'KR',['ready','inhale','raise elbow','open palm','extend halfway','extend full','draw inward','cast hold','release','close palm','lower hand','settle']),('darkga-veil',fx,128,pal_fx,'DF',['wisp','ribs','forming veil','open veil','pillar','pillar impact','peeling ribbons','scraps'])]:
 meta['atlases'][name]={'file':name+'.v01.png','size':[n*4,n*((len(cells)+3)//4)],'cell':[n,n],'columns':4,'rows':(len(cells)+3)//4,'gutter':0,'outer_margin':0,'safe_bounds_inclusive':[8,8,n-9,n-9],'palette':palette,'alpha':[0,255],'frames':[{'id':f'{prefix}{i+1:02d}','state':labels[i],'row':i//4+1,'column':i%4+1,'rect':[i%4*n,i//4*n,n,n],'pivot':[48,86] if n==96 else [64,64],'bounds_exclusive':im.getbbox()} for i,im in enumerate(cells)]}
meta['effect_track']=[{'frame':i,'ms':d} for i,d in enumerate([200,300,500,500,150,250,400,700])]
meta['effect_hide_ms']=3900
meta['cues']=[{'name':n,'ms':t} for n,t in [('cast',900),('darkga_contact',2550),('effect_clear',3900),('action_complete',4600)]]
meta['gameplay_events']='One visual all-enemy contact cue at2550ms, three target reactions. No HP/status dispatch or balance changes.'
meta['scene']['targets']=[[60,180],[135,180],[210,180]]
meta['motion']={'targets':[[60,180],[135,180],[210,180]],'canopy_center':[135,72],'target_x_keys':[[0,0],[2550,0],[2660,-4],[3000,0],[4600,0]],'target_y_keys':[[0,0],[2550,0],[2660,2],[3000,0],[4600,0]],'canopy_track':[{'frame':i,'ms':v} for i,v in enumerate([200,300,500,1100])],'canopy_start_ms':900,'canopy_hide_ms':3000,'pillar_track':[{'frame':i+4,'ms':v} for i,v in enumerate([150,250,400,700])],'pillar_start_ms':2400,'pillar_pivot':[64,104],'canopy_pivot':[64,64],'runtime_transforms':'Veil rises from y90 to72 during900-1400. Three pillars reveal top-to-bottom together over150ms; impact expands then peeling ribbons rise4px; fixed Bayer dissolution removes canopy2600-3000 and scraps3200-3900. All native pixel transforms use nearest sampling. Targets recoil together once; actor feet fixed.'}
meta['layers'][1]['name']='rear cold light at three targets'
meta['layers'][2]['name']='canopy behind targets, actor, pillars above targets'
meta['layers'][3]['name']='cold contact accent'
(P/'timeline.v01.json').write_text(json.dumps(meta,indent=2)+'\n')
print('Built eight new Darkga drawings and reused twelve corrected actor drawings.')
