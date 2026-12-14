from pathlib import Path
from PIL import Image, ImageSequence
import numpy as np, json, zipfile, io, hashlib, subprocess, sys

P=Path(__file__).resolve().parent;F=Path(sys.argv[1]);m=json.loads((P/'timeline.v01.json').read_text());results={}
for name in ['hisui-double-cut-actor','double-cut-cross']:
    spec=m['atlases'][name];im=Image.open(P/spec['file']).convert('RGBA');a=np.array(im)
    assert list(im.size)==spec['size'];assert set(np.unique(a[:,:,3]))=={0,255}
    colours={'#%02X%02X%02X'%tuple(x) for x in a[a[:,:,3]>0,:3]};assert colours<=set(spec['palette'])
    for i,frame in enumerate(spec['frames']):
        x,y,w,h=frame['rect'];assert (x,y)==((i%4)*w,(i//4)*h)
        cell=im.crop((x,y,x+w,y+h));box=cell.getbbox();assert list(box)==frame['bounds_exclusive']
        assert box[0]>=8 and box[1]>=8 and box[2]<=w-8 and box[3]<=h-8
    enlarged=np.array(Image.open(P/f'{name}.v01.4x.png').convert('RGBA'))
    assert np.array_equal(enlarged,np.repeat(np.repeat(a,4,0),4,1))
    with zipfile.ZipFile(P/f'{name}.v01.ora') as z:
        assert z.read('mimetype')==b'image/openraster';composite=Image.new('RGBA',im.size)
        for j in [3,2,1]:composite.alpha_composite(Image.open(io.BytesIO(z.read(f'data/layer{j}.png'))).convert('RGBA'))
        assert np.array_equal(np.array(composite),a);assert np.array_equal(np.array(Image.open(io.BytesIO(z.read('mergedimage.png'))).convert('RGBA')),a)
    results[name]={'dimensions':list(im.size),'frames':8,'colours':len(colours),'binary_alpha':True,'bounds_and_anchors':True,'exact_4x':True,'ora_recomposes_exactly':True}
for native,big in [('review.v01.png','review.v01.4x.png'),('scene.pixel-native.v01.png','scene.pixel-4x.v01.png')]:
    a=np.array(Image.open(P/native).convert('RGBA'));b=np.array(Image.open(P/big).convert('RGBA'));assert np.array_equal(b,np.repeat(np.repeat(a,4,0),4,1))

apng=Image.open(P/'hisui-double-cut.v01.apng');total=0;render_index=0
for frame in ImageSequence.Iterator(apng):
    duration=frame.info['duration'];total+=duration;count=round(duration*60/1000);assert abs(count*1000/60-duration)<.001
    arr=np.array(frame.convert('RGBA'))
    for _ in range(count):assert np.array_equal(arr,np.array(Image.open(F/f'{render_index:04d}.png').convert('RGBA')));render_index+=1
assert render_index==252 and abs(total-4200)<.001
assert np.array_equal(np.array(Image.open(F/'0000.png')),np.array(Image.open(F/'0251.png')))
gif=Image.open(P/'hisui-double-cut.v01.gif');gif_ms=sum(frame.info['duration'] for frame in ImageSequence.Iterator(gif));assert gif_ms==4200
video=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(P/'hisui-double-cut.v01.mp4')]))['streams'][0]
assert video['nb_frames']=='252' and video['r_frame_rate']=='60/1' and abs(float(video['duration'])-4.2)<.001
subprocess.run(['ffmpeg','-v','error','-i',str(P/'hisui-double-cut.v01.mp4'),'-f','null','-'],check=True)
m['status']['technically_checked']=True;(P/'timeline.v01.json').write_text(json.dumps(m,indent=2)+'\n')
html=P/'hisui-double-cut.v01.html';html.write_text(html.read_text().replace('"technically_checked":false','"technically_checked":true').replace('"exported":false','"exported":true'))
runtime=json.loads((P/'runtime-validation.json').read_text());rendered=json.loads((P/'render-validation.json').read_text())
results.update({
  'review_and_scene_exact_4x':True,
  'apng':{'decoded_frames':apng.n_frames,'expanded_render_slots':252,'duration_ms':total,'all_rgba_matches_renderer':True,'num_plays':apng.info.get('loop')},
  'gif':{'decoded_frames':gif.n_frames,'duration_ms':gif_ms,'role':'quantised 2x viewing derivative; not palette authority'},
  'mp4':{'decoded_frames':252,'fps':60,'duration_ms':4200},
  'terminal_matches_initial_pixels':True,'runtime':runtime,'rendered_layers':rendered,
  'visual_review':{'complete_continuous_review':False,'normal_speed':False,'half_speed':False,'light_background':False,'dark_background':False,'live_controls':False,'ora_reopened_programmatically':True,'artistically_approved':False,'engine_tested':False},
  'status':'built, exported, and technically checked; live visual review pending; not artistically approved or engine tested','missing_formats':[]})
results['sha256']={str(p.relative_to(P)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(P.rglob('*')) if p.is_file() and p.name!='validation.v01.json'}
(P/'validation.v01.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps({k:v for k,v in results.items() if k!='sha256'},indent=2))
