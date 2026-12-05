"""Make a nearest-neighbor diagnostic without modifying the source atlas."""
from pathlib import Path
from PIL import Image,ImageDraw
p=Path(__file__).parent
im=Image.open(p.parents[1]/'party-fx/tetsugi-chakra-v01/tetsugi-breath.v01.png').convert('RGBA')
out=Image.new('RGB',(1280,240),'#aab5ba');d=ImageDraw.Draw(out)
for i in range(8):
 crop=im.crop((i%4*96+34,i//4*96+18,i%4*96+60,i//4*96+49))
 crop=crop.resize((156,186),Image.Resampling.NEAREST)
 out.paste(crop,(i*160,30),crop);d.text((i*160+4,8),f'TC{i+1:02d}',fill='black')
out.save(p/'tetsugi-heads-2026-12-04.png')
