"""Clean generated source, register cells, pack atlases, and export editable ORA files."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import io
import json
import zipfile
import xml.etree.ElementTree as ET
import numpy as np

P = Path(__file__).resolve().parent
NN = Image.Resampling.NEAREST


def split_source(name):
    image = Image.open(P / "source" / name).convert("RGBA")
    width, height = image.size
    cells = []
    for index in range(8):
        column, row = index % 4, index // 4
        x0, x1 = round(column * width / 4), round((column + 1) * width / 4)
        y0, y1 = round(row * height / 2), round((row + 1) * height / 2)
        cell = np.array(image.crop((x0, y0, x1, y1)))
        cell[:, :, 3] = np.where(cell[:, :, 3] >= 200, 255, 0)
        cell[cell[:, :, 3] == 0] = 0
        cells.append(Image.fromarray(cell))
    return cells


def quantize(cells, colour_count):
    pixels = np.concatenate([np.array(cell).reshape(-1, 4) for cell in cells])
    opaque = pixels[pixels[:, 3] > 0, :3]
    seed = Image.fromarray(opaque.reshape(1, -1, 3)).quantize(
        colors=colour_count, method=Image.Quantize.MEDIANCUT
    )
    palette = seed.getpalette()[: colour_count * 3]
    cleaned = []
    for cell in cells:
        output = cell.convert("RGB").quantize(palette=seed, dither=Image.Dither.NONE).convert("RGBA")
        output.putalpha(cell.getchannel("A"))
        array = np.array(output)
        array[array[:, :, 3] == 0] = 0
        cleaned.append(Image.fromarray(array))
    colors = ["#%02X%02X%02X" % tuple(palette[i : i + 3]) for i in range(0, len(palette), 3)]
    return cleaned, colors


def clean_actor(source):
    cells = []
    for cell in source:
        box = cell.getbbox()
        crop = cell.crop(box)
        scale = 74 / crop.height
        resized = crop.resize((round(crop.width * scale), 74), NN)
        output = Image.new("RGBA", (96, 96))
        # Generated source keeps the character's right contour stable. Use that
        # as a body anchor so the left-facing pistol extension does not shift him.
        output.alpha_composite(resized, (76 - resized.width, 12))
        cells.append(output)
    # A planted action may change cloth and arm pixels, but not the two-pixel sole strip.
    sole = cells[0].crop((0, 84, 96, 86))
    for cell in cells:
        cell.paste(sole, (0, 84))
    return quantize(cells, 24)


def clean_effect(source):
    cells = []
    for cell in source:
        crop = cell.crop(cell.getbbox())
        scale = min(90 / crop.width, 90 / crop.height)
        resized = crop.resize((max(1, round(crop.width * scale)), max(1, round(crop.height * scale))), NN)
        output = Image.new("RGBA", (128, 128))
        output.alpha_composite(resized, ((128 - resized.width) // 2, (128 - resized.height) // 2))
        cells.append(output)
    return quantize(cells, 18)


def pack(cells, size):
    output = Image.new("RGBA", (size * 4, size * 2))
    for index, cell in enumerate(cells):
        output.alpha_composite(cell, ((index % 4) * size, (index // 4) * size))
    return output


def export_ora(filename, image):
    array = np.array(image)
    luminance = array[:, :, :3].mean(axis=2)
    root = ET.Element("image", w=str(image.width), h=str(image.height), name=filename)
    stack = ET.SubElement(root, "stack")
    layers = []
    masks = [
        ("Highlights", luminance >= 130),
        ("Color and midtones", (luminance >= 45) & (luminance < 130)),
        ("Ink and cavities", luminance < 45),
    ]
    for index, (label, mask) in enumerate(masks, start=1):
        pixels = array.copy()
        pixels[~mask] = 0
        layers.append(Image.fromarray(pixels))
        ET.SubElement(
            stack,
            "layer",
            name=label,
            src=f"data/layer{index}.png",
            opacity="1.0",
            visibility="visible",
            x="0",
            y="0",
            **{"composite-op": "svg:src-over"},
        )
    with zipfile.ZipFile(P / filename, "w") as archive:
        archive.writestr("mimetype", "image/openraster", compress_type=zipfile.ZIP_STORED)
        archive.writestr("stack.xml", ET.tostring(root))
        for index, layer in enumerate(layers, start=1):
            data = io.BytesIO()
            layer.save(data, format="PNG")
            archive.writestr(f"data/layer{index}.png", data.getvalue())
        data = io.BytesIO()
        image.save(data, format="PNG")
        archive.writestr("mergedimage.png", data.getvalue())


actor_cells, actor_palette = clean_actor(split_source("ren-quick-shot-actor.generated.png"))
effect_cells, effect_palette = clean_effect(split_source("ren-quick-shot-fx.generated.png"))

for stem, cells, size in [
    ("ren-quick-shot-actor", actor_cells, 96),
    ("ren-quick-shot-fx", effect_cells, 128),
]:
    atlas = pack(cells, size)
    atlas.save(P / f"{stem}.v01.png")
    atlas.resize((atlas.width * 4, atlas.height * 4), NN).save(P / f"{stem}.v01.4x.png")
    export_ora(f"{stem}.v01.ora", atlas)


review = Image.new("RGBA", (600, 590), "#20262C")
draw = ImageDraw.Draw(review)
font = ImageFont.load_default()
draw.text((12, 8), "REN QUICK SHOT V01 / NEW ACTOR AND EFFECT KEYS", fill="#DDD8CF", font=font)
for cells, size, y0, prefix in [
    (actor_cells, 96, 34, "RQ"),
    (effect_cells, 128, 278, "QF"),
]:
    for index, cell in enumerate(cells):
        x = 12 + (index % 4) * 146
        y = y0 + (index // 4) * (size + 20)
        draw.rectangle((x - 1, y - 1, x + size, y + size), outline="#777777")
        review.alpha_composite(cell, (x, y))
        draw.text((x, y + size + 3), f"{prefix}{index + 1:02d}", fill="#DDD8CF", font=font)
review.save(P / "review.v01.png")
review.resize((2400, 2360), NN).save(P / "review.v01.4x.png")


actor_track = [
    {"frame": frame, "ms": duration}
    for frame, duration in [(0, 300), (1, 180), (2, 140), (3, 120), (4, 120), (5, 220), (6, 260), (7, 260), (0, 1200)]
]
effect_track = [
    {"frame": frame, "ms": duration}
    for frame, duration in enumerate([60, 70, 100, 100, 120, 220, 260, 250])
]

meta = {
    "action": "Ren: Quick Shot",
    "version": 1,
    "duration_ms": 2800,
    "fps": 60,
    "loop": False,
    "terminal": "all effects hidden; Ren ready; target recovered; cue history complete",
    "scene": {
        "native": [384, 216],
        "output": [1536, 864],
        "origin": "top-left",
        "baseline": 180,
        "safe_bounds_inclusive": [8, 8, 375, 207],
        "actor_feet": [280, 180],
        "target_feet": [104, 180],
        "muzzle": [250, 138],
        "contact": [104, 150],
        "facing": "left",
    },
    "atlases": {},
    "actor_track": actor_track,
    "effect_track": effect_track,
    "effect_start_ms": 620,
    "effect_hide_ms": 1800,
    "cues": [
        {"name": "prepare", "ms": 300, "gameplay": False},
        {"name": "muzzle", "ms": 680, "gameplay": False},
        {"name": "damage", "ms": 850, "gameplay": True},
        {"name": "effect_clear", "ms": 1800, "gameplay": False},
        {"name": "action_complete", "ms": 2800, "gameplay": False},
    ],
    "gameplay_events": "Preview emits one damage cue. It does not mutate HP, CTB, status, combat balance, or engine state.",
    "motion": {
        "actor_x_keys": [[0, 280], [2800, 280]],
        "target_x_keys": [[0, 104], [850, 104], [930, 96], [1120, 96], [1480, 104], [2800, 104]],
        "target_y_keys": [[0, 0], [850, 0], [930, -2], [1120, -2], [1480, 0], [2800, 0]],
        "projectile": "muzzle (250,138) to contact (104,150) during 750..850 ms; target-centered effects follow target afterward",
        "interpolation": "smoothstep, rounded to integer native pixels",
    },
    "layers": [
        {"name": "background", "resolution": [384, 216], "alpha": "opaque", "blend": "source-over", "filter": "nearest", "preview_scale": 4, "order": 0},
        {"name": "rear light", "resolution": [768, 432], "alpha": "continuous", "blend": "source-over", "filter": "linear", "preview_scale": 2, "order": 1},
        {"name": "target, actor, shot pixels", "resolution": [384, 216], "alpha": [0, 255], "blend": "source-over", "filter": "nearest", "preview_scale": 4, "order": 2},
        {"name": "foreground activation light", "resolution": [768, 432], "alpha": "continuous", "blend": "screen", "filter": "linear", "preview_scale": 2, "order": 3},
    ],
    "status": {
        "reference_available": True,
        "specified": True,
        "generated_built": True,
        "exported": False,
        "technically_checked": False,
        "artistically_approved": False,
        "engine_tested": False,
    },
}


def atlas_spec(stem, cells, size, palette, prefix, states):
    return {
        "file": f"{stem}.v01.png",
        "size": [size * 4, size * 2],
        "cell": [size, size],
        "columns": 4,
        "rows": 2,
        "gutter": 0,
        "outer_margin": 0,
        "safe_bounds_inclusive": [8, 8, size - 9, size - 9],
        "palette": palette,
        "alpha": [0, 255],
        "frames": [
            {
                "id": f"{prefix}{index + 1:02d}",
                "state": states[index],
                "row": index // 4 + 1,
                "column": index % 4 + 1,
                "rect": [index % 4 * size, index // 4 * size, size, size],
                "pivot": [48, 86] if size == 96 else [64, 64],
                "bounds_exclusive": list(cell.getbbox()),
                "unique_drawing": True,
            }
            for index, cell in enumerate(cells)
        ],
    }


meta["atlases"]["ren-quick-shot-actor"] = atlas_spec(
    "ren-quick-shot-actor",
    actor_cells,
    96,
    actor_palette,
    "RQ",
    ["ready", "draw", "compressed aim", "snap-fire", "recoil", "follow-through", "lower", "settle"],
)
meta["atlases"]["ren-quick-shot-fx"] = atlas_spec(
    "ren-quick-shot-fx",
    effect_cells,
    128,
    effect_palette,
    "QF",
    ["chamber glint", "muzzle hook", "needle projectile", "contact spark", "contact fracture", "broken tempo ring", "ring collapse", "last smoke hook"],
)
(P / "timeline.v01.json").write_text(json.dumps(meta, indent=2) + "\n")
print("Built eight new actor drawings and eight new Quick Shot effect drawings.")
