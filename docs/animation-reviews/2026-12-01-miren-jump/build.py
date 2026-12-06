from pathlib import Path
from PIL import Image,ImageSequence
import numpy as np,json,hashlib
P=Path(__file__).resolve().parent;S=P.parents[2]/'assets/player-sheets/miren-jump-v03';im=Image.open(S/'poses.png').convert('RGBA');cells=[im.crop((i%3*64,i//3*64,i%3*64+64,i//3*64+64)) for i in range(6)]
track=[(0,400),(1,400),(2,400),(3,700),(4,320),(5,1080),(0,1100)]
fs=[]
for i,d in track:
 c=cells[i].resize((256,256),Image.Resampling.NEAREST);f=Image.new('RGB',c.size,'#626978');f.paste(c,(0,0),c);fs.append(f)
for name,m in [('normal',1),('slow',2)]:
 path=P/f'poses.{name}.gif';ds=[d*m for i,d in track];fs[0].save(path,save_all=True,append_images=fs[1:],duration=ds,loop=0,disposal=2,optimize=False)
 for i,f in enumerate(ImageSequence.Iterator(Image.open(path))):assert np.array_equal(np.array(f.convert('RGB')),np.array(fs[i])) and f.info['duration']==ds[i]
im.resize((768,512),Image.Resampling.NEAREST).save(P/'poses.4x.png')
o=Image.new('RGB',(512,256),'#626978')
for k,c in enumerate([cells[5],cells[0]]):c=c.resize((256,256),Image.Resampling.NEAREST);o.paste(c,(k*256,0),c)
o.save(P/'recovery-seam.png')
(P/'timing.json').write_text(json.dumps({'source':'assets/player-sheets/miren-jump-v03/timeline.json','track':track,'duration_ms':4400,'loop':False,'preview_repeats':True,'assumptions':['Half-speed inspection uses2x holds.'],'limitation':'Pose-only previews omit authored stage translation and effects; source render.js remains authoritative.'},indent=2)+'\n')
(P/'validation.json').write_text(json.dumps({'sha256':hashlib.sha256((S/'poses.png').read_bytes()).hexdigest(),'size':im.size,'cells':6,'alpha':list(map(int,np.unique(np.array(im)[:,:,3]))),'opaque_colours':len(set(map(tuple,np.array(im)[np.array(im)[:,:,3]>0,:3]))),'bounds':[c.getbbox() for c in cells],'decoded_previews_exact':True,'sprite_changes':False,'live_playback_verified':False,'engine_tested':False},indent=2)+'\n')
