"""Build Kugai Cover v01 from generated source sheets.

The actor and crisp ward layers stay on a native pixel grid. The halo is a
separate partial-alpha light layer. This script never changes gameplay rules.
"""
from __future__ import annotations

import base64
import hashlib
import io
import json
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont


P = Path(__file__).resolve().parent
ROOT = P.parents[2]
NN = Image.Resampling.NEAREST


def clean_source(name: str, threshold: int) -> list[Image.Image]:
    source = Image.open(P / "source" / name).convert("RGBA")
    cells: list[Image.Image] = []
    for i in range(8):
        cell = source.crop(((i % 4) * 384, (i // 4) * 512,
                            (i % 4 + 1) * 384, (i // 4 + 1) * 512))
        a = np.array(cell)
        a[:, :, 3] = np.where(a[:, :, 3] >= threshold, 255, 0)
        a[a[:, :, 3] == 0] = 0
        cells.append(Image.fromarray(a, "RGBA"))
    return cells


def fit_common(cells: list[Image.Image], size: tuple[int, int],
               max_draw: tuple[int, int], baseline: int) -> list[Image.Image]:
    boxes = [cell.getbbox() for cell in cells]
    if any(box is None for box in boxes):
        raise ValueError("generated cell is empty")
    widths = [box[2] - box[0] for box in boxes if box]
    heights = [box[3] - box[1] for box in boxes if box]
    scale = min(max_draw[0] / max(widths), max_draw[1] / max(heights))
    out: list[Image.Image] = []
    for cell, box in zip(cells, boxes):
        crop = cell.crop(box)
        fitted = crop.resize((round(crop.width * scale), round(crop.height * scale)), NN)
        frame = Image.new("RGBA", size)
        x = round((size[0] - fitted.width) / 2)
        y = baseline - fitted.height
        frame.alpha_composite(fitted, (x, y))
        out.append(frame)
    return out


def palette_map(cells: list[Image.Image], colours: int) -> tuple[list[Image.Image], list[str]]:
    pixels = np.concatenate([np.array(im).reshape(-1, 4) for im in cells])
    rgb = pixels[pixels[:, 3] > 0, :3]
    palette_source = Image.fromarray(rgb.reshape(1, -1, 3)).quantize(
        colors=colours, method=Image.Quantize.MEDIANCUT)
    palette = palette_source.getpalette()[:colours * 3]
    result: list[Image.Image] = []
    for im in cells:
        out = im.convert("RGB").quantize(
            palette=palette_source, dither=Image.Dither.NONE).convert("RGBA")
        out.putalpha(im.getchannel("A"))
        a = np.array(out)
        a[a[:, :, 3] == 0] = 0
        result.append(Image.fromarray(a, "RGBA"))
    return result, ["#%02X%02X%02X" % tuple(palette[i:i + 3])
                    for i in range(0, len(palette), 3)]


def pack(cells: list[Image.Image], cell: tuple[int, int]) -> Image.Image:
    out = Image.new("RGBA", (cell[0] * 4, cell[1] * 2))
    for i, frame in enumerate(cells):
        out.alpha_composite(frame, ((i % 4) * cell[0], (i // 4) * cell[1]))
    return out


def save_ora(path: Path, name: str, atlas: Image.Image,
             cells: list[Image.Image], cell_size: tuple[int, int]) -> None:
    root = ET.Element("image", w=str(atlas.width), h=str(atlas.height), name=name)
    stack = ET.SubElement(root, "stack")
    layers: list[tuple[str, Image.Image]] = []
    for i, cell in enumerate(cells):
        layer = Image.new("RGBA", atlas.size)
        layer.alpha_composite(cell, ((i % 4) * cell_size[0], (i // 4) * cell_size[1]))
        layers.append((f"{name} {i + 1:02d}", layer))
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("mimetype", "image/openraster", compress_type=zipfile.ZIP_STORED)
        for index, (label, layer) in enumerate(reversed(layers), 1):
            source = f"data/layer{index}.png"
            ET.SubElement(stack, "layer", name=label, src=source, opacity="1.0",
                          visibility="visible", x="0", y="0",
                          **{"composite-op": "svg:src-over"})
        archive.writestr("stack.xml", ET.tostring(root))
        for index, (_, layer) in enumerate(reversed(layers), 1):
            data = io.BytesIO()
            layer.save(data, format="PNG")
            archive.writestr(f"data/layer{index}.png", data.getvalue())
        merged = io.BytesIO()
        atlas.save(merged, format="PNG")
        archive.writestr("mergedimage.png", merged.getvalue())


def save_asset(name: str, atlas: Image.Image, cells: list[Image.Image],
               cell_size: tuple[int, int], ora: bool = True) -> None:
    atlas.save(P / f"{name}.v01.png")
    atlas.resize((atlas.width * 4, atlas.height * 4), NN).save(P / f"{name}.v01.4x.png")
    if ora:
        save_ora(P / f"{name}.v01.ora", name, atlas, cells, cell_size)


actor = fit_common(clean_source("kugai-cover-actors.generated.png", 180),
                   (96, 96), (84, 80), 86)
actor, actor_palette = palette_map(actor, 24)

ward_source = clean_source("kugai-cover-ward.generated.png", 90)
ward = fit_common(ward_source, (128, 112), (108, 96), 104)
ward, ward_palette = palette_map(ward, 16)

# Smooth light is explicitly separate from the crisp ward import. It keeps
# partial alpha and is rendered with interpolation above the pixel scene.
glow: list[Image.Image] = []
for frame in ward:
    alpha = frame.getchannel("A").filter(ImageFilter.GaussianBlur(5))
    light = Image.new("RGBA", frame.size, (132, 62, 82, 0))
    light.putalpha(alpha.point(lambda value: round(value * 0.38)))
    glow.append(light)

actor_atlas = pack(actor, (96, 96))
ward_atlas = pack(ward, (128, 112))
glow_atlas = pack(glow, (128, 112))
save_asset("kugai-cover-actors", actor_atlas, actor, (96, 96))
save_asset("kugai-cover-ward", ward_atlas, ward, (128, 112))
save_asset("kugai-cover-glow", glow_atlas, glow, (128, 112), ora=False)

# Supporting ally art is reused from the installed Kiri sheet, not generated.
kiri_sheet = Image.open(ROOT / "tools" / "party-sprite-viewer" / "kiri.sheet.webp").convert("RGBA")
kiri = [kiri_sheet.crop((0, 0, 96, 96)), kiri_sheet.crop((2 * 96, 3 * 96, 3 * 96, 4 * 96))]
kiri_atlas = Image.new("RGBA", (192, 96))
kiri_atlas.alpha_composite(kiri[0], (0, 0))
kiri_atlas.alpha_composite(kiri[1], (96, 0))
kiri_atlas.save(P / "kiri-support.v01.png")

review = Image.new("RGBA", (552, 488), "#20262C")
draw = ImageDraw.Draw(review)
font = ImageFont.load_default()
draw.text((8, 6), "KUGAI COVER V01 / NEW ACTOR KEYS", font=font, fill="#DDD8CF")
for i, frame in enumerate(actor):
    x = 8 + (i % 4) * 136
    y = 24 + (i // 4) * 112
    draw.rectangle((x - 1, y - 1, x + 96, y + 96), outline="#777777")
    review.alpha_composite(frame, (x, y))
    draw.text((x, y + 98), f"KC{i + 1:02d}", font=font, fill="#DDD8CF")
draw.text((8, 252), "NEW CRISP WARD KEYS / SMOOTH GLOW EXCLUDED", font=font, fill="#DDD8CF")
for i, frame in enumerate(ward):
    x = 8 + (i % 4) * 136
    y = 270 + (i // 4) * 112
    draw.rectangle((x - 1, y - 1, x + 128, y + 112), outline="#777777")
    review.alpha_composite(frame, (x, y))
    draw.text((x, y + 114), f"KE{i + 1:02d}", font=font, fill="#DDD8CF")
review.save(P / "review.v01.png")
review.resize((review.width * 4, review.height * 4), NN).save(P / "review.v01.4x.png")

actor_track = [
    {"frame": frame, "ms": ms, "beat": beat}
    for frame, ms, beat in [
        (0, 350, "guard ready"), (1, 250, "notice ally"),
        (2, 180, "pivot"), (3, 220, "cross-step"),
        (4, 500, "intercept brace"), (5, 180, "impact compression"),
        (4, 400, "hold line"), (6, 240, "rebound"),
        (7, 300, "recover"), (0, 1180, "ready hold")]]
effect_track = [
    {"frame": frame, "ms": ms}
    for frame, ms in enumerate([160, 180, 220, 320, 120, 220, 240, 340])]

meta = {
    "action": "Kugai: Cover", "version": 1, "duration_ms": 3800,
    "fps": 60, "loop": False,
    "preview_loop": "manual replay only; rendered GIF loops for review convenience",
    "gameplay_one_shot": True,
    "terminal": "ward hidden; preview strike hidden; Kiri idle; Kugai guard-ready at home",
    "scene": {"native": [384, 216], "output": [1536, 864], "origin": "top-left",
              "baseline": 180, "safe_bounds_inclusive": [8, 8, 375, 207],
              "actor_home_feet": [286, 180], "actor_guard_feet": [232, 180],
              "target_feet": [326, 180], "facing": "left"},
    "atlases": {
        "actor": {"file": "kugai-cover-actors.v01.png", "size": [384, 192],
                  "cell": [96, 96], "columns": 4, "rows": 2, "pivot": [48, 86],
                  "gutter": 0, "margin": 0, "alpha": [0, 255], "palette": actor_palette},
        "ward": {"file": "kugai-cover-ward.v01.png", "size": [512, 224],
                 "cell": [128, 112], "columns": 4, "rows": 2, "pivot": [64, 56],
                 "gutter": 0, "margin": 0, "alpha": [0, 255], "palette": ward_palette},
        "glow": {"file": "kugai-cover-glow.v01.png", "size": [512, 224],
                 "cell": [128, 112], "columns": 4, "rows": 2, "pivot": [64, 56],
                 "gutter": 0, "margin": 0, "alpha": "continuous"},
        "supporting_target": {"file": "kiri-support.v01.png", "size": [192, 96],
                              "cell": [96, 96], "columns": 2, "rows": 1,
                              "pivot": [48, 86], "source": "installed Kiri sheet idle1 and hurt1"}},
    "actor_track": actor_track,
    "actor_motion": {"x_keys": [[0, 286], [350, 286], [600, 276], [780, 256],
                                  [1000, 232], [2080, 232], [2620, 286], [3800, 286]],
                     "y_keys": [[0, 180], [780, 178], [1000, 180], [3800, 180]],
                     "interpolation": "smoothstep with integer native positions"},
    "effect_track": effect_track, "effect_start_ms": 620, "effect_hide_ms": 2420,
    "effect_anchor": {"world": [258, 143], "pivot": [64, 56]},
    "target_motion": {"x_keys": [[0, 326], [1500, 326], [1570, 330], [1840, 326], [3800, 326]],
                      "y_keys": [[0, 180], [1500, 180], [1570, 178], [1840, 180], [3800, 180]],
                      "frame": "hurt1 during 1500..1800 ms, otherwise idle1"},
    "cues": [{"name": "cover_activate", "ms": 1180},
             {"name": "preview_strike", "ms": 1500, "gameplay": False},
             {"name": "ward_clear", "ms": 2420},
             {"name": "return", "ms": 2620},
             {"name": "action_complete", "ms": 3800}],
    "gameplay_events": [{"name": "cover_activate", "count": 1,
                         "meaning": "target ally takes half damage from next hit"}],
    "preview_only_events": [{"name": "preview_strike", "count": 1,
                             "meaning": "visual readability test; no HP or status mutation"}],
    "layers": [
        {"name": "battle background", "authored_resolution": [384, 216], "alpha": "opaque",
         "blend": "source-over", "filter": "nearest", "scale": 4},
        {"name": "supporting target", "authored_resolution": [96, 96], "alpha": "binary",
         "blend": "source-over", "filter": "nearest", "scale": 4},
        {"name": "ward glow", "authored_resolution": [128, 112], "alpha": "continuous",
         "blend": "screen", "filter": "linear", "scale": 4},
        {"name": "Kugai actor", "authored_resolution": [96, 96], "alpha": "binary",
         "blend": "source-over", "filter": "nearest", "scale": 4},
        {"name": "crisp ward", "authored_resolution": [128, 112], "alpha": "binary",
         "blend": "source-over", "filter": "nearest", "scale": 4}],
    "frames": {
        "actor": [{"id": f"KC{i + 1:02d}", "rect": [(i % 4) * 96, (i // 4) * 96, 96, 96],
                   "bounds_exclusive": list(frame.getbbox())} for i, frame in enumerate(actor)],
        "ward": [{"id": f"KE{i + 1:02d}", "rect": [(i % 4) * 128, (i // 4) * 112, 128, 112],
                  "bounds_exclusive": list(frame.getbbox())} for i, frame in enumerate(ward)]},
    "status": {"reference_available": True, "specified": True, "generated_built": True,
               "exported": True, "technically_checked": False,
               "artistically_approved": False, "engine_tested": False}}
(P / "timeline.v01.json").write_text(json.dumps(meta, indent=2) + "\n")


def data_url(path: Path) -> str:
    mime = "image/png"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


template = (P / "player.template.html").read_text()
html = (template.replace("__TIMELINE__", json.dumps(meta, separators=(",", ":")))
        .replace("__ACTOR__", data_url(P / "kugai-cover-actors.v01.png"))
        .replace("__WARD__", data_url(P / "kugai-cover-ward.v01.png"))
        .replace("__GLOW__", data_url(P / "kugai-cover-glow.v01.png"))
        .replace("__TARGET__", data_url(P / "kiri-support.v01.png")))
(P / "kugai-cover.v01.html").write_text(html)

hashes = {str(path.relative_to(P)): hashlib.sha256(path.read_bytes()).hexdigest()
          for path in sorted((P / "source").glob("*.png"))}
(P / "source-hashes.v01.json").write_text(json.dumps(hashes, indent=2) + "\n")
print("Built Kugai Cover: 8 actor keys, 8 crisp ward keys, separate smooth glow, and self-contained player.")
