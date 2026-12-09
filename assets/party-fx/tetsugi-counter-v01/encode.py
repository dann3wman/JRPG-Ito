"""Encode the renderer's 240 slots as a compact native-size MP4. Usage: python encode.py FRAMES."""
from pathlib import Path
from PIL import Image
import sys, subprocess
P=Path(__file__).resolve().parent;src=Path(sys.argv[1])
subprocess.run(["ffmpeg","-v","error","-y","-framerate","60","-i",str(src/"%04d.png"),"-vf","scale=384:216:flags=neighbor","-c:v","libx264","-crf","38","-preset","veryslow","-pix_fmt","yuv420p","-movflags","+faststart",str(P/"tetsugi-counter.v01.mp4")],check=True)
for stem in ["scene.dark.v01","scene.light.v01","scene.light-layer.v01","scene.pixel-4x.v01"]:
    source=P/f"{stem}.png";target=P/f"{stem}.webp"
    image=Image.open(source).convert("RGBA")
    if stem in ["scene.dark.v01","scene.light.v01"]:image.save(target,"WEBP",quality=70,method=6)
    else:image.save(target,"WEBP",lossless=True,method=6,quality=100,exact=True)
    source.unlink()
print("Encoded 384x216, 60 fps MP4 and compact lossless scene previews.")
