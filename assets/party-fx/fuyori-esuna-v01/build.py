"""Clean generated Esuna art, register it, and export editable layered sources."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np, json, io, zipfile, xml.etree.ElementTree as ET

P = Path(__file__).resolve().parent
NN = Image.Resampling.NEAREST


def cells_from_source(name, size, thresholds):
    source = Image.open(P / "source" / name).convert("RGBA")
    w, h = source.size
    cells = []
    for i in range(8):
        x0 = round((i % 4) * w / 4)
        x1 = round((i % 4 + 1) * w / 4)
        y0 = round((i // 4) * h / 2)
        y1 = round((i // 4 + 1) * h / 2)
        cell = source.crop((x0, y0, x1, y1)).resize((size, size), NN)
        a = np.array(cell)
        a[:, :, 3] = np.where(a[:, :, 3] >= thresholds[i], 255, 0)
        a[a[:, :, 3] == 0] = 0
        cells.append(Image.fromarray(a))
    return cells


def shift_to(im, dx, dy):
    out = Image.new("RGBA", im.size)
    out.paste(im, (dx, dy))
    return out


def palette_map(cells, colours):
    pixels = np.concatenate([np.array(im).reshape(-1, 4) for im in cells])
    rgb = pixels[pixels[:, 3] > 0, :3]
    pal = Image.fromarray(rgb.reshape(1, -1, 3)).quantize(
        colors=colours, method=Image.Quantize.MEDIANCUT
    )
    palette = pal.getpalette()[: colours * 3]
    result = []
    for im in cells:
        out = im.convert("RGB").quantize(palette=pal, dither=Image.Dither.NONE).convert("RGBA")
        out.putalpha(im.getchannel("A"))
        a = np.array(out)
        a[a[:, :, 3] == 0] = 0
        result.append(Image.fromarray(a))
    return result, ["#%02X%02X%02X" % tuple(palette[i:i + 3]) for i in range(0, len(palette), 3)]


def pack(cells, n):
    atlas = Image.new("RGBA", (n * 4, n * 2))
    for i, cell in enumerate(cells):
        atlas.alpha_composite(cell, ((i % 4) * n, (i // 4) * n))
    return atlas


def ora(name, im, layer_names):
    a = np.array(im)
    lum = a[:, :, :3].mean(2)
    masks = [lum < 55, (lum >= 55) & (lum < 150), lum >= 150]
    root = ET.Element("image", w=str(im.width), h=str(im.height), name=name)
    stack = ET.SubElement(root, "stack")
    layers = []
    for label, mask in zip(layer_names, masks):
        b = a.copy()
        b[~mask] = 0
        layers.append(Image.fromarray(b))
        ET.SubElement(stack, "layer", name=label, src=f"data/layer{len(layers)}.png",
                      opacity="1.0", visibility="visible", x="0", y="0",
                      **{"composite-op": "svg:src-over"})
    with zipfile.ZipFile(P / name, "w") as z:
        z.writestr("mimetype", "image/openraster", compress_type=zipfile.ZIP_STORED)
        z.writestr("stack.xml", ET.tostring(root))
        for i, layer in enumerate(layers):
            b = io.BytesIO()
            layer.save(b, format="PNG")
            z.writestr(f"data/layer{i + 1}.png", b.getvalue())
        b = io.BytesIO()
        im.save(b, format="PNG")
        z.writestr("mergedimage.png", b.getvalue())


# The actor source was generated as a regular 4x2 sheet. Resize whole cells with
# one scale, then register by the planted boot cluster rather than the long vial thread.
actor = cells_from_source("fuyori-esuna-cast.generated.png", 96, [220] * 8)
registered = []
for im in actor:
    box = im.getbbox()
    bottom = box[3]
    band = np.array(im)[:, :, 3]
    ys, xs = np.where((band > 0) & (np.indices(band.shape)[0] >= max(0, bottom - 8)))
    centre = round((xs.min() + xs.max()) / 2) if len(xs) else 48
    registered.append(shift_to(im, 48 - centre, 86 - bottom))
actor = registered
# The pose is planted. Preserve only the measured boot area, never coat or thread pixels.
boot = actor[0].crop((29, 79, 68, 87))
for im in actor:
    im.paste((0, 0, 0, 0), (29, 79, 68, 87))
    im.alpha_composite(boot, (29, 79))
actor, actor_palette = palette_map(actor, 24)

# High thresholds remove the generated fog matte while retaining the authored ring.
# The residue cell intentionally uses a lower threshold because it is faint by design.
fx = cells_from_source("esuna-unbinding.generated.png", 128,
                       [248, 248, 248, 248, 244, 242, 240, 220])
centred = []
for im in fx:
    box = im.getbbox()
    if box:
        centred.append(shift_to(im, 64 - round((box[0] + box[2]) / 2),
                                  64 - round((box[1] + box[3]) / 2)))
    else:
        centred.append(im)
fx, fx_palette = palette_map(centred, 16)

for name, cells, n, layers in [
    ("fuyori-esuna-cast", actor, 96, ["Ink and cavities", "Coat and skin", "Vial highlights"]),
    ("esuna-unbinding", fx, 128, ["Wine ink and masks", "Ash-blue ring", "Ivory activation"]),
]:
    atlas = pack(cells, n)
    atlas.save(P / f"{name}.v01.png")
    atlas.resize((atlas.width * 4, atlas.height * 4), NN).save(P / f"{name}.v01.4x.png")
    ora(f"{name}.v01.ora", atlas, layers)

review = Image.new("RGBA", (552, 552), "#20262c")
d = ImageDraw.Draw(review)
font = ImageFont.load_default()


def label(x, y, value):
    mask = Image.new("1", (540, 14))
    ImageDraw.Draw(mask).text((0, 0), value, font=font, fill=1)
    review.paste("#ddd8cf", (x, y), mask)


label(8, 4, "FUYORI ESUNA V01 / UNBIND AFFLICTION AND RECOVER")
for cells, n, oy, prefix in [(actor, 96, 24, "FE"), (fx, 128, 256, "EU")]:
    for i, cell in enumerate(cells):
        x = 8 + (i % 4) * 136
        y = oy + (i // 4) * (n + 16)
        d.rectangle((x - 1, y - 1, x + n, y + n), outline="#777777")
        review.alpha_composite(cell, (x, y))
        label(x, y + n + 2, f"{prefix}{i + 1:02d}")
review.save(P / "review.v01.png")
review.resize((2208, 2208), NN).save(P / "review.v01.4x.png")

meta = {
    "action": "Fuyori: Esuna",
    "version": 1,
    "duration_ms": 4400,
    "fps": 60,
    "loop": False,
    "preview_loop": "none; Replay resets actors, effects and cue history",
    "gameplay_policy": "one-shot; hold ready at 4400ms until battle regains control",
    "terminal": "effect hidden; Fuyori ready; target recovered",
    "scene": {
        "native": [384, 216], "output": [1536, 864], "origin": "top-left",
        "baseline": 180, "safe_bounds_inclusive": [8, 8, 375, 207],
        "caster_feet": [270, 180], "target_feet": [112, 180],
        "effect_pivot": [112, 132], "facing": "left"
    },
    "atlases": {},
    "actor_track": [{"frame": f, "ms": ms} for f, ms in
                    [(0, 350), (1, 300), (2, 350), (3, 450), (4, 500),
                     (5, 450), (6, 350), (7, 350), (0, 1300)]],
    "effect_track": [{"frame": i, "ms": ms} for i, ms in
                     enumerate([350, 350, 400, 400, 250, 350, 350, 250])],
    "effect_start_ms": 700,
    "effect_hide_ms": 3400,
    "cues": [
        {"name": "vial_open", "ms": 550, "kind": "visual"},
        {"name": "status_clear", "ms": 2200, "kind": "gameplay", "count": 1,
         "statuses": ["Silence", "Paralyze", "Confuse"]},
        {"name": "effect_clear", "ms": 3400, "kind": "visual"},
        {"name": "action_complete", "ms": 4400, "kind": "visual"}
    ],
    "gameplay_events": "Exactly one status_clear cue. No HP, MP, damage, balance, or duration change.",
    "motion": {
        "caster": "fixed integer position; distinct drawn poses and held exposures",
        "target_x_keys": [[0, 112], [2199, 112], [2200, 109], [2380, 114], [2850, 112], [4400, 112]],
        "target_y_keys": [[0, 180], [2199, 180], [2200, 178], [2550, 176], [3100, 180], [4400, 180]],
        "effect": "target-centred authored drawings; no random offsets",
        "interpolation": "smoothstep, rounded to native integer pixels"
    },
    "layers": [
        {"name": "background", "resolution": [384, 216], "alpha": "opaque", "blend": "source-over", "filter": "nearest", "preview_scale": 4},
        {"name": "target and caster", "resolution": [384, 216], "alpha": [0, 255], "blend": "source-over", "filter": "nearest", "preview_scale": 4},
        {"name": "esuna unbinding", "resolution": [384, 216], "alpha": [0, 255], "blend": "source-over", "filter": "nearest", "preview_scale": 4},
        {"name": "activation light", "resolution": [768, 432], "alpha": "continuous", "blend": "screen", "filter": "linear", "preview_scale": 2}
    ],
    "reuse": {
        "kuro-ally.reused.png": "unchanged target context copied from natsu-cura-v01",
        "runtime": "deterministic scene choreography adapted from established party-fx package structure"
    },
    "status": {
        "reference_available": True, "specified": True, "generated_built": True,
        "exported": True, "technically_checked": False, "artistically_approved": False,
        "engine_tested": False
    }
}
for name, cells, n, palette, prefix, pivot in [
    ("fuyori-esuna-cast", actor, 96, actor_palette, "FE", [48, 86]),
    ("esuna-unbinding", fx, 128, fx_palette, "EU", [64, 64]),
]:
    meta["atlases"][name] = {
        "file": name + ".v01.png", "size": [n * 4, n * 2], "cell": [n, n],
        "columns": 4, "rows": 2, "gutter": 0, "outer_margin": 0,
        "safe_bounds_inclusive": [8, 8, n - 9, n - 9], "palette": palette,
        "alpha": [0, 255],
        "frames": [{
            "id": f"{prefix}{i + 1:02d}", "row": i // 4 + 1,
            "column": i % 4 + 1, "rect": [i % 4 * n, i // 4 * n, n, n],
            "pivot": pivot, "bounds_exclusive": cell.getbbox()
        } for i, cell in enumerate(cells)]
    }

states = {
    "fuyori-esuna-cast": ["ready", "brace and open", "raise vial", "guide thread",
                           "activate", "hold follow-through", "cork vial", "lower",],
    "esuna-unbinding": ["thread finds masks", "afflictions legible", "ring forms",
                         "masks lift", "ivory activation", "moths fracture",
                         "fragments spiral", "clean residue"],
}
for name, labels in states.items():
    for frame, state in zip(meta["atlases"][name]["frames"], labels):
        frame["state"] = state

(P / "timeline.v01.json").write_text(json.dumps(meta, indent=2) + "\n")
print("Built 8 new actor keys and 8 new Esuna effect keys from generated source art.")
