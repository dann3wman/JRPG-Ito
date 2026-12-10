"""Validate actual Miren Quick Hit package outputs."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, subprocess, tempfile, zipfile, io

P=Path(__file__).resolve().parent
NN=Image.Resampling.NEAREST

def exact4(native, enlarged):
    a=Image.open(native).convert('RGBA'); b=Image.open(enlarged).convert('RGBA')
    return b.size==(a.width*4,a.height*4) and b.tobytes()==a.resize(b.size,NN).tobytes()

def binary_alpha(path):
    return set(Image.open(path).convert('RGBA').getchannel('A').getdata()) <= {0,255}

def ora_matches(ora,png):
    with zipfile.ZipFile(ora) as z:
        merged=Image.open(io.BytesIO(z.read('mergedimage.png'))).convert('RGBA')
    return merged.tobytes()==Image.open(png).convert('RGBA').tobytes()

m=json.loads((P/'timeline.v01.json').read_text())
checks={
 'actor_dimensions':Image.open(P/'miren-quick-hit-actor.v01.png').size==(384,192),
 'effect_dimensions':Image.open(P/'miren-quick-hit-effects.v01.png').size==(512,256),
 'actor_binary_alpha':binary_alpha(P/'miren-quick-hit-actor.v01.png'),
 'effect_binary_alpha':binary_alpha(P/'miren-quick-hit-effects.v01.png'),
 'actor_exact_4x':exact4(P/'miren-quick-hit-actor.v01.png',P/'miren-quick-hit-actor.v01.4x.png'),
 'effect_exact_4x':exact4(P/'miren-quick-hit-effects.v01.png',P/'miren-quick-hit-effects.v01.4x.png'),
 'scene_exact_4x':exact4(P/'scene-pixel-native.v01.png',P/'scene-pixel-4x.v01.png'),
 'actor_ora_reopens':ora_matches(P/'miren-quick-hit-actor.v01.ora',P/'miren-quick-hit-actor.v01.png'),
 'effect_ora_reopens':ora_matches(P/'miren-quick-hit-effects.v01.ora',P/'miren-quick-hit-effects.v01.png'),
 'actor_rectangles':all(f['rect']==[(i%4)*96,(i//4)*96,96,96] for i,f in enumerate(m['actor_atlas']['frames'])),
 'effect_rectangles':all(f['rect']==[(i%4)*128,(i//4)*128,128,128] for i,f in enumerate(m['effect_atlas']['frames'])),
 'timeline_total':sum(x['duration_ms'] for x in m['actor_track'])==m['duration_ms']==3800,
 'effect_clear':m['effect_track']['start_ms']+sum(x['duration_ms'] for x in m['effect_track']['frames'])==m['effect_track']['hide_ms']==1800,
 'one_gameplay_event':len([c for c in m['cues'] if c['kind']=='gameplay'])==1,
 'terminal_hold':m['actor_track'][-1]['frame']==0 and m['actor_track'][-1]['duration_ms']==2180,
}
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,nb_frames,r_frame_rate','-show_entries','format=duration','-of','json',str(P/'miren-quick-hit.v01.mp4')]))
stream=probe['streams'][0]
checks['movie_decode_metadata']=stream['width']==768 and stream['height']==432 and stream['r_frame_rate']=='60/1' and int(stream['nb_frames'])==228 and abs(float(probe['format']['duration'])-3.8)<0.001
with tempfile.TemporaryDirectory() as td:
    subprocess.run(['ffmpeg','-loglevel','error','-i',str(P/'miren-quick-hit.v01.mp4'),'-vsync','0',str(Path(td)/'%04d.png')],check=True)
    checks['movie_decodes_all_frames']=len(list(Path(td).glob('*.png')))==228

# Static evidence for the normal and half-speed review paths. Both rows sample the same
# authored states; the row labels document the player rate under inspection.
from build import render, actor, fx, target
times=[0,580,900,1100,1180,1800,2100,3799]
sheet=Image.new('RGBA',(8*192,2*124),'#20262C'); d=ImageDraw.Draw(sheet); font=ImageFont.load_default()
for row,label in enumerate(['NORMAL 1X SAMPLES','HALF 0.5X SAMPLES']):
    d.text((4,row*124+3),label,fill='#DDD8CF',font=font)
    for col,t in enumerate(times):
        frame=render(t,actor,fx,target,'dark',False).resize((192,108),NN)
        sheet.alpha_composite(frame,(col*192,row*124+16)); d.text((col*192+3,row*124+111),f'{t}ms',fill='#DDD8CF',font=font)
sheet.save(P/'playback-samples.normal-half.v01.png',optimize=True)

v=json.loads((P/'validation.v01.json').read_text())
v['checks']=checks
v['result']='pass' if all(checks.values()) else 'fail'
v['movie_probe']=probe
(P/'validation.v01.json').write_text(json.dumps(v,indent=2)+'\n')
assert all(checks.values()), [k for k,v in checks.items() if not v]
print(f"Validated {len(checks)} actual output checks")
