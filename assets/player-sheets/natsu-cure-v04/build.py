"""Repair planted boot contact pixels; reproducible with Python 3 and Pillow."""
from pathlib import Path
import hashlib
import json
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / 'natsu-cure-v03/natsu.cure.v03.png'
EXPECTED = '969be514f6825a6e36a927843f6fc9dc93f7ee9715acc4dd871afe4b0e26ca6b'
TIMES = [400,120,240,100,140,160,160,300]
POSES = ['idle','anticipation','prayer','charge','release','follow_through','recovery','settle']
BOXES = [(34,83,47,87),(54,83,66,87)]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def split(im): return [im.crop((i%4*96,i//4*96,i%4*96+96,i//4*96+96)) for i in range(8)]
def palette(im): return set(p for p in im.getdata() if p[3])
def visible(im,scale=4):
    bg=Image.new('RGBA', im.size, '#26313a')
    return Image.alpha_composite(bg,im).convert('RGB').resize((im.width*scale,im.height*scale),Image.Resampling.NEAREST)
def gif(name,frames,times):
    path=ROOT/name
    frames[0].save(path,save_all=True,append_images=frames[1:],duration=times,loop=0,disposal=2,optimize=False)
    decoded=Image.open(path)
    assert decoded.n_frames==8
    for i,f in enumerate(frames):
        decoded.seek(i)
        assert decoded.info['duration']==times[i]
        assert decoded.convert('RGB').tobytes()==f.tobytes()
assert sha(SOURCE)==EXPECTED
source=Image.open(SOURCE).convert('RGBA'); assert source.size==(384,192)
before=split(source); out=source.copy(); allowed=Image.new('L',out.size); ad=ImageDraw.Draw(allowed)
for i in range(1,7):
    for box in BOXES:
        at=(i%4*96+box[0],i//4*96+box[1])
        out.paste(before[0].crop(box),at)
        ad.rectangle((at[0],at[1],at[0]+box[2]-box[0]-1,at[1]+box[3]-box[1]-1),fill=255)
png=ROOT/'natsu.cure.v04.png'; out.save(png)
out=Image.open(png).convert('RGBA'); after=split(out)
changes=[sum(a!=b for a,b in zip(f.getdata(),g.getdata())) for f,g in zip(before,after)]
assert changes[0]==changes[7]==0
assert all(a==b or ok for a,b,ok in zip(source.getdata(),out.getdata(),allowed.getdata()))
assert palette(source)==palette(out) and set(out.getchannel('A').getdata())=={0,255}
assert all(f.crop(box).tobytes()==after[0].crop(box).tobytes() for f in after for box in BOXES)
assert after[0].tobytes()==after[7].tobytes()
assert all(f.getbbox()==g.getbbox() for f,g in zip(before,after))
assert all(0<f.getbbox()[0] and 0<f.getbbox()[1] and f.getbbox()[2]<96 and f.getbbox()[3]<96 for f in after)
out.resize((1536,768),Image.Resampling.NEAREST).save(ROOT/'natsu.cure.v04.review-4x.png')
labels=Image.new('RGB',(1536,896),'#b9c3c7'); d=ImageDraw.Draw(labels)
comparison=[]
for i,(f,g) in enumerate(zip(before,after)):
    x,y=i%4*384,i//4*448
    d.text((x+12,y+12),f'{i}: {POSES[i]} | {TIMES[i]} ms',fill='#14252d')
    labels.paste(visible(g),(x,y+48))
    c=Image.new('RGB',(768,412),'#26313a'); c.paste(visible(f),(0,28)); c.paste(visible(g),(384,28))
    cd=ImageDraw.Draw(c); cd.text((12,8),'BEFORE v03',fill='white'); cd.text((396,8),'AFTER v04',fill='white'); comparison.append(c)
labels.save(ROOT/'natsu.cure.v04.labeled.png')
for suffix,mul in [('normal',1),('slow',2)]:
    gif('natsu.cure.v04.before-after.'+suffix+'.gif',comparison,[t*mul for t in TIMES])
    gif('natsu.cure.v04.'+suffix+'.gif',[visible(f) for f in after],[t*mul for t in TIMES])
checks=dict(source_sha256=EXPECTED,output_sha256=sha(png),changed_pixels_per_frame=changes,total_changed_pixels=sum(changes),outside_boot_boxes_identical=True,unchanged_frames=[0,7],palette_unchanged=True,opaque_palette_colors=len(palette(out)),binary_alpha=True,frame_bounds=[f.getbbox() for f in after],bounds_unchanged=True,all_boot_patches_identical=True,endpoint_identical=True,decoded_gifs_pixel_exact=True,normal_duration_ms=sum(TIMES),slow_duration_ms=2*sum(TIMES),live_playback_inspected=False,engine_tested=False,production_pass=False)
(ROOT/'validation.json').write_text(json.dumps(checks,indent=2)+'\n')
meta=dict(character='Natsu',action='Cure',version='8pose_v04',atlas=png.name,atlas_size=[384,192],frame_size=[96,96],columns=4,rows=2,frame_order=list(range(8)),durations_ms=TIMES,duration_ms=sum(TIMES),gameplay_loop=False,hold_last=True,preview_loop=True,pivot=[48,87],feet_baseline_y=86,timing_assumptions='Existing v03 study timings retained. No new timing assumption. Slow previews double holds.',import_status='Standalone eight-pose study, not a drop-in replacement for the installed 54-frame atlas or separate 4.1-second Cure choreography.',rendering='Native RGBA, binary alpha, nearest-neighbor sampling; no filtering.',source_path='../natsu-cure-v03/natsu.cure.v03.png',source_library_file_id='libfile_fde3_f-b1660d077ef48191a29a3a09dc9d0fcf_5857d73f1cec8191b4bdff001e4a3037',source_sha256=EXPECTED,output_sha256=sha(png),boot_patch_boxes_half_open=BOXES,canonical_frame=0,changed_frames=list(range(1,7)),frames=[dict(index=i,pose=POSES[i],rect=[i%4*96,i//4*96,96,96],duration_ms=TIMES[i],pivot=[48,87]) for i in range(8)],validation=checks)
(ROOT/'natsu.cure.v04.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(checks,indent=2))
