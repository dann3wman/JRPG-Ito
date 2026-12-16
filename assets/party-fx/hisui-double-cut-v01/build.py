"""Build Hisui Double Cut v01 from the two generated source sheets."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import json, io, zipfile, xml.etree.ElementTree as ET

P = Path(__file__).resolve().parent
NN = Image.Resampling.NEAREST


def source_cells(filename):
    im = Image.open(P / "source" / filename).convert("RGBA")
    a = np.array(im)
    alpha = a[:, :, 3]
    neutral = (a[:, :, :3].min(2) > 190) & ((a[:, :, :3].max(2) - a[:, :, :3].min(2)) < 18)
    a[:, :, 3] = np.where((alpha >= 180) & ~neutral, 255, 0)
    a[a[:, :, 3] == 0] = 0
    im = Image.fromarray(a)
    cells = []
    for i in range(8):
        col, row = i % 4, i // 4
        x0, x1 = round(col * im.width / 4), round((col + 1) * im.width / 4)
        y0, y1 = round(row * im.height / 2), round((row + 1) * im.height / 2)
        cells.append(im.crop((x0, y0, x1, y1)))
    return cells


def fit_cell(src, size, max_w, max_h, baseline=None):
    box = src.getbbox()
    if not box:
        raise ValueError("empty generated cell")
    crop = src.crop(box)
    scale = min(max_w / crop.width, max_h / crop.height)
    nw, nh = max(1, round(crop.width * scale)), max(1, round(crop.height * scale))
    crop = crop.resize((nw, nh), NN)
    out = Image.new("RGBA", (size, size))
    x = round((size - nw) / 2)
    y = baseline - nh if baseline is not None else round((size - nh) / 2)
    out.alpha_composite(crop, (x, y))
    return out


def palette_map(cells, colours):
    pixels = np.concatenate([np.array(im).reshape(-1, 4) for im in cells])
    rgb = pixels[pixels[:, 3] > 0, :3]
    seed = Image.fromarray(rgb.reshape(1, -1, 3)).quantize(colors=colours, method=Image.Quantize.MEDIANCUT)
    palette = seed.getpalette()[:colours * 3]
    mapped = []
    for im in cells:
        out = im.convert("RGB").quantize(palette=seed, dither=Image.Dither.NONE).convert("RGBA")
        out.putalpha(im.getchannel("A"))
        a = np.array(out); a[a[:, :, 3] == 0] = 0
        mapped.append(Image.fromarray(a))
    return mapped, ["#%02X%02X%02X" % tuple(palette[i:i + 3]) for i in range(0, len(palette), 3)]


def pack(cells, size):
    out = Image.new("RGBA", (size * 4, size * 2))
    for i, cell in enumerate(cells):
        out.alpha_composite(cell, ((i % 4) * size, (i // 4) * size))
    return out


def save_ora(filename, name, merged):
    a = np.array(merged); lum = a[:, :, :3].mean(2)
    root = ET.Element("image", w=str(merged.width), h=str(merged.height), name=name)
    stack = ET.SubElement(root, "stack")
    layers = []
    for label, mask in [("Highlights", lum >= 125), ("Midtones", (lum >= 48) & (lum < 125)), ("Ink and cavities", lum < 48)]:
        b = a.copy(); b[~mask] = 0
        layers.append(Image.fromarray(b))
        ET.SubElement(stack, "layer", name=label, src=f"data/layer{len(layers)}.png", opacity="1.0", visibility="visible", x="0", y="0", **{"composite-op": "svg:src-over"})
    with zipfile.ZipFile(P / filename, "w") as z:
        z.writestr("mimetype", "image/openraster", compress_type=zipfile.ZIP_STORED)
        z.writestr("stack.xml", ET.tostring(root))
        for i, layer in enumerate(layers, 1):
            b = io.BytesIO(); layer.save(b, format="PNG"); z.writestr(f"data/layer{i}.png", b.getvalue())
        b = io.BytesIO(); merged.save(b, format="PNG"); z.writestr("mergedimage.png", b.getvalue())


actor = [fit_cell(c, 96, 80, 78, baseline=87) for c in source_cells("hisui-double-cut-actor.generated.png")]
actor, actor_palette = palette_map(actor, 24)
fx = [fit_cell(c, 128, 112, 112) for c in source_cells("double-cut-cross.generated.png")]
fx, fx_palette = palette_map(fx, 16)

for stem, cells, size in [("hisui-double-cut-actor", actor, 96), ("double-cut-cross", fx, 128)]:
    atlas = pack(cells, size)
    atlas.save(P / f"{stem}.v01.png")
    atlas.resize((atlas.width * 4, atlas.height * 4), NN).save(P / f"{stem}.v01.4x.png")
    save_ora(f"{stem}.v01.ora", stem, atlas)

review = Image.new("RGBA", (552, 552), "#20262C")
d = ImageDraw.Draw(review); font = ImageFont.load_default()
def label(x, y, s): d.text((x, y), s, font=font, fill="#DDD8CF")
label(8, 4, "HISUI DOUBLE CUT V01 / ACTOR AND CROSSING CONTACT KEYS")
for cells, size, oy, prefix in [(actor, 96, 24, "DC"), (fx, 128, 256, "CX")]:
    for i, cell in enumerate(cells):
        x, y = 8 + (i % 4) * 136, oy + (i // 4) * (size + 16)
        d.rectangle((x - 1, y - 1, x + size, y + size), outline="#777777")
        review.alpha_composite(cell, (x, y)); label(x, y + size + 2, f"{prefix}{i + 1:02d}")
review.save(P / "review.v01.png")
review.resize((2208, 2208), NN).save(P / "review.v01.4x.png")

actor_track = [(0,300),(1,240),(2,200),(3,220),(4,280),(5,200),(6,260),(7,360),(0,1540)]
effect_ms = [70,90,140,380,70,90,180,300]
meta = {
    "action": "Hisui: Double Cut", "version": 1, "duration_ms": 3600, "fps": 60,
    "loop": False, "terminal": "effects hidden; Hisui ready at home; target recovered",
    "scene": {"native": [384,216], "output": [1536,864], "origin": "top-left", "baseline": 180,
              "safe_bounds_inclusive": [8,8,375,207], "actor_feet": [280,180], "target_feet": [104,180], "facing": "left"},
    "atlases": {},
    "actor_track": [{"frame": f, "ms": ms} for f, ms in actor_track],
    "effect_track": [{"frame": i, "ms": ms} for i, ms in enumerate(effect_ms)],
    "effect_start_ms": 700, "effect_hide_ms": 2020,
    "cues": [
        {"name":"contact_1","ms":860},{"name":"damage_1","ms":860},
        {"name":"contact_2","ms":1540},{"name":"damage_2","ms":1540},
        {"name":"effect_clear","ms":2020},{"name":"recovery_complete","ms":2800},
        {"name":"action_complete","ms":3600}
    ],
    "gameplay_events": "Two damage cues only. No balance, HP, status, Stress, or turn-delay mutation.",
    "motion": {
        "actor_x_keys": [[0,280],[300,280],[540,270],[740,166],[960,160],[1240,174],[1440,162],[1700,158],[2060,180],[2800,280],[3600,280]],
        "target_x_keys": [[0,104],[860,104],[960,94],[1180,104],[1540,104],[1650,92],[1920,104],[3600,104]],
        "interpolation": "smoothstep, rounded native pixels", "target_top": 123,
        "effect_pivot_offset_from_target": [12,-41], "actor_motion": "authored key poses plus deterministic translation"
    },
    "layers": [
        {"name":"background","resolution":[384,216],"alpha":"opaque","blend":"source-over","filter":"nearest","preview_scale":4},
        {"name":"rear trail light","resolution":[768,432],"alpha":"continuous","blend":"source-over","filter":"linear","preview_scale":2},
        {"name":"target, actor, crossing cut","resolution":[384,216],"alpha":[0,255],"blend":"source-over","filter":"nearest","preview_scale":4},
        {"name":"contact glow","resolution":[768,432],"alpha":"continuous","blend":"screen","filter":"linear","preview_scale":2}
    ],
    "status": {"reference_available":True,"specified":True,"generated_built":True,"exported":False,"technically_checked":False,"artistically_approved":False,"engine_tested":False}
}
for stem, cells, size, palette, prefix, pivot in [
    ("hisui-double-cut-actor", actor, 96, actor_palette, "DC", [48,87]),
    ("double-cut-cross", fx, 128, fx_palette, "CX", [64,64]),
]:
    meta["atlases"][stem] = {
        "file": f"{stem}.v01.png", "size": [size*4,size*2], "cell": [size,size], "columns":4, "rows":2,
        "gutter":0, "outer_margin":0, "safe_bounds_inclusive":[8,8,size-9,size-9], "palette":palette, "alpha":[0,255],
        "frames":[{"id":f"{prefix}{i+1:02d}","row":i//4+1,"column":i%4+1,
                   "rect":[i%4*size,i//4*size,size,size],"pivot":pivot,"bounds_exclusive":list(cell.getbbox())}
                  for i,cell in enumerate(cells)]
    }
(P / "timeline.v01.json").write_text(json.dumps(meta, indent=2) + "\n")
print("Built eight Double Cut actor keys and eight crossing-contact effect keys.")
