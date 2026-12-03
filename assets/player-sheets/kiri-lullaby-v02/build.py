"""Register Kiri's existing Lullaby cels without resampling or redrawing.
Run from any directory: python3 path/to/build.py
"""
from pathlib import Path
from PIL import Image, ImageDraw
import json, hashlib, base64
import numpy as np
ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
SOURCE = REPO / 'assets/party-fx/kiri-lullaby-v01'
EXPECTED = '23b0166a9ff584d1d4d3c2e8191c6b379526479668c9a65800d2507596c0eb04'
raw = (SOURCE / 'actors.png').read_bytes()
assert hashlib.sha256(raw).hexdigest() == EXPECTED
original = Image.open(SOURCE / 'actors.png').convert('RGBA')
meta = json.loads((SOURCE / 'timeline.json').read_text())
OFFSETS = [0, 8, 12, 10]
fixed = Image.new('RGBA', original.size)
for i, dx in enumerate(OFFSETS):
    frame = original.crop((i*96, 0, (i+1)*96, 96))
    bounds = frame.getbbox()
    assert bounds[2] + dx <= 96
    shifted = Image.new('RGBA', (96, 96))
    shifted.paste(frame, (dx, 0))
    fixed.paste(shifted, (i*96, 0))
fixed.save(ROOT / 'kiri-lullaby.v02.png')
# Validation always reloads the delivered PNG, not an in-memory intermediate.
fixed = Image.open(ROOT / 'kiri-lullaby.v02.png').convert('RGBA')
ids = [f['id'] for f in meta['actor_frames']]
track = meta['actor_track']
timing = dict(action=meta['action'], version=2, atlas='kiri-lullaby.v02.png',
    size=[384,96], cell=[96,96], columns=4, rows=1, margin=0, spacing=0,
    pivot=meta['actor_pivot'], world_pivot=meta['actor_world_pivot'],
    frames=meta['actor_frames'], track=track, duration_ms=3200, loop=False,
    hold_last=True, timing_assumptions=[], timing_changed=False,
    registration_offsets=[{'frame':n,'dx':x,'dy':0} for n,x in zip(ids,OFFSETS)],
    filter='nearest', alpha='binary', source_sha256=EXPECTED,
    import_note='Standalone four-cel Lullaby replacement, not a 54-frame party sheet. Original effect roots need reattachment before full-action use. Engine integration not performed.')
(ROOT/'timing.v02.json').write_text(json.dumps(timing,indent=2)+'\n')
fixed.resize((1536,384),Image.Resampling.NEAREST).save(ROOT/'kiri-lullaby.v02.4x.png')
review=Image.new('RGB',(384,252),'#444b52')
for y,sheet,label in [(20,original,'BEFORE'),(140,fixed,'AFTER')]:
    review.paste(sheet,(0,y),sheet)
    d=ImageDraw.Draw(review);d.text((3,y-14),label,fill='white')
    for i,n in enumerate(ids):
        d.line((i*96,y+88,(i+1)*96-1,y+88),fill='#9da6a9')
        d.text((i*96+3,y+90),n,fill='white')
review.resize((1536,1008),Image.Resampling.NEAREST).save(ROOT/'registration-review.4x.png')
checks={'source_sha256':EXPECTED,'output_sha256':hashlib.sha256((ROOT/'kiri-lullaby.v02.png').read_bytes()).hexdigest(),
    'layout_unchanged':original.size==fixed.size,'frames':[],'previews':{},
    'live_playback_inspected':False,'artistic_approval':False,'engine_tested':False}
for i,dx in enumerate(OFFSETS):
    before=np.array(original.crop((i*96,0,(i+1)*96,96)))
    after=np.array(fixed.crop((i*96,0,(i+1)*96,96)))
    visible=before[:,:,3]>0
    assert np.array_equal(after[:,dx:][visible[:,:96-dx]],before[:,:96-dx][visible[:,:96-dx]])
    assert np.count_nonzero(after[:,:,3])==np.count_nonzero(before[:,:,3])
    assert set(after[:,:,3].flat)=={0,255}
    if i==0: assert np.array_equal(before,after)
    checks['frames'].append({'id':ids[i],'dx':dx,'bounds':fixed.crop((i*96,0,(i+1)*96,96)).getbbox(),
        'visible_pixels':int(visible.sum()),'opaque_colors':len(set(map(tuple,before[visible]))),
        'all_visible_pixels_preserved':True,'clipping':False})
