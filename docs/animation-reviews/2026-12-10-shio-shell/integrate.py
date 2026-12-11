"""Install the existing reviewed Shio Shell atlas and regenerate actor evidence.

Run from any directory. Full scene exports use the canonical package scripts.
Requires Pillow and NumPy. Never changes the membrane atlas or authored timing.
"""
from pathlib import Path
import hashlib, json, shutil
import numpy as np
from PIL import Image, ImageSequence

P = Path(__file__).resolve().parent
ROOT = P.parents[2]
C = ROOT/'assets/party-fx/shio-shell-v01'
V = ROOT/'assets/player-sheets/shio-shellcast-v02'
digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(V/'shio-shellcast.v02.png') == '053293e43fea196684abb62df5c264fae6628c15dc299711c121a1f7f8eda20b'
old = Image.open(V/'source/shio-shellcast.v01.png').convert('RGBA')
new = Image.open(V/'shio-shellcast.v02.png').convert('RGBA')
delta = np.argwhere(np.any(np.array(old) != np.array(new),axis=2)).tolist()
assert delta == [[42,160],[42,257],[42,354],[136,165]]
assert digest(C/'shio-shellcast.v01.png') in [digest(V/'source/shio-shellcast.v01.png'),digest(V/'shio-shellcast.v02.png')]
for ext in ['png','ora','4x.png']:
    shutil.copyfile(V/f'shio-shellcast.v02.{ext}', C/f'shio-shellcast.v01.{ext}')
# Update only the four corresponding pixels in the existing labeled review.
review = Image.open(C/'review.v01.png').convert('RGBA')
for y,x in delta:
    i=(y//96)*4+x//96
    review.putpixel((8+(i%4)*136+x%96,24+(i//4)*112+y%96),new.getpixel((x,y)))
review.save(C/'review.v01.png')
review.resize((2208,2208),Image.Resampling.NEAREST).save(C/'review.v01.4x.png')
timeline=json.loads((C/'timeline.v01.json').read_text())
checks={}
# Reopen the installed canonical PNG, so previews cannot silently use stale art.
installed=Image.open(C/'shio-shellcast.v01.png').convert('RGBA')
for state,atlas in [('before',old),('after',installed)]:
    frames=[]
    for t in timeline['actor_track']:
        i=t['frame'];x=i%4*96;y=i//4*96
        cell=atlas.crop((x,y,x+96,y+96)).resize((384,384),Image.Resampling.NEAREST)
        f=Image.new('RGB',(384,384),(92,96,108));f.paste(cell,(0,0),cell);frames.append(f)
    for speed,mult in [('normal',1),('slow',2)]:
        output=P/f'shell.{state}.{speed}.gif'
        delays=[t['ms']*mult for t in timeline['actor_track']]
        frames[0].save(output,save_all=True,append_images=frames[1:],duration=delays,loop=0,disposal=2,optimize=False)
        im=Image.open(output)
        assert im.n_frames==12
        for i,f in enumerate(ImageSequence.Iterator(im)):
            assert f.info['duration']==delays[i]
            assert np.array_equal(np.array(f.convert('RGB')),np.array(frames[i]))
        checks[output.name]={'exposures':12,'duration_ms':sum(delays),'decoded_rgb_exact':True,'sha256':digest(output)}
checks.update({'changed_pixels':delta,'canonical_matches_reviewed_png':digest(C/'shio-shellcast.v01.png')==digest(V/'shio-shellcast.v02.png'), 'timing_changed':False,'layout_changed':False,'playback_repeat_is_review_only':True,'motion_approved':False,'engine_tested':False})
(P/'integration-validation.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
