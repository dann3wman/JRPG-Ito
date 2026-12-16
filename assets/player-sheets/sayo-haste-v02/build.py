"""Exact, reproducible fork-prong repair. Run from any working directory."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageSequence
import hashlib, io, json, zipfile, xml.etree.ElementTree as ET
import numpy as np

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
SRC = ROOT / 'assets/party-fx/sayo-haste-v01'
EXPECTED = '184c1fec56810ab43911fa528b93ed67d1bb060b8af707b03abc2a85be37670d'
assert hashlib.sha256((SRC/'sayo-hastecast.v01.png').read_bytes()).hexdigest() == EXPECTED
before = Image.open(SRC/'sayo-hastecast.v01.png').convert('RGBA')
after = before.copy()
clear = (0,0,0,0)
# Colours sampled from the intact SH04 fork; no new palette colours.
cap = before.getpixel((288+38,45))
light = before.getpixel((288+38,47))
edits = [(6,28,40,clear),(6,27,40,cap),(6,29,40,cap),
         *[(6,27,y,light) for y in range(41,44)],
         (8,27,40,cap),*[(8,27,y,light) for y in range(41,45)],
         (9,32,45,cap),(9,33,45,clear),*[(9,32,y,light) for y in range(46,49)]]
changes=[]
for i,x,y,colour in edits:
    ax,ay=i%4*96+x,i//4*96+y
    old=before.getpixel((ax,ay))
    if old != colour:
        after.putpixel((ax,ay),colour)
        changes.append(dict(frame=f'SH{i+1:02}',local=[x,y],atlas=[ax,ay],before=old,after=colour))
after.save(OUT/'sayo-hastecast.v02.png')
# Reopen the delivered sheet for every derived asset and check.
after=Image.open(OUT/'sayo-hastecast.v02.png').convert('RGBA')
after.resize((1536,1152),Image.Resampling.NEAREST).save(OUT/'sayo-hastecast.v02.4x.png')

def png_bytes(im):
    b=io.BytesIO(); im.save(b,format='PNG'); return b.getvalue()

# Retain editable value-partition layers and untouched data outside the repair.
with zipfile.ZipFile(SRC/'sayo-hastecast.v01.ora') as z:
    stack=ET.fromstring(z.read('stack.xml'))
    layers=[(e,Image.open(io.BytesIO(z.read(e.attrib['src']))).convert('RGBA')) for e in stack.findall('.//layer')]
    for change in changes:
        xy=tuple(change['atlas']); colour=tuple(change['after'])
        for e,im in layers: im.putpixel(xy,clear)
        if colour[3]:
            reference=(288+38,45 if colour==cap else 47)
            target=next(im for e,im in layers if im.getpixel(reference)==colour)
            target.putpixel(xy,colour)
    stack.set('name','sayo-hastecast.v02.ora')
    with zipfile.ZipFile(OUT/'sayo-hastecast.v02.ora','w',zipfile.ZIP_DEFLATED) as dst:
        dst.writestr('mimetype','image/openraster',compress_type=zipfile.ZIP_STORED)
        dst.writestr('stack.xml',ET.tostring(stack))
        for e,im in layers: dst.writestr(e.attrib['src'],png_bytes(im))
        dst.writestr('mergedimage.png',png_bytes(after))
    merged=Image.new('RGBA',after.size)
    for e,im in reversed(layers): merged.alpha_composite(im)
    assert np.array_equal(np.array(merged),np.array(after))

timeline=json.loads((SRC/'timeline.v01.json').read_text())
timeline['version']=2
timeline['atlases']['sayo-hastecast']['file']='sayo-hastecast.v02.png'
timeline['atlases']['haste-pendulum']['file']='../../party-fx/sayo-haste-v01/haste-pendulum.v01.png'
timeline['status']['artistically_approved']=False
timeline['revision']={'source_sha256':EXPECTED,'changes':changes,'timing_changed':False,'geometry_changed':False,'engine_tested':False}
(OUT/'timeline.v02.json').write_text(json.dumps(timeline,indent=2)+'\n')

def cell(sheet,i): return sheet.crop((i%4*96,i//4*96,i%4*96+96,i//4*96+96))
def visible(im):
    bg=Image.new('RGBA',im.size,'#707888');bg.alpha_composite(im);return bg.convert('RGB')

review=Image.new('RGB',(4*400,3*420),'#707888');draw=ImageDraw.Draw(review)
for i in range(12):
    x=i%4*400;y=i//4*420
    draw.text((x+8,y+4),f'SH{i+1:02}: '+timeline['atlases']['sayo-hastecast']['frames'][i]['state'],fill='white')
    review.paste(visible(cell(after,i)).resize((384,384),Image.Resampling.NEAREST),(x+8,y+24))
review.save(OUT/'sayo-haste.review-4x.png')
# Side-by-side before/after GIFs share an exact palette and the authored exposures.
palette_colours=sorted(set(visible(before).getdata())|set(visible(after).getdata())|{(255,255,255)})
pal=Image.new('P',(1,1));flat=[v for c in palette_colours for v in c];pal.putpalette(flat+[0]*(768-len(flat)))
frames=[]
for exposure in timeline['actor_track']:
    i=exposure['frame'];im=Image.new('RGB',(768,410),'#707888');d=ImageDraw.Draw(im)
    d.text((8,5),f'BEFORE  SH{i+1:02}',fill='white');d.text((392,5),f'AFTER  SH{i+1:02}',fill='white')
    for j,sheet in enumerate([before,after]): im.paste(visible(cell(sheet,i)).resize((384,384),Image.Resampling.NEAREST),(j*384,26))
    frames.append(im.quantize(palette=pal,dither=Image.Dither.NONE))
durations=[x['ms'] for x in timeline['actor_track']]
for speed,mult in [('normal',1),('slow',2)]:
    path=OUT/f'haste.before-after.{speed}.gif'
    frames[0].save(path,save_all=True,append_images=frames[1:],duration=[t*mult for t in durations],loop=0,disposal=2,optimize=False)
    decoded=Image.open(path)
    assert decoded.n_frames==13
    for i,f in enumerate(ImageSequence.Iterator(decoded)):
        assert f.info['duration']==durations[i]*mult
        assert np.array_equal(np.array(f.convert('RGB')),np.array(frames[i].convert('RGB')))

a,b=np.array(before),np.array(after); diff=np.any(a!=b,axis=2)
assert int(diff.sum())==len(changes)==16
assert set(map(tuple,b[b[:,:,3]>0]))==set(map(tuple,a[a[:,:,3]>0]))
assert set(np.unique(b[:,:,3]))=={0,255}
for i in range(12):
    f=cell(after,i);bb=f.getbbox()
    assert bb[0]>=8 and bb[1]>=8 and bb[2]<=88 and bb[3]<=88
    assert list(bb)==timeline['atlases']['sayo-hastecast']['frames'][i]['bounds_exclusive']
    assert np.array_equal(np.array(f)[80:86,30:66],np.array(cell(before,i))[80:86,30:66])
    if i not in (6,8,9): assert np.array_equal(np.array(f),np.array(cell(before,i)))
validation=dict(source_sha256=EXPECTED,output_sha256=hashlib.sha256((OUT/'sayo-hastecast.v02.png').read_bytes()).hexdigest(),changed_pixels=len(changes),changed_frames=['SH07','SH09','SH10'],unchanged_frames=9,cell=[96,96],sheet=[384,288],colours=24,binary_alpha=True,padding_8px=True,bounds_unchanged=True,feet_unchanged=True,ora_recomposition_exact=True,scale_4x_nearest=True,gif_exposures_exact=13,gif_pixels_exact=True,normal_ms=4600,slow_ms=9200,timing_changed=False,engine_tested=False,artistically_approved=False)
(OUT/'validation.json').write_text(json.dumps(validation,indent=2)+'\n')
print(json.dumps(validation,indent=2))
