"""Re-register FM08 without resampling, repainting, or changing exposure timing.

Run from any directory: python3 assets/player-sheets/fuyori-mix-v02/correct.py
Requires Pillow and NumPy. Source v01 remains untouched.
"""
from pathlib import Path
import hashlib, io, json, zipfile
import numpy as np
from PIL import Image, ImageDraw, ImageSequence

P = Path(__file__).resolve().parent
SOURCE = P.parents[1] / 'party-fx/fuyori-mix-v01'
EXPECTED = 'a3ba223d913362a3766d6c1f03bb41bb27ae08813d91b6bc86a4dbc9450daee5'
NN = Image.Resampling.NEAREST
source_path = SOURCE / 'fuyori-mixing.v01.png'
assert hashlib.sha256(source_path.read_bytes()).hexdigest() == EXPECTED
before = Image.open(source_path).convert('RGBA')

def correct(image):
    """FM08 rows0..79 move +1px; planted rows80..95 stay byte-identical."""
    a = np.array(image.convert('RGBA'))
    original = a[96:176, 288:384].copy()
    assert not original[:, -1, 3].any(), 'translation would clip visible pixels'
    a[96:176, 288:384] = 0
    a[96:176, 289:384] = original[:, :95]
    return Image.fromarray(a)

after = correct(before)
after.save(P / 'fuyori-mixing.v02.png')
after.resize((1536, 768), NN).save(P / 'fuyori-mixing.v02.4x.png')

# Preserve the original editable tone layers; apply the same exact translation.
with zipfile.ZipFile(SOURCE / 'fuyori-mixing.v01.ora') as src:
    with zipfile.ZipFile(P / 'fuyori-mixing.v02.ora', 'w') as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename == 'mergedimage.png' or item.filename.startswith('data/') and item.filename.endswith('.png'):
                im = correct(Image.open(io.BytesIO(data)))
                buf = io.BytesIO(); im.save(buf, format='PNG'); data = buf.getvalue()
            dst.writestr(item, data)

meta = json.loads((SOURCE / 'timeline.v01.json').read_text())
meta['version'] = 2
meta['atlases']['fuyori-mixing']['file'] = 'fuyori-mixing.v02.png'
meta['atlases']['mix-vapour']['file'] = '../../party-fx/fuyori-mix-v01/mix-vapour.v01.png'
for f in meta['atlases']['fuyori-mixing']['frames']:
    x, y, w, h = f['rect']
    f['bounds_exclusive'] = after.crop((x, y, x+w, y+h)).getbbox()
meta['status'].update(technically_checked=True, artistically_approved=False, engine_tested=False)
meta['revision'] = {'source_sha256': EXPECTED, 'frame': 'FM08', 'translation': [1, 0],
                    'local_half_open_region': [0, 0, 96, 80], 'boots_unchanged_from_row': 80,
                    'timing_changed': False, 'timing_assumptions': [],
                    'note': 'Standalone actor revision; canonical v01 player still uses v01 until integration.'}
(P / 'timeline.v02.json').write_text(json.dumps(meta, indent=2)+'\n')
track = meta['actor_track']
(P / 'timing.json').write_text(json.dumps({'cell':[96,96], 'columns':4, 'rows':2,
    'order':'row-major; zero-based track indices', 'actor_track':track,
    'duration_ms':3600, 'loop':False, 'pivot':[48,86], 'timing_assumptions':[],
    'preview_loop':True, 'slow_factor':0.5, 'preview_background':'#243340'},indent=2)+'\n')

def cel(im, i):
    return im.crop((i%4*96,i//4*96,i%4*96+96,i//4*96+96))

def composite(im):
    bg = Image.new('RGBA', (96,96), '#243340'); bg.alpha_composite(im)
    return bg.convert('RGB')

for name, sheet in [('before',before),('after',after)]:
    frames = [composite(cel(sheet,e['frame'])).resize((384,384),NN) for e in track]
    for speed, multiplier in [('normal',1),('slow',2)]:
        path = P / f'mix.{name}.{speed}.gif'
        frames[0].save(path,save_all=True,append_images=frames[1:],
            duration=[e['ms']*multiplier for e in track],loop=0,optimize=False,disposal=2)
        decoded = Image.open(path)
        assert decoded.n_frames == len(track)
        for f,expected,e in zip(ImageSequence.Iterator(decoded),frames,track):
            assert np.array_equal(np.array(f.convert('RGB')),np.array(expected))
            assert f.info['duration'] == e['ms']*multiplier

# Use equal integer scale in both axes; eight cels across, before/after rows.
review = Image.new('RGB',(8*196,2*220),'#243340'); d=ImageDraw.Draw(review)
for row,sheet in enumerate([before,after]):
    for i in range(8):
        x=i*196;y=row*220+20
        review.paste(composite(cel(sheet,i)).resize((192,192),NN),(x,y))
        d.text((x+4,row*220+4),f'{"BEFORE" if row==0 else "AFTER"} FM{i+1:02d}',fill='white')
review.save(P/'frames.before-after.2x.png')

a=np.array(before);b=np.array(Image.open(P/'fuyori-mixing.v02.png').convert('RGBA'))
mask=np.any(a!=b,axis=2); allowed=np.zeros(mask.shape,bool);allowed[96:176,288:384]=True
assert not (mask & ~allowed).any()
assert np.array_equal(a[176:192,288:384],b[176:192,288:384])
assert sorted(map(tuple,a[a[:,:,3]>0])) == sorted(map(tuple,b[b[:,:,3]>0]))
assert set(np.unique(b[:,:,3])) == {0,255}
assert np.array_equal(np.array(Image.open(P/'fuyori-mixing.v02.4x.png')),np.repeat(np.repeat(b,4,axis=0),4,axis=1))
with zipfile.ZipFile(P/'fuyori-mixing.v02.ora') as z:
    merged=Image.new('RGBA',before.size)
    for j in [3,2,1]:merged.alpha_composite(Image.open(io.BytesIO(z.read(f'data/layer{j}.png'))).convert('RGBA'))
    assert np.array_equal(np.array(merged),b)
    assert np.array_equal(np.array(Image.open(io.BytesIO(z.read('mergedimage.png'))).convert('RGBA')),b)
for f in meta['atlases']['fuyori-mixing']['frames']:
    x0,y0,x1,y1=f['bounds_exclusive'];assert min(x0,y0)>=8 and max(x1,y1)<=88
result={'source_sha256':EXPECTED,'output_sha256':hashlib.sha256((P/'fuyori-mixing.v02.png').read_bytes()).hexdigest(),
 'changed_pixels':int(mask.sum()),'changed_cells':['FM08'],'other_seven_cells_exact':True,
 'boots_exact':True,'visible_rgba_pixel_multiset_preserved':True,'palette_colors':len(np.unique(b[b[:,:,3]>0,:3],axis=0)),
 'binary_alpha':True,'geometry':[384,192],'cells':[96,96],'padding_at_least_8':True,
 'ora_layers_and_merged_match':True,'nearest_4x_exact':True,
 'decoded_previews_exact':True,'preview_exposures':9,'normal_ms':3600,'slow_ms':7200,
 'live_playback_inspected':False,'artistically_approved':False,'engine_tested':False}
(P/'validation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
