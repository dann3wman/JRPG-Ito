"""Reconnect four broken hair contours, preserving the authored actor atlas.

Run: python3 assets/player-sheets/shio-shellcast-v02/build.py
Dependencies: Pillow, NumPy, SciPy. Source is pinned to PR64, not the default branch.
"""
from pathlib import Path
import hashlib, io, json, zipfile, xml.etree.ElementTree as ET
import numpy as np
from PIL import Image, ImageDraw, ImageSequence
from scipy.ndimage import label

P = Path(__file__).resolve().parent
NN = Image.Resampling.NEAREST
source = Image.open(P/'source/shio-shellcast.v01.png').convert('RGBA')
before = np.array(source)
after = before.copy()
# zero-based frame, local gap, adjacent existing strand-tip colour sample.
PATCHES = [(1,64,42,65,42), (2,65,42,66,42),
           (3,66,42,67,42), (5,69,40,70,40)]
changes = []
for i,x,y,sx,sy in PATCHES:
    ox,oy = i%4*96,i//4*96
    assert not before[oy+y,ox+x,3]
    after[oy+y,ox+x] = before[oy+sy,ox+sx]
    changes.append({'frame':f'SS{i+1:02}', 'local':[x,y],
                    'atlas':[ox+x,oy+y], 'rgba':after[oy+y,ox+x].tolist()})
corrected = Image.fromarray(after)
corrected.save(P/'shio-shellcast.v02.png')
corrected.resize((1536,768),NN).save(P/'shio-shellcast.v02.4x.png')
# Modify the existing editable source's ink layer; retain its layer structure.
with zipfile.ZipFile(P/'source/shio-shellcast.v01.ora') as z:
    members = {n:z.read(n) for n in z.namelist()}
root = ET.fromstring(members['stack.xml'])
ink = next(x for x in root.findall('.//layer') if x.attrib['name']=='Ink and cavities')
layer = Image.open(io.BytesIO(members[ink.attrib['src']])).convert('RGBA')
for change in changes: layer.putpixel(tuple(change['atlas']),tuple(change['rgba']))
def png(im):
    b=io.BytesIO(); im.save(b,format='PNG'); return b.getvalue()
members[ink.attrib['src']] = png(layer)
members['mergedimage.png'] = png(corrected)
root.attrib['name']='shio-shellcast.v02.ora'
members['stack.xml']=ET.tostring(root)
with zipfile.ZipFile(P/'shio-shellcast.v02.ora','w') as z:
    for name,data in members.items(): z.writestr(name,data)
merged=Image.new('RGBA',source.size)
for entry in reversed(root.findall('.//layer')):
    merged.alpha_composite(Image.open(io.BytesIO(members[entry.attrib['src']])).convert('RGBA'))
assert np.array_equal(np.array(merged),after)

timeline=json.loads((P/'source/timeline.v01.json').read_text())
atlas=timeline['atlases']['shio-shellcast'].copy()
atlas['file']='shio-shellcast.v02.png'
metadata={'character':'Shio','action':'Shell','version':2,'atlas':atlas,
          'actor_track':timeline['actor_track'],'duration_ms':4200,'loop':False,
          'terminal':'hold SS01','timing_assumptions':[], 'timing_changed':False,
          'layout_changed':False,'cues':timeline['cues'],
          'integration':'Actor-only replacement for PR64. Not installed in the 54-frame party importer.',
          'source_commit':'11ffd750e67021a75507326cd2fcb597d1855253',
          'source_sha256':hashlib.sha256((P/'source/shio-shellcast.v01.png').read_bytes()).hexdigest(),
          'changes':changes}
