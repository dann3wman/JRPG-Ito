"""Encode the shared renderer's 252 full-resolution frames. Usage: python encode.py FRAMES."""
from PIL import Image
from pathlib import Path
import sys, subprocess
P=Path(__file__).resolve().parent; src=Path(sys.argv[1]); frames=[Image.open(src/f'{i:04d}.png').convert('RGBA') for i in range(252)]
frames[0].save(P/'goku-howl.v01.apng',save_all=True,append_images=frames[1:],duration=1000/60,loop=1,disposal=0,blend=0)
gif=[f.resize((768,432),Image.Resampling.NEAREST).convert('RGB').quantize(colors=128,dither=Image.Dither.NONE) for f in frames]
gif[0].save(P/'goku-howl.v01.gif',save_all=True,append_images=gif[1:],duration=[20,10,20]*84,loop=1,disposal=1,optimize=False)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','60','-i',str(src/'%04d.png'),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(P/'goku-howl.v01.mp4')],check=True)
print('Encoded APNG, GIF and MP4.')
