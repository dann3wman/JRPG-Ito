"""Verify canonical Kuro delivery against its merged v02 repair and previews."""
from pathlib import Path
from PIL import Image, ImageSequence
import subprocess, io, json, hashlib, numpy as np, base64
R=Path(__file__).resolve().parents[3]; P=R/'assets/party-fx/kuro-drain-v01'; V=R/'assets/player-sheets/kuro-drain-v02'
base='98dd195aeba2c73e7c2726251a20ee7966f413a1'
original=subprocess.check_output(['git','show',base+':assets/party-fx/kuro-drain-v01/kuro-draincast.v01.png'],cwd=R)
a=Image.open(io.BytesIO(original)).convert('RGBA');b=Image.open(P/'kuro-draincast.v01.png').convert('RGBA')
assert (P/'kuro-draincast.v01.png').read_bytes()==(V/'kuro-draincast.v02.png').read_bytes()
y,x=np.where(np.any(np.array(a)!=np.array(b),axis=2));assert list(zip(x,y))==[(323,67)]
assert a.getpixel((323,67))==(41,31,49,255) and b.getpixel((323,67))==(0,0,0,0)
m=json.loads((P/'timeline.v01.json').read_text());old=json.loads(subprocess.check_output(['git','show',base+':assets/party-fx/kuro-drain-v01/timeline.v01.json'],cwd=R))
assert m==old
assert base64.b64encode((P/'kuro-draincast.v01.png').read_bytes()).decode() in (P/'kuro-drain.v01.html').read_text()
# Reconstruct every preview frame from the reopened canonical PNG, checking the
# already-versioned previews rather than committing redundant identical copies.
for tag,im in [('before',a),('after',b)]:
 for speed,mult in [('normal',1),('slow',2)]:
  # Iterator objects must be compared as they are decoded, not retained references.
  count=0
  for count,f in enumerate(ImageSequence.Iterator(Image.open(V/f'{tag}.{speed}.gif')),1):
   step=m['actor_track'][count-1];i=step['frame'];c=im.crop((i%4*96,i//4*96,i%4*96+96,i//4*96+96)).resize((384,384),Image.Resampling.NEAREST)
   expected=Image.new('RGB',(384,384),'#626978');expected.paste(c,(0,0),c)
   assert np.array_equal(np.array(expected),np.array(f.convert('RGB')))
   assert f.info['duration']==step['ms']*mult
  assert count==len(m['actor_track'])==13
out={'canonical_source_sha256':hashlib.sha256(original).hexdigest(),'canonical_corrected_sha256':hashlib.sha256((P/'kuro-draincast.v01.png').read_bytes()).hexdigest(),'merged_v02_byte_identical':True,'changed_pixels':1,'changed_frame':'KR04','coordinate':[323,67],'other_11_cells_unchanged':True,'timeline_byte_equivalent_json':True,'html_embedded_png_exact':True,'existing_before_after_previews_reconstructed_exactly':True,'normal_ms':4600,'slow_ms':9200,'artistic_approval':False,'engine_tested':False}
(Path(__file__).parent/'integration-validation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
