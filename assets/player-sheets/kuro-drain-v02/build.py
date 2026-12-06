from pathlib import Path
import sys,json,hashlib,zipfile,io
import numpy as np
from PIL import Image,ImageSequence
P=Path(__file__).resolve().parent; S=Path(sys.argv[1]); name='kuro-draincast'
a=Image.open(S/(name+'.v01.png')).convert('RGBA'); b=a.copy(); xy=(323,67); before=b.getpixel(xy); b.putpixel(xy,(0,0,0,0));b.save(P/(name+'.v02.png')); b.resize((1536,1152),Image.Resampling.NEAREST).save(P/(name+'.v02.4x.png'))
with zipfile.ZipFile(S/(name+'.v01.ora')) as src,zipfile.ZipFile(P/(name+'.v02.ora'),'w') as dst:
 for n in src.namelist():
  data=src.read(n)
  if n.endswith('.png'):
   im=Image.open(io.BytesIO(data)).convert('RGBA')
   if im.size==a.size:im.putpixel(xy,(0,0,0,0))
   elif n.startswith('Thumbnails/'): im=b.copy();im.thumbnail((256,256),Image.Resampling.NEAREST)
   o=io.BytesIO();im.save(o,format='PNG');data=o.getvalue()
  dst.writestr(n,data)
j=json.load(open(S/'timeline.v01.json'));atlas=j['atlases']['kuro-draincast'];atlas['file']=name+'.v02.png'
(P/'timing.json').write_text(json.dumps({'atlas':atlas,'actor_track':j['actor_track'],'loop':False,'duration_ms':4600,'timing_assumptions':[],'terminal':j['terminal'],'source_cues':j['cues'],'integration':'Replace actor PNG only in source PR70 package. Other atlas, renderer, effects and importer unchanged.'},indent=2)+'\n')
for tag,im in [('before',a),('after',b)]:
 fs=[]
 for t in j['actor_track']:
  i=t['frame'];c=im.crop((i%4*96,i//4*96,i%4*96+96,i//4*96+96)).resize((384,384),Image.Resampling.NEAREST);f=Image.new('RGB',(384,384),'#626978');f.paste(c,(0,0),c);fs.append(f)
 for speed,m in [('normal',1),('slow',2)]:
  path=P/f'{tag}.{speed}.gif';ds=[t['ms']*m for t in j['actor_track']];fs[0].save(path,save_all=True,append_images=fs[1:],duration=ds,loop=0,disposal=2,optimize=False)
  for i,f in enumerate(ImageSequence.Iterator(Image.open(path))): assert np.array_equal(np.array(f.convert('RGB')),np.array(fs[i])) and f.info['duration']==ds[i]
diff=np.any(np.array(a)!=np.array(b),axis=2);assert diff.sum()==1
assert set(np.unique(np.array(b)[:,:,3]))=={0,255}
for i in range(12):
 c=b.crop((i%4*96,i//4*96,i%4*96+96,i//4*96+96));bb=c.getbbox();assert bb[0]>=8 and bb[1]>=8 and bb[2]<=88 and bb[3]<=88
with zipfile.ZipFile(P/(name+'.v02.ora')) as z:assert np.array_equal(np.array(Image.open(io.BytesIO(z.read('mergedimage.png')))),np.array(b))
v={'source_sha256':hashlib.sha256((S/(name+'.v01.png')).read_bytes()).hexdigest(),'corrected_sha256':hashlib.sha256((P/(name+'.v02.png')).read_bytes()).hexdigest(),'changed_pixels':1,'coordinate':xy,'before_rgba':before,'after_rgba':[0,0,0,0],'unchanged_other_11_cells':True,'binary_alpha':True,'safe_padding':True,'gif_pixels_and_timing_exact':True,'normal_ms':4600,'slow_ms':9200,'ora_merged_matches':True,'artistic_approval':False,'live_playback_verified':False,'engine_tested':False}
(P/'validation.json').write_text(json.dumps(v,indent=2)+'\n')
# Local before/after detail evidence.
o=Image.new('RGB',(512,256),'#626978')
for k,im in enumerate([a,b]):
 c=im.crop((316,58,332,74)).resize((256,256),Image.Resampling.NEAREST);o.paste(c,(k*256,0),c)
o.save(P/'sleeve.before-after.png')
print(json.dumps(v))