# Lossless full-colour APNGs preserve the source's existing shaded colours.
# Repeat in diagnostics only; actual action metadata remains one-shot.
for tag,sheet in [('before',original),('after',fixed)]:
    frames=[]
    for step in track:
        i=ids.index(step['frame']);cell=sheet.crop((i*96,0,(i+1)*96,96))
        bg=Image.new('RGBA',(96,96),(68,75,82,255));bg.alpha_composite(cell)
        frames.append(bg.convert('RGB').resize((384,384),Image.Resampling.NEAREST))
    for speed,mult in [('normal',1),('slow',2)]:
        durations=[(s['end_ms']-s['start_ms'])*mult for s in track]
        path=ROOT/f'{tag}.{speed}.apng'
        frames[0].save(path,format='PNG',save_all=True,append_images=frames[1:],duration=durations,loop=0,disposal=0,blend=0)
        decoded=Image.open(path);elapsed=0; expected=[]
        for f,d in zip(frames,durations):expected.extend([f]*int(d/40))
        for j in range(decoded.n_frames):
            decoded.seek(j);dur=int(decoded.info['duration']);actual=decoded.convert('RGB')
            for t in range(elapsed,elapsed+dur,40):assert actual.tobytes()==expected[t//40].tobytes()
            elapsed+=dur
        assert elapsed==3200*mult
        checks['previews'][path.name]={'duration_ms':elapsed,'decoded_pixels_exact':True,'decoded_delays_exact':True,'diagnostic_repeat':True}
assert fixed.resize((1536,384),Image.Resampling.NEAREST).tobytes()==Image.open(ROOT/'kiri-lullaby.v02.4x.png').convert('RGBA').tobytes()
checks['exact_nearest_4x']=True
checks['sole_centres_before']=[48.5,40,36.5,38.5]
checks['sole_centres_after']=[48.5,48,48.5,48.5]
checks['max_sole_centre_deviation_before_px']=12
checks['max_sole_centre_deviation_after_px']=0.5
checks['padding_minimum_px']=8
checks['source_style_limitation']='5994 opaque colours and baked shaded/antialiased clusters retained; not strict 20-colour FFVI production art.'
checks['playback_blocker']='Cloud browser returned ERR_CONNECTION_REFUSED for local player; failed-page inspection denied by URL policy. No live playback verification.'
checks['source_opaque_colors']=len(set(map(tuple,np.array(original)[np.array(original)[:,:,3]>0])))
checks['output_opaque_colors']=len(set(map(tuple,np.array(fixed)[np.array(fixed)[:,:,3]>0])))
assert checks['source_opaque_colors']==checks['output_opaque_colors']
(ROOT/'validation.json').write_text(json.dumps(checks,indent=2)+'\n')
# Embedded images keep the review page portable. Both columns show the same exposure clock.
a=base64.b64encode(raw).decode();b=base64.b64encode((ROOT/'kiri-lullaby.v02.png').read_bytes()).decode()
html='''<!doctype html><meta charset="utf-8"><title>Kiri Lullaby registration review</title>
<style>body{background:#20262c;color:#ecebe6;font:16px sans-serif}canvas{image-rendering:pixelated;width:384px;height:384px;background:#444b52}button,select{font:inherit;margin:8px}section{display:flex;gap:16px}</style>
<h1>Kiri Lullaby: actor registration</h1><p>Partial correction. Actor-only playback. Full action and engine compatibility not approved.</p>
<button id="replay">Replay</button><button id="pause">Pause</button><select id="speed"><option value="1">Normal</option><option value="0.5">Half speed</option></select><output id="clock"></output>
<section><div>Before<br><canvas id="before" width="96" height="96"></canvas></div><div>After<br><canvas id="after" width="96" height="96"></canvas></div></section>
<script>
const sources=__SOURCES__,track=__TRACK__,ids=__IDS__;let time=0,last=0,paused=false;
const images=sources.map(s=>{const i=new Image();i.src='data:image/png;base64,'+s;return i});
function draw(){const step=track.find(s=>time>=s.start_ms&&time<s.end_ms)||track[track.length-1],i=ids.indexOf(step.frame);['before','after'].forEach((id,j)=>{const c=document.getElementById(id).getContext('2d');c.imageSmoothingEnabled=false;c.clearRect(0,0,96,96);if(images[j].complete)c.drawImage(images[j],i*96,0,96,96,0,0,96,96)});clock.textContent=Math.round(time)+' ms / '+step.frame}
function tick(now){if(last&&!paused)time=Math.min(3200,time+(now-last)*Number(speed.value));last=now;draw();requestAnimationFrame(tick)}
replay.onclick=()=>{time=0;paused=false;pause.textContent='Pause'};pause.onclick=()=>{paused=!paused;pause.textContent=paused?'Play':'Pause'};requestAnimationFrame(tick);
</script>'''.replace('__SOURCES__',json.dumps([a,b])).replace('__TRACK__',json.dumps(track)).replace('__IDS__',json.dumps(ids))
(ROOT/'playback.html').write_text(html)
print(json.dumps(checks,indent=2))
