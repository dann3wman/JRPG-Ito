from pathlib import Path
from PIL import Image, ImageSequence
import hashlib, io, json, subprocess, sys, zipfile
import numpy as np
P=Path(__file__).resolve().parent; F=Path(sys.argv[1]); m=json.loads((P/'timeline.v01.json').read_text()); results={}
for name in ['goku-howlcast','howl-apparition']:
 spec=m['atlases'][name]; im=Image.open(P/spec['file']).convert('RGBA'); a=np.array(im)
 assert list(im.size)==spec['size']; assert set(np.unique(a[:,:,3]))=={0,255}
 colours={'#%02X%02X%02X'%tuple(x) for x in a[a[:,:,3]>0,:3]}; assert colours<=set(spec['palette'])
 for i,f in enumerate(spec['frames']):
  x,y,w,h=f['rect']; assert (x,y)==((i%4)*w,(i//4)*h)
  c=im.crop((x,y,x+w,y+h)); box=c.getbbox(); assert list(box)==f['bounds_exclusive']; assert box[0]>=8 and box[1]>=8 and box[2]<=w-8 and box[3]<=h-8
 enlarged=Image.open(P/f'{name}.v01.4x.png'); assert np.array_equal(np.array(enlarged),np.repeat(np.repeat(a,4,0),4,1))
 with zipfile.ZipFile(P/f'{name}.v01.ora') as z:
  assert z.read('mimetype')==b'image/openraster'; composite=Image.new('RGBA',im.size)
  for j in [3,2,1]: composite.alpha_composite(Image.open(io.BytesIO(z.read(f'data/layer{j}.png'))).convert('RGBA'))
  assert np.array_equal(np.array(composite),a); assert np.array_equal(np.array(Image.open(io.BytesIO(z.read('mergedimage.png')))),a)
 if name=='goku-howlcast':
  base=a[80:86,16:80]
  for i in range(8): assert np.array_equal(a[i//4*96+80:i//4*96+86,i%4*96+16:i%4*96+80],base)
 results[name]={'dimensions':list(im.size),'frames':8,'colours':len(colours),'binary_alpha':True,'bounds_and_anchors':True,'stationary_sole_registration':name=='goku-howlcast','exact_4x':True,'ora_recomposes_exactly':True}
for a,b in [('review.v01.png','review.v01.4x.png'),('scene.pixel-native.v01.png','scene.pixel-4x.v01.png')]:
 native=np.array(Image.open(P/a)); assert np.array_equal(np.array(Image.open(P/b)),np.repeat(np.repeat(native,4,0),4,1))
apng=Image.open(P/'goku-howl.v01.apng'); total=0; render_index=0
for frame in ImageSequence.Iterator(apng):
 duration=frame.info['duration']; total+=duration; count=round(duration*60/1000); assert abs(count*1000/60-duration)<.001
 arr=np.array(frame.convert('RGBA'))
 for _ in range(count): assert np.array_equal(arr,np.array(Image.open(F/f'{render_index:04d}.png').convert('RGBA'))); render_index+=1
assert render_index==252 and abs(total-4200)<.001
assert np.array_equal(np.array(Image.open(F/'0000.png')),np.array(Image.open(F/'0251.png')))
gif=Image.open(P/'goku-howl.v01.gif'); gif_ms=sum(f.info['duration'] for f in ImageSequence.Iterator(gif)); assert gif_ms==4200
video=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(P/'goku-howl.v01.mp4')]))['streams'][0]
assert video['nb_frames']=='252' and video['r_frame_rate']=='60/1' and float(video['duration'])==4.2
subprocess.run(['ffmpeg','-v','error','-i',str(P/'goku-howl.v01.mp4'),'-f','null','-'],check=True)
browser_file=P/'browser-validation.json'
if browser_file.exists():
 browser=json.loads(browser_file.read_text())
 assert browser['normal_playback']['time']==4200 and browser['half_speed_playback']['time']==4200
 assert browser['normal_playback']['history'].count('attack_down')==1 and browser['half_speed_playback']['history'].count('attack_down')==1
 assert browser['pause_holds_time'] and browser['seek_dispatched_events']==0 and browser['replay_reset']
 live='The self-contained HTML ran to terminal state in Chromium at normal and half speed. Replay, pause, seek and both backgrounds were exercised. Sampled frames and browser captures were inspected, but artistic approval is not claimed.'
 status='built, exported and technically checked; browser playback verified; artistic review incomplete; draft'
else:
 browser={'chromium_headless':False,'reason':'The available Chromium launcher had no installed browser binary. Browser controls remain covered by deterministic runtime tests; no live-browser claim is made.'}
 live='Normal and half-speed continuous browser playback remain unverified. Sampled rendered frames and light/dark stills were inspected. Draft status required.'
 status='built, exported and technically checked; incomplete continuous review; draft'
results.update({'review_and_scene_exact_4x':True,'apng':{'decoded_frames':apng.n_frames,'expanded_render_slots':252,'duration_ms':total,'all_rgba_matches_renderer':True,'num_plays':apng.info.get('loop')},'gif':{'decoded_frames':gif.n_frames,'duration_ms':gif_ms,'role':'quantised 2x viewing derivative; not palette authority'},'mp4':{'decoded_frames':252,'fps':60,'duration_ms':4200},'terminal_matches_initial_pixels':True,'runtime':json.loads((P/'runtime-validation.json').read_text()),'browser':browser,'rendered_layers':json.loads((P/'render-validation.json').read_text()),
'visual_review':{'complete_continuous_review':browser_file.exists(),'live_playback':live,'light_dark_stills_reviewed':True,'browser_captures_reviewed':browser_file.exists(),'ora_reopened_programmatically':True,'artistically_approved':False,'engine_tested':False},
'status':status,'missing_formats':[]})
m['status']['exported']=True; m['status']['technically_checked']=True; (P/'timeline.v01.json').write_text(json.dumps(m,indent=2)+'\n')
results['sha256']={str(p.relative_to(P)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(P.rglob('*')) if p.is_file() and p.name!='validation.v01.json'}
(P/'validation.v01.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps({k:v for k,v in results.items()if k!='sha256'},indent=2))
