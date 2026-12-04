from pathlib import Path
from PIL import Image, ImageSequence
import numpy as np,json,zipfile,io,hashlib,subprocess,sys
P=Path(__file__).resolve().parent;F=Path(sys.argv[1]);m=json.loads((P/'timeline.v01.json').read_text());results={}
for name in ['natsu-cast','regen-lantern']:
 spec=m['atlases'][name];im=Image.open(P/spec['file']).convert('RGBA');a=np.array(im)
 assert list(im.size)==spec['size'];assert set(np.unique(a[:,:,3]))=={0,255}
 colours={'#%02X%02X%02X'%tuple(x) for x in a[a[:,:,3]>0,:3]};assert colours<=set(spec['palette'])
 for i,f in enumerate(spec['frames']):
  x,y,w,h=f['rect'];assert (x,y)==((i%4)*w,(i//4)*h)
  c=im.crop((x,y,x+w,y+h));box=c.getbbox();assert list(box)==f['bounds_exclusive'];assert box[0]>=8 and box[1]>=8 and box[2]<=w-8 and box[3]<=h-8
  assert f['pivot']==([48,87] if w==96 else [64,106])
 enlarged=Image.open(P/f'{name}.v01.4x.png');assert np.array_equal(np.array(enlarged),np.repeat(np.repeat(a,4,0),4,1))
 with zipfile.ZipFile(P/f'{name}.v01.ora') as z:
  assert z.read('mimetype')==b'image/openraster';composite=Image.new('RGBA',im.size)
  for j in [3,2,1]:composite.alpha_composite(Image.open(io.BytesIO(z.read(f'data/layer{j}.png'))).convert('RGBA'))
  assert np.array_equal(np.array(composite),a);assert np.array_equal(np.array(Image.open(io.BytesIO(z.read('mergedimage.png')))),a)
 if name=='natsu-cast':
  for x0,y0,x1,y1 in [(34,83,47,87),(54,83,66,87)]:
   for i in range(8): assert np.array_equal(a[i//4*96+y0:i//4*96+y1,i%4*96+x0:i%4*96+x1],a[y0:y1,x0:x1])
  assert im.tobytes()==Image.open(P/'source/natsu-cast.review81.png').convert('RGBA').tobytes()
 results[name]={'dimensions':list(im.size),'frames':len(spec['frames']),'colours':len(colours),'binary_alpha':True,'bounds_and_anchors':True,'stationary_boot_registration':name=='natsu-cast','exact_4x':True,'ora_recomposes_exactly':True}
ally=Image.open(P/'kuro-ally.v01.png').convert('RGBA');assert ally.size==(96,96) and set(ally.getchannel('A').getdata())=={0,255}
assert hashlib.sha256((P/'kuro-ally.v01.png').read_bytes()).hexdigest()==json.loads((P/'source-provenance.v01.json').read_text())['kuro']['output_sha256']
for a,b in [('review.v01.png','review.v01.4x.png'),('scene.pixel-native.v01.png','scene.pixel-4x.v01.png')]:
 native=np.array(Image.open(P/a));assert np.array_equal(np.array(Image.open(P/b)),np.repeat(np.repeat(native,4,0),4,1))
# APNG may merge identical holds. Expand the rational durations back to render slots.
im=Image.open(P/'natsu-regen.v01.apng');total=0;render_index=0
for frame in ImageSequence.Iterator(im):
 duration=frame.info['duration'];total+=duration;count=round(duration*60/1000);assert abs(count*1000/60-duration)<.001
 arr=np.array(frame.convert('RGBA'))
 for j in range(count):
  assert np.array_equal(arr,np.array(Image.open(F/f'{render_index:04d}.png').convert('RGBA')));render_index+=1
assert render_index==276 and abs(total-4600)<.001
assert np.array_equal(np.array(Image.open(F/'0000.png')),np.array(Image.open(F/'0275.png'))) # exact ready-state cleanup
gif=Image.open(P/'natsu-regen.v01.gif');gif_ms=sum(f.info['duration'] for f in ImageSequence.Iterator(gif));assert gif_ms==4600
video=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(P/'natsu-regen.v01.mp4')]))['streams'][0];assert video['nb_frames']=='276' and video['r_frame_rate']=='60/1' and float(video['duration'])==4.6
subprocess.run(['ffmpeg','-v','error','-i',str(P/'natsu-regen.v01.mp4'),'-f','null','-'],check=True)
results.update({'review_and_scene_exact_4x':True,'apng':{'decoded_frames':im.n_frames,'expanded_render_slots':276,'duration_ms':total,'all_rgba_matches_renderer':True,'num_plays':im.info.get('loop')},'gif':{'decoded_frames':gif.n_frames,'duration_ms':gif_ms,'role':'quantised 2x viewing derivative; not palette authority'},'mp4':{'decoded_frames':276,'fps':60,'duration_ms':4600},'terminal_effects_hidden':True,'runtime':json.loads((P/'runtime-validation.json').read_text()),'visual_review':{'complete_continuous_review':False,'live_playback':'Not verified in this run. Incomplete visual-review draft.','light_dark_stills_reviewed':True,'ora_reopened_programmatically':True,'artistically_approved':False,'engine_tested':False},'status':'built and technically checked; incomplete visual review; draft','missing_formats':['Aseprite source not produced; real layered OpenRaster alternative provided']})
m['status']['technically_checked']=True
m['status']['exported']=True
(P/'timeline.v01.json').write_text(json.dumps(m,indent=2)+'\n')
html=P/'natsu-regen.v01.html'
html.write_text(html.read_text().replace('\"exported\":false','\"exported\":true').replace('\"technically_checked\":false','\"technically_checked\":true'))
results['rendered_layers']=json.loads((P/'render-validation.json').read_text())
results['sha256']={str(p.relative_to(P)):hashlib.sha256(p.read_bytes()).hexdigest()for p in sorted(P.rglob('*'))if p.is_file() and p.name not in ['validation.v01.json']}
(P/'validation.v01.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps({k:v for k,v in results.items()if k not in ['sha256']},indent=2))
