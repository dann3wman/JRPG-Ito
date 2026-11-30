from pathlib import Path
import sys,json,hashlib
from PIL import Image,ImageDraw,ImageSequence
import numpy as np
P=Path(__file__).resolve().parent
S=Path(sys.argv[1]); s=Image.open(S/'sayo-hastecast.v01.png').convert('RGBA');j=json.loads((S/'timeline.v01.json').read_text());a=j['atlases']['sayo-hastecast'];track=j['actor_track']
cells=[s.crop(tuple([f['rect'][0],f['rect'][1],f['rect'][0]+96,f['rect'][1]+96])) for f in a['frames']]
contact=Image.new('RGB',(1152,936),'#626978');d=ImageDraw.Draw(contact)
for i,c in enumerate(cells):
 x,y=i%4*288,i//4*312;big=c.resize((288,288),Image.Resampling.NEAREST);contact.paste(big,(x,y),big);d.text((x+8,y+290),f'SH{i+1:02} '+a['frames'][i]['state'],fill='white')
contact.save(P/'haste.frames.3x.png')
fs=[]
for t in track:
 c=cells[t['frame']].resize((384,384),Image.Resampling.NEAREST);f=Image.new('RGB',(384,384),'#626978');f.paste(c,(0,0),c);fs.append(f)
checks={}
for name,m in [('normal',1),('slow',2)]:
 path=P/f'haste.{name}.gif';ds=[t['ms']*m for t in track];fs[0].save(path,save_all=True,append_images=fs[1:],duration=ds,loop=0,disposal=2,optimize=False)
 g=Image.open(path);total=0
 for i,f in enumerate(ImageSequence.Iterator(g)):
  assert np.array_equal(np.array(f.convert('RGB')),np.array(fs[i]));assert f.info['duration']==ds[i];total+=f.info['duration']
 assert total==4600*m;checks[name]={'frames':g.n_frames,'duration_ms':total,'decoded_pixels_and_delays_exact':True}
arr=np.array(s);assert set(np.unique(arr[:,:,3]))=={0,255}
for c in cells:
 b=c.getbbox();assert b[0]>=8 and b[1]>=8 and b[2]<=88 and b[3]<=88
(P/'timing.json').write_text(json.dumps({'atlas':a,'actor_track':track,'loop':False,'terminal':'hold SH01','duration_ms':4600,'timing_assumptions':[],'preview_loop_only':True},indent=2)+'\n')
(P/'validation.json').write_text(json.dumps({'source_sha256':hashlib.sha256((S/'sayo-hastecast.v01.png').read_bytes()).hexdigest(),'size':s.size,'cells':len(cells),'binary_alpha':True,'safe_padding':True,'opaque_colours':len(set(map(tuple,arr[arr[:,:,3]>0,:3]))),'previews':checks,'sprite_edits':False,'motion_approved':False,'engine_tested':False},indent=2)+'\n')
