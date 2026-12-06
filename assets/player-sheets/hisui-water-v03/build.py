"""Reproduce the planted boot contour/shading repair from the pinned PR48 v02 source.

Usage: python3 build.py /path/to/hisui-water-v02
Requires Pillow and NumPy. No effect atlas or original source is modified.
"""
import hashlib
import io
import json
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent
SOURCE = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else OUT.parent/'hisui-water-v02'
SOURCE_SHA = 'a274894be866e912c1ed4d1eec736f0239cb060b6fb0ba09c823dd2914e0f4e0'
SOURCE_COMMIT = '27897dce8f0d2f389b0b07b4b8af3ac4c1b6f5d9'
BG = (58, 65, 72, 255)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def repair(image):
    result = image.copy()
    # Only the planted phase HW03..HW07; preserve entry and settling foot placement.
    patch = image.crop((96,82,192,86))  # HW02, bottom four boot rows
    for i in range(2,7):
        result.paste(patch,(i%4*96,i//4*96+82))
    return result


def png_bytes(image):
    stream = io.BytesIO()
    image.save(stream, format='PNG')
    return stream.getvalue()


def frames(image):
    return [image.crop((i % 4*96, i // 4*96, (i % 4+1)*96, (i // 4+1)*96)) for i in range(8)]


def display(image):
    bg = Image.new('RGBA', image.size, BG)
    bg.alpha_composite(image)
    return bg.convert('RGB').resize((384, 384), Image.Resampling.NEAREST)


assert digest(SOURCE/'hisui-casting.v02.png') == SOURCE_SHA, 'Unexpected source; reconcile before editing'
old = Image.open(SOURCE/'hisui-casting.v02.png').convert('RGBA')
new = repair(old)
new.save(OUT/'hisui-casting.v03.png')
new = Image.open(OUT/'hisui-casting.v03.png').convert('RGBA')  # all final previews use reopened export
new.resize((1536, 768), Image.Resampling.NEAREST).save(OUT/'hisui-casting.v03.4x.png')
meta = json.loads((SOURCE/'hisui-casting.v02.json').read_text())
meta.update(version=3, source_commit=SOURCE_COMMIT, source_sha256=SOURCE_SHA)
meta['prior_repairs'] = [meta.pop('repair')]
meta['repair'] = {'frames':['HW03','HW04','HW05','HW06','HW07'],
    'operation':'copy HW02 boot contact/shading rows y82..85, all x, at unchanged cell registration',
    'reason':'contour and highlight flicker within the held planted phase',
    'preserved':'HW01, HW02, HW08, upper body, entry/settling placement, timing and v02 fringe cleanup'}
meta['atlas']['file'] = 'hisui-casting.v03.png'
for f, im in zip(meta['atlas']['frames'], frames(new)):
    f['bounds_exclusive'] = list(im.getbbox())
(OUT/'hisui-casting.v03.json').write_text(json.dumps(meta, indent=2)+'\n')

# Reuse the editable source's three disjoint value layers and exact layer order.
with zipfile.ZipFile(SOURCE/'hisui-casting.v02.ora') as zin, zipfile.ZipFile(OUT/'hisui-casting.v03.ora','w') as zout:
    root = ET.fromstring(zin.read('stack.xml'))
    root.set('name', 'hisui-casting.v03.ora')
    layers = {x.get('src') for x in root.findall('.//layer')}
    for entry in zin.infolist():
        data = zin.read(entry.filename)
        if entry.filename in layers:
            data = png_bytes(repair(Image.open(io.BytesIO(data)).convert('RGBA')))
        elif entry.filename == 'mergedimage.png':
            data = png_bytes(new)
        elif entry.filename == 'Thumbnails/thumbnail.png':
            thumb = new.copy(); thumb.thumbnail((256,256), Image.Resampling.NEAREST)
            data = png_bytes(thumb)
        elif entry.filename == 'stack.xml':
            data = ET.tostring(root)
        zout.writestr(entry, data)

timings = [x['ms'] for x in meta['actor_track']]
order = [x['frame'] for x in meta['actor_track']]
for title, atlas in [('before', old), ('after', new)]:
    ims = [display(f) for f in frames(atlas)]
    seq = [ims[i] for i in order]
    for name, mul in [('normal',1),('slow',2)]:
        path = OUT/f'casting.{title}.{name}.gif'
        seq[0].save(path, save_all=True, append_images=seq[1:], duration=[x*mul for x in timings], loop=0, disposal=2, optimize=False)
        with Image.open(path) as gif:
            assert gif.n_frames == 9
            for i, expected in enumerate(seq):
                gif.seek(i)
                assert gif.info['duration'] == timings[i]*mul
                assert np.array_equal(np.array(gif.convert('RGB')), np.array(expected))

review = Image.new('RGB',(768,864), BG[:3])
draw = ImageDraw.Draw(review)
for i,(before,after) in enumerate(zip(frames(old),frames(new))):
    # each cell: source then corrected at exact 2x, all eight poses
    x,y = i%2*384,i//2*216
    for j,f in enumerate((before,after)):
        bg=Image.new('RGBA',(96,96),BG); bg.alpha_composite(f)
        review.paste(bg.convert('RGB').resize((192,192),Image.Resampling.NEAREST),(x+j*192,y+20))
    draw.text((x+4,y+4),f'HW{i+1:02} BEFORE',fill='white')
    draw.text((x+196,y+4),f'HW{i+1:02} AFTER',fill='white')
review.save(OUT/'frames.before-after.2x.png')

a,b=np.array(old),np.array(new)
mask=np.zeros(a.shape[:2],bool)
for i in range(2,7):
    mask[i//4*96+82:i//4*96+86,i%4*96:(i%4+1)*96]=True
assert np.array_equal(a[~mask],b[~mask])
assert set(np.unique(b[:,:,3])) == {0,255}
palette=lambda p: {tuple(c) for c in p[p[:,:,3]>0]}
assert palette(a)==palette(b) and len(palette(b))==24
assert new.size==(384,192)
for f,original in zip(frames(new), frames(old)):
    x0,y0,x1,y1=f.getbbox()
    assert x0>=8 and y0>=8 and x1<=88 and y1<=88
    assert f.getbbox()==original.getbbox() or (x0>=8 and y1==86)
with zipfile.ZipFile(OUT/'hisui-casting.v03.ora') as z:
    composed=Image.new('RGBA',new.size)
    for layer in reversed(ET.fromstring(z.read('stack.xml')).findall('.//layer')):
        composed.alpha_composite(Image.open(io.BytesIO(z.read(layer.get('src')))).convert('RGBA'))
    assert np.array_equal(np.array(composed), b)
big=np.array(Image.open(OUT/'hisui-casting.v03.4x.png'))
assert np.array_equal(big,np.repeat(np.repeat(b,4,axis=0),4,axis=1))
validation={
    'source_sha256':SOURCE_SHA,'output_sha256':digest(OUT/'hisui-casting.v03.png'),
    'changed_pixels':int(np.any(a!=b,axis=2).sum()),
    'changed_pixels_per_frame':[int(np.any(np.array(x)!=np.array(y),axis=2).sum()) for x,y in zip(frames(old),frames(new))],
    'all_other_pixels_unchanged':True,'HW01_unchanged':True,'binary_alpha':True,'palette_exact':True,'opaque_colors':24,
    'bounds_safe':True,'native_dimensions':[384,192],'cell':[96,96],'frame_count':8,
    'live_playback_inspected':False,'planted_boot_rows_exact':all(np.array_equal(np.array(f)[82:86],np.array(frames(new)[1])[82:86]) for f in frames(new)[1:7]),'ora_recomposition':True,'nearest_4x_exact':True,'decoded_gif_pixels_and_delays_exact':True,
    'duration_ms':3000,'slow_duration_ms':6000,'timing_changed':False,'engine_tested':False,'artistic_approval':False,
}
(OUT/'validation.json').write_text(json.dumps(validation,indent=2)+'\n')
print(json.dumps(validation,indent=2))

# Lower leg seam evidence, four-times nearest-neighbor, before over after.
contact = Image.new('RGB',(1344,120),(85,92,98))
draw = ImageDraw.Draw(contact)
for i in range(8):
    for j,atlas in enumerate([old,new]):
        crop=frames(atlas)[i].crop((26,78,68,88))
        bg=Image.new('RGBA',crop.size,(85,92,98,255)); bg.alpha_composite(crop)
        contact.paste(bg.convert('RGB').resize((168,40),Image.Resampling.NEAREST),(168*i,20+60*j))
        draw.text((168*i+3,60*j+3),f'HW{i+1:02} '+['before','after'][j],fill='white')
contact.save(OUT/'boots.before-after.4x.png')