(P/'shio-shellcast.v02.json').write_text(json.dumps(metadata,indent=2)+'\n')
def cells(im):
    return [im.crop((i%4*96,i//4*96,i%4*96+96,i//4*96+96)) for i in range(8)]
old,new=cells(source),cells(Image.open(P/'shio-shellcast.v02.png').convert('RGBA'))
contact=Image.new('RGB',(4*384,2*416),'#646a78');d=ImageDraw.Draw(contact)
for i,im in enumerate(new):
    x,y=i%4*384,i//4*416; im=im.resize((384,384),NN); contact.paste(im,(x,y),im)
    d.text((x+10,y+388),f'SS{i+1:02}: '+atlas['frames'][i]['state'],fill='white')
contact.save(P/'shio-shellcast.review-4x.png')
detail=Image.new('RGB',(4*256,2*208),'#646a78');d=ImageDraw.Draw(detail)
for k,(i,*_) in enumerate(PATCHES):
    for row,cs in enumerate((old,new)):
        im=cs[i].crop((57,36,73,47)).resize((256,176),NN)
        detail.paste(im,(k*256,row*208),im)
        d.text((k*256+8,row*208+180),f'SS{i+1:02} '+('BEFORE' if row==0 else 'AFTER'),fill='white')
detail.save(P/'hair-breaks.before-after.png')
def render(cs,t):
    f=cs[t['frame']].resize((384,384),NN)
    im=Image.new('RGB',(384,384),(92,96,108));im.paste(f,(0,0),f)
    return im
preview_checks={}
for version,cs in [('before',old),('after',new)]:
    frames=[render(cs,t) for t in timeline['actor_track']]
    for speed,mult in [('normal',1),('slow',2)]:
        path=P/f'shell.{version}.{speed}.gif'
        delays=[t['ms']*mult for t in timeline['actor_track']]
        frames[0].save(path,save_all=True,append_images=frames[1:],duration=delays,
                       loop=0,disposal=2,optimize=False)
        decoded=Image.open(path); decoded_frames=list(ImageSequence.Iterator(decoded))
        # Reopen per-frame: iterator images share a mutable underlying image.
        decoded=Image.open(path); elapsed=0
        for i,f in enumerate(ImageSequence.Iterator(decoded)):
            assert np.array_equal(np.array(f.convert('RGB')),np.array(frames[i]))
            assert f.info['duration']==delays[i];elapsed+=f.info['duration']
        assert elapsed==4200*mult
        preview_checks[path.name]={'pixel_exact':True,'exposures':decoded.n_frames,'duration_ms':elapsed}
counts=[]
for i,im in enumerate(new):
    a=np.array(im);bounds=im.getbbox(); assert list(bounds)==atlas['frames'][i]['bounds_exclusive']
    assert bounds[0]>=8 and bounds[1]>=8 and bounds[2]<=88 and bounds[3]<=88
    counts.append(label(a[:,:,3]>0,np.ones((3,3)))[1])
assert counts==[1]*8
assert set(np.unique(after[:,:,3]))=={0,255}
assert set(map(tuple,after[after[:,:,3]>0,:3]))==set(map(tuple,before[before[:,:,3]>0,:3]))
assert np.count_nonzero(np.any(after!=before,axis=2))==4
assert np.array_equal(np.array(Image.open(P/'shio-shellcast.v02.4x.png')),after.repeat(4,0).repeat(4,1))
validation={'changed_pixels':4,'unchanged_frames':['SS01','SS05','SS07','SS08'],
 'all_other_pixels_unchanged':True,'binary_alpha':True,'palette_colours':24,
 'palette_unchanged':True,'bounds_pivots_padding_unchanged':True,
 'all_actor_cells_single_connected_component':True,'ora_recomposition_exact':True,
 'nearest_4x_exact':True,'previews':preview_checks,'timing_and_cues_unchanged':True,
 'motion_approved':False,'engine_tested':False,
 'sha256':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in P.iterdir() if f.is_file() and f.suffix in ('.png','.gif','.ora')}}
(P/'validation.json').write_text(json.dumps(validation,indent=2)+'\n')
print(json.dumps(validation,indent=2))
