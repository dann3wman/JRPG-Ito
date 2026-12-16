from pathlib import Path
from PIL import Image,ImageSequence
import json,hashlib,numpy as np,sys
P=Path(__file__).resolve().parent;F=Path(sys.argv[1]);a=Image.open(P/'poses.png').convert('RGBA');a.resize((768,512),Image.Resampling.NEAREST).save(P/'poses.4x.png')
fs=[Image.open(F/f'{i:04d}.png').convert('RGB') for i in range(132)]
for speed,mul in [('normal',1),('slow',2)]:
 ds=[d*mul for d in [30,30,40]*44];fs[0].save(P/f'jump.before-after.{speed}.gif',save_all=True,append_images=fs[1:],duration=ds,loop=0,disposal=2)
 assert sum(f.info['duration'] for f in ImageSequence.Iterator(Image.open(P/f'jump.before-after.{speed}.gif')))==4400*mul
out=Image.new('RGB',(768,720))
for k,i in enumerate([89,93,97]):out.paste(fs[i],(0,240*k))
out.save(P/'recovery-comparison.png')
arr=np.array(a);assert set(np.unique(arr[:,:,3]))=={0,255};bounds=[]
for i in range(6):
 b=a.crop((i%3*64,i//3*64,i%3*64+64,i//3*64+64)).getbbox();bounds.append(b);assert b[0]>=8 and b[1]>=8 and b[2]<=56 and b[3]<=56
v={'native_sha256':hashlib.sha256((P/'poses.png').read_bytes()).hexdigest(),'native_unchanged':True,'sheet':[192,128],'cell':[64,64],'count':6,'opaque_colours':len(set(map(tuple,arr[arr[:,:,3]>0,:3]))),'binary_alpha':True,'safe_padding_8px':True,'bounds':bounds,'nearest4x':True,'normal_ms':4400,'slow_ms':8800,'preview_frames':132,'preview_fps':30,'gif_timing':'30/30/40ms cadence approximates30fps; slow doubles every exposure','artistic_approval':False,'engine_tested':False};(P/'asset-validation.json').write_text(json.dumps(v,indent=2)+'\n')
m=json.loads((P/'timeline.json').read_text());m['timing_assumptions']=['Recovery transition: MJ04 from3000 to3180ms; MJ01 from3180ms. Chosen for180ms compact pose and120ms settling before recovery_complete.'];m['review_changes'].append('v04 reuses MJ04 then MJ01 during final300ms of return; no new raster or translation changes.');m['preview_export']={'fps':30,'frame_count':132,'normal_ms':4400,'slow_ms':8800};(P/'timeline.json').write_text(json.dumps(m,indent=2)+'\n')
