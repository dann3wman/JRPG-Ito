"""Rebuild discharge stills from the canonical export's full-resolution frames."""
from pathlib import Path
from PIL import Image, ImageDraw
import sys
frames = Path(sys.argv[1])
out = Image.new('RGB', (1152,168), '#252c31')
draw = ImageDraw.Draw(out)
for column, frame in enumerate(range(90,96)):
    im = Image.open(frames / f'{frame:04d}.png')
    assert im.size == (1536,864)
    # Export already uses nearest-neighbor 4x actor pixels; retain the separate soft light.
    out.paste(im.crop((928,480,1120,624)), (column*192,24))
    draw.text((column*192+4,4), f'{frame*1000/60:.1f} ms', fill='white')
out.save(Path(__file__).with_name('canonical-discharge.4x.png'))
