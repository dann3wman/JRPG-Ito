"""Build Sayo Quick Song raster atlases, editable sources, review sheet and timeline."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import io, json, zipfile, xml.etree.ElementTree as ET
import numpy as np

P = Path(__file__).resolve().parent
NN = Image.Resampling.NEAREST


def source_cells(filename, rows):
    a = np.array(Image.open(P / "source" / filename).convert("RGBA"))
    red = (a[:, :, 0] > 150) & (a[:, :, 0] > a[:, :, 1] * 1.55) & (a[:, :, 0] > a[:, :, 2] * 1.15)
    magenta = (a[:, :, 1] < 70) & (np.maximum(a[:, :, 0], a[:, :, 2]) > 140)
    a[red | magenta, 3] = 0
    a[:, :, 3] = np.where(a[:, :, 3] >= 200, 255, 0)
    a[a[:, :, 3] == 0] = 0
    h, w = a.shape[:2]
    cells = []
    for i in range(rows * 4):
        x0, x1 = round((i % 4) * w / 4), round((i % 4 + 1) * w / 4)
        y0, y1 = round((i // 4) * h / rows), round((i // 4 + 1) * h / rows)
        cells.append(Image.fromarray(a[y0:y1, x0:x1]))
    return cells


def fit_cell(src, size, max_w, max_h, anchor_y, center_x):
    box = src.getbbox(); crop = src.crop(box)
    scale = min(max_w / crop.width, max_h / crop.height)
    small = crop.resize((max(1, round(crop.width * scale)), max(1, round(crop.height * scale))), NN)
    out = Image.new("RGBA", (size, size))
    out.paste(small, (round(center_x - small.width / 2), anchor_y - small.height))
    return out


def palette_map(cells, colours):
    pixels = np.concatenate([np.array(im).reshape(-1, 4) for im in cells])
    rgb = pixels[pixels[:, 3] > 0, :3]
    pal = Image.fromarray(rgb.reshape(1, -1, 3)).quantize(colors=colours, method=Image.Quantize.MEDIANCUT)
    palette = pal.getpalette()[:colours * 3]; result = []
    for im in cells:
        out = im.convert("RGB").quantize(palette=pal, dither=Image.Dither.NONE).convert("RGBA")
        out.putalpha(im.getchannel("A")); a = np.array(out); a[a[:, :, 3] == 0] = 0
        result.append(Image.fromarray(a))
    return result, ["#%02X%02X%02X" % tuple(palette[i:i + 3]) for i in range(0, len(palette), 3)]


def pack(cells, n):
    out = Image.new("RGBA", (n * 4, n * ((len(cells) + 3) // 4)))
    for i, cell in enumerate(cells): out.paste(cell, ((i % 4) * n, (i // 4) * n))
    return out


def write_ora(filename, image, title):
    a = np.array(image); lum = a[:, :, :3].mean(2)
    root = ET.Element("image", w=str(image.width), h=str(image.height), name=title)
    stack = ET.SubElement(root, "stack"); layers = []
    for label, mask in [("Ivory highlights", lum >= 145), ("Colour and midtones", (lum >= 50) & (lum < 145)), ("Slate ink", lum < 50)]:
        b = a.copy(); b[~mask] = 0; layer = Image.fromarray(b); layers.append(layer)
        ET.SubElement(stack, "layer", name=label, src=f"data/layer{len(layers)}.png", opacity="1.0", visibility="visible", x="0", y="0", **{"composite-op": "svg:src-over"})
    with zipfile.ZipFile(P / filename, "w") as z:
        z.writestr("mimetype", "image/openraster", compress_type=zipfile.ZIP_STORED)
        z.writestr("stack.xml", ET.tostring(root))
        for i, layer in enumerate(layers, 1):
            buf = io.BytesIO(); layer.save(buf, format="PNG"); z.writestr(f"data/layer{i}.png", buf.getvalue())
        buf = io.BytesIO(); image.save(buf, format="PNG"); z.writestr("mergedimage.png", buf.getvalue())


actor = [fit_cell(src, 96, 72, 78, 86, 48) for src in source_cells("sayo-quick-song.generated.png", 3)]
sole = actor[0].crop((28, 80, 68, 86))
for frame in actor: frame.paste(sole, (28, 80))
actor, actor_palette = palette_map(actor, 24)
fx = [fit_cell(src, 128, 110, 104, 116, 64) for src in source_cells("quick-song-cadence.generated.png", 2)]
fx, fx_palette = palette_map(fx, 16)
ally = np.array(Image.open(P / "source" / "ally-context.reused.png").convert("RGBA"))
ally[:, :, 3] = np.where(ally[:, :, 3] >= 128, 255, 0); ally[ally[:, :, 3] == 0] = 0
Image.fromarray(ally).save(P / "ally-context.png")

for name, cells, n in [("sayo-quick-song", actor, 96), ("quick-song-cadence", fx, 128)]:
    atlas = pack(cells, n); atlas.save(P / f"{name}.v01.png")
    atlas.resize((atlas.width * 4, atlas.height * 4), NN).save(P / f"{name}.v01.4x.png")
    write_ora(f"{name}.v01.ora", atlas, name)

review = Image.new("RGBA", (552, 664), "#20262C"); draw = ImageDraw.Draw(review); font = ImageFont.load_default()
draw.text((8, 6), "SAYO QUICK SONG V01 / NEW GESTURES AND CADENCE KEYS", font=font, fill="#DDD8CF")
for cells, n, oy, prefix in [(actor, 96, 26, "QS"), (fx, 128, 370, "QM")]:
    for i, cell in enumerate(cells):
        x, y = 8 + (i % 4) * 136, oy + (i // 4) * (n + 16)
        draw.rectangle((x - 1, y - 1, x + n, y + n), outline="#777777")
        review.alpha_composite(cell, (x, y)); draw.text((x, y + n + 2), f"{prefix}{i + 1:02d}", font=font, fill="#DDD8CF")
review.save(P / "review.v01.png"); review.resize((review.width * 4, review.height * 4), NN).save(P / "review.v01.4x.png")

actor_ms = [300, 200, 200, 250, 200, 250, 450, 250, 250, 250, 250, 300, 1050]
effect_ms = [180, 220, 260, 300, 480, 300, 260, 200]
meta = {
    "action": "Sayo: Quick Song", "version": 1, "duration_ms": 4200, "fps": 60, "loop": False,
    "terminal": "cadence and smooth light hidden; target and turn token settled; Sayo ready",
    "scene": {"native": [384, 216], "output": [1536, 864], "origin": "top-left", "baseline": 180,
              "safe_bounds_inclusive": [8, 8, 375, 207], "actor_feet": [280, 180], "effect_pivot": [190, 118],
              "target_feet": [92, 180], "facing": "left"}, "atlases": {},
    "actor_track": [{"frame": f, "ms": ms} for f, ms in list(enumerate(actor_ms[:-1])) + [(0, actor_ms[-1])]],
    "effect_track": [{"frame": i, "ms": ms} for i, ms in enumerate(effect_ms)],
    "effect_start_ms": 850, "effect_hide_ms": 3050,
    "cues": [{"name": "cast", "ms": 850}, {"name": "quick_song_pull", "ms": 2100}, {"name": "effect_clear", "ms": 3050}, {"name": "action_complete", "ms": 4200}],
    "gameplay_events": "Visual Quick Song cue only. Standalone preview shows the established three-slot pull but mutates no queue, balance, status or combat data.",
    "motion": {"actor_x_keys": [[0, 280], [4200, 280]], "target_x_keys": [[0, 92], [4200, 92]],
               "effect_x_keys": [[850, 248], [1450, 220], [2100, 190], [2700, 150], [3050, 132]],
               "target_bob_keys": [[0, 0], [2050, 0], [2180, -3], [2360, 0], [4200, 0]],
               "turn_token_x_keys": [[0, 129], [2100, 129], [2550, 69], [4200, 69]],
               "interpolation": "smoothstep; actor and target translations quantised to native integer pixels",
               "light_envelope_ms": [950, 1900, 2300, 3050], "light_resolution": [768, 432],
               "runtime_transforms": "Twelve drawn Sayo gestures and eight drawn cadence keys. Runtime translates the cadence left, eases the supporting ally by three native pixels, moves the review turn token three 20-pixel slots, and animates separate continuous-alpha light."},
    "layers": [
        {"name": "battle stage and queue review UI", "resolution": [384, 216], "alpha": "opaque", "blend": "source-over", "filter": "nearest", "preview_scale": 4},
        {"name": "rear resonance light", "resolution": [768, 432], "alpha": "continuous", "blend": "source-over", "filter": "linear", "preview_scale": 2},
        {"name": "ally context, Sayo actor and cadence pixels", "resolution": [384, 216], "alpha": [0, 255], "blend": "source-over", "filter": "nearest", "preview_scale": 4},
        {"name": "activation light", "resolution": [768, 432], "alpha": "continuous", "blend": "screen", "filter": "linear", "preview_scale": 2}],
    "status": {"reference_available": True, "specified": True, "generated_built": True, "exported": True, "technically_checked": False, "artistically_approved": False, "engine_tested": False}}

for name, cells, n, palette, prefix, labels in [
    ("sayo-quick-song", actor, 96, actor_palette, "QS", ["ready", "inhale", "hand to chest", "opening note", "open hand", "sustain", "vocal apex", "release", "soften", "breath out", "lower hands", "settle"]),
    ("quick-song-cadence", fx, 128, fx_palette, "QM", ["breath curl", "notes emerge", "staff arc", "three hooks", "full release", "recoil", "fragments", "last note"])]:
    frames = [{"id": f"{prefix}{i + 1:02d}", "row": i // 4 + 1, "column": i % 4 + 1,
               "rect": [i % 4 * n, i // 4 * n, n, n], "pivot": [48, 86] if n == 96 else [64, 64],
               "bounds_exclusive": image.getbbox(), "state": labels[i]} for i, image in enumerate(cells)]
    meta["atlases"][name] = {"file": f"{name}.v01.png", "size": [n * 4, n * ((len(cells) + 3) // 4)], "cell": [n, n], "columns": 4,
                              "rows": (len(cells) + 3) // 4, "gutter": 0, "outer_margin": 0, "safe_bounds_inclusive": [8, 8, n - 9, n - 9],
                              "palette": palette, "alpha": [0, 255], "frames": frames}

(P / "timeline.v01.json").write_text(json.dumps(meta, indent=2) + "\n")
print("Built twelve new Sayo drawings and eight new Quick Song cadence keys.")
