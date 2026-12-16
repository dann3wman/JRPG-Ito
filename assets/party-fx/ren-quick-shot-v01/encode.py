"""Encode the 168 shared-renderer frames as APNG, GIF, and MP4."""
from pathlib import Path
from PIL import Image
import subprocess
import sys

P = Path(__file__).resolve().parent
source = Path(sys.argv[1])
frames = [Image.open(source / f"{index:04d}.png").convert("RGBA") for index in range(168)]
frames[0].save(P / "ren-quick-shot.v01.apng", save_all=True, append_images=frames[1:], duration=1000 / 60, loop=0, disposal=0, blend=0)
gif = [frame.resize((768, 432), Image.Resampling.NEAREST).convert("RGB").quantize(colors=128) for frame in frames]
gif[0].save(P / "ren-quick-shot.v01.gif", save_all=True, append_images=gif[1:], duration=[20, 10, 20] * 56, loop=0, disposal=1)
subprocess.run([
    "ffmpeg", "-v", "error", "-y", "-framerate", "60", "-i", str(source / "%04d.png"),
    "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
    str(P / "ren-quick-shot.v01.mp4"),
], check=True)
print("Encoded looping APNG/GIF review derivatives and a 60 fps MP4.")
