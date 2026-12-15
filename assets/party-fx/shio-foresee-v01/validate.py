from pathlib import Path
from PIL import Image, ImageSequence
import numpy as np,json,zipfile,io,hashlib,subprocess,sys
P=Path(__file__).resolve().parent;F=Path(sys.argv[1]);m=json.loads((P/'timeline.v01.json').read_text());results={}
for name in ['shio-foresee','foresee-omen']:
 spec=m['atlases'][name];im=Image.open(P/spec['file']).convert('RGBA');a=np.array(im)
 assert list(im.size)==spec['size'];assert set(np.unique(a[:,:,3]))=={0,255}
 colours={'#%02X%02X%02X'%tuple(x) for x in a[a[:,:,3]>0,:3]};assert colours<=set(spec['palette'])
 for i,f in enumerate(spec['frames']):
  x,y,w,h=f['rect'];assert (x,y)==((i%4)*w,(i//4)*h)
  c=im.crop((x,y,x+w,y+h));box=c.getbbox();assert list(box)==f['bounds_exclusive'];safe=spec['safe_bounds_inclusive'];assert box[0]>=safe[0] and box[1]>=safe[1] and box[2]-1<=safe[2] and box[3]-1<=safe[3]
  assert f['pivot']==([48,86] if w==96 else [64,64])
 enlarged=Image.open(P/f'{name}.v01.4x.png');assert np.array_equal(np.array(enlarged),np.repeat(np.repeat(a,4,0),4,1))
 with zipfile.ZipFile(P/f'{name}.v01.ora') as z:
  assert z.read('mimetype')==b'image/openraster';composite=Image.new('RGBA',im.size)
  for j in [3,2,1]:composite.alpha_composite(Image.open(io.BytesIO(z.read(f'data/layer{j}.png'))).convert('RGBA'))
  assert np.array_equal(np.array(composite),a);assert np.array_equal(np.array(Image.open(io.BytesIO(z.read('mergedimage.png')))),a)
 if name=='shio-foresee':
  centres=[]
  for i in range(8):
   c=a[i//4*96:(i//4+1)*96,i%4*96:(i%4+1)*96,3];y,x=np.where(c>0);centres.append(float(x[y>=74].mean()))
  assert max(centres)-min(centres)<2
 results[name]={'dimensions':list(im.size),'frames':8,'colours':len(colours),'binary_alpha':True,'bounds_and_anchors':True,'stationary_boot_registration':name=='shio-foresee','exact_4x':True,'ora_recomposes_exactly':True}
for a,b in [('review.v01.png','review.v01.4x.png'),('scene.pixel-native.v01.png','scene.pixel-4x.v01.png')]:
 native=np.array(Image.open(P/a));assert np.array_equal(np.array(Image.open(P/b)),np.repeat(np.repeat(native,4,0),4,1))
# APNG may merge identical holds. Expand the rational durations back to render slots.
im=Image.open(P/'shio-foresee.v01.apng');total=0;render_index=0
for frame in ImageSequence.Iterator(im):
 duration=frame.info['duration'];total+=duration;count=round(duration*60/1000);assert abs(count*1000/60-duration)<.001
 arr=np.array(frame.convert('RGBA'))
 for j in range(count):
  assert np.array_equal(arr,np.array(Image.open(F/f'{render_index:04d}.png').convert('RGBA')));render_index+=1
assert render_index==252 and abs(total-4200)<.001
assert not np.array_equal(np.array(Image.open(F/'0000.png')),np.array(Image.open(F/'0251.png')))
gif=Image.open(P/'shio-foresee.v01.gif');gif_ms=sum(f.info['duration'] for f in ImageSequence.Iterator(gif));assert gif_ms==4200
video=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(P/'shio-foresee.v01.mp4')]))['streams'][0];assert video['nb_frames']=='252' and video['r_frame_rate']=='60/1' and float(video['duration'])==4.2
subprocess.run(['ffmpeg','-v','error','-i',str(P/'shio-foresee.v01.mp4'),'-f','null','-'],check=True)
results.update({'review_and_scene_exact_4x':True,'apng':{'decoded_frames':im.n_frames,'expanded_render_slots':252,'duration_ms':total,'all_rgba_matches_renderer':True,'num_plays':im.info.get('loop')},'gif':{'decoded_frames':gif.n_frames,'duration_ms':gif_ms,'role':'quantised 2x viewing derivative; not palette authority'},'mp4':{'decoded_frames':252,'fps':60,'duration_ms':4200},'terminal_cleanup':'omen and light hidden; Shio returned to ready; review-context Lost Turn remains removed','runtime':json.loads((P/'runtime-validation.json').read_text()),'visual_review':{'complete_continuous_review':True,'live_playback':'Self-contained HTML played continuously at normal and half speed on dark teal and pale stone backgrounds in Chrome on 2026-12-15. Preparation, palm gesture, omen growth, Lost Turn removal, residue and recovery were readable. No accidental jitter, pose pop, clipping or effect-anchor drift was observed. Pause held at 1785 ms, Replay cleared cue history, and a clean seek to 2300 ms emitted no cues.','light_dark_stills_reviewed':True,'ora_reopened_programmatically':True,'artistically_approved':False,'engine_tested':False},'status':'built, exported, technically checked and continuously browser-reviewed; not artistically approved or engine-tested','missing_formats':['Aseprite source not produced; real layered OpenRaster alternative provided']})
m['status']['technically_checked']=True
(P/'timeline.v01.json').write_text(json.dumps(m,indent=2)+'\n')
html=P/'shio-foresee.v01.html'
html.write_text(html.read_text().replace('\"technically_checked\":false','\"technically_checked\":true'))
results['rendered_layers']=json.loads((P/'render-validation.json').read_text())
results['sha256']={str(p.relative_to(P)):hashlib.sha256(p.read_bytes()).hexdigest()for p in sorted(P.rglob('*'))if p.is_file() and p.name not in ['validation.v01.json']}
(P/'validation.v01.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps({k:v for k,v in results.items()if k not in ['sha256']},indent=2))
