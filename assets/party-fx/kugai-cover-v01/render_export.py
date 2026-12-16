"""Render the standalone Kugai Cover scene and encode review derivatives."""
from __future__ import annotations

import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


P = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else P / ".frames"
NN = Image.Resampling.NEAREST
BL = Image.Resampling.BILINEAR
M = json.loads((P / "timeline.v01.json").read_text())
ACTOR = Image.open(P / "kugai-cover-actors.v01.png").convert("RGBA")
WARD = Image.open(P / "kugai-cover-ward.v01.png").convert("RGBA")
GLOW = Image.open(P / "kugai-cover-glow.v01.png").convert("RGBA")
TARGET = Image.open(P / "kiri-support.v01.png").convert("RGBA")
FONT = ImageFont.load_default()


def ease(value: float) -> float:
    value = max(0.0, min(1.0, value))
    return value * value * (3 - 2 * value)


def keys(ms: float, points: list[list[int]]) -> float:
    for index in range(1, len(points)):
        if ms < points[index][0]:
            a, b = points[index - 1], points[index]
            return a[1] + (b[1] - a[1]) * ease((ms - a[0]) / (b[0] - a[0]))
    return points[-1][1]


def track(ms: float, items: list[dict], start: int = 0) -> int:
    ms -= start
    if ms < 0:
        return -1
    for item in items:
        if ms < item["ms"]:
            return item["frame"]
        ms -= item["ms"]
    return -1


def sprite(layer: Image.Image, atlas: Image.Image, cell: tuple[int, int], cols: int,
           frame: int, world: tuple[int, int], pivot: tuple[int, int]) -> None:
    if frame < 0:
        return
    x = frame % cols * cell[0]
    y = frame // cols * cell[1]
    source = atlas.crop((x, y, x + cell[0], y + cell[1]))
    layer.alpha_composite(source, (round(world[0] - pivot[0]), round(world[1] - pivot[1])))


def phase(ms: float) -> str:
    if ms < 350: return "PREPARE"
    if ms < 620: return "NOTICE"
    if ms < 1180: return "INTERCEPT"
    if ms < 1500: return "COVER SET"
    if ms < 1840: return "IMPACT"
    if ms < 2420: return "RESIDUE"
    if ms < 2620: return "CLEAR"
    return "RECOVERY"


def render(ms: float, background: str = "dark", labels: bool = True,
           smooth: bool = True) -> Image.Image:
    light = background == "light"
    native = Image.new("RGBA", (384, 216), "#C4C2B4" if light else "#101D26")
    draw = ImageDraw.Draw(native)
    draw.rectangle((0, 184, 383, 215), fill="#AAA89F" if light else "#14242B")
    draw.rectangle((210, 180, 348, 182), fill="#88877F" if light else "#0A141A")
    pose = max(0, track(ms, M["actor_track"]))
    fx = track(ms, M["effect_track"], M["effect_start_ms"])
    ax = round(keys(ms, M["actor_motion"]["x_keys"]))
    ay = round(keys(ms, M["actor_motion"]["y_keys"]))
    tx = round(keys(ms, M["target_motion"]["x_keys"]))
    ty = round(keys(ms, M["target_motion"]["y_keys"]))
    target_frame = 1 if 1500 <= ms < 1800 else 0
    sprite(native, TARGET, (96, 96), 2, target_frame, (tx, ty), (48, 86))
    sprite(native, ACTOR, (96, 96), 4, pose, (ax, ay), (48, 86))
    if fx >= 0:
        sprite(native, WARD, (128, 112), 4, fx, (258, 143), (64, 56))
    out = native.resize((1536, 864), NN)
    if smooth and fx >= 0:
        source = GLOW.crop(((fx % 4) * 128, (fx // 4) * 112,
                            (fx % 4 + 1) * 128, (fx // 4 + 1) * 112)).resize((512, 448), BL)
        glow_layer = Image.new("RGBA", out.size)
        glow_layer.alpha_composite(source, ((258 - 64) * 4, (143 - 56) * 4))
        screened = ImageChops.screen(out.convert("RGB"), glow_layer.convert("RGB")).convert("RGBA")
        out = Image.composite(screened, out, glow_layer.getchannel("A"))
        # Crisp ward returns above the smooth authored light.
        crisp = WARD.crop(((fx % 4) * 128, (fx // 4) * 112,
                           (fx % 4 + 1) * 128, (fx // 4 + 1) * 112)).resize((512, 448), NN)
        out.alpha_composite(crisp, ((258 - 64) * 4, (143 - 56) * 4))
    if 1500 <= ms < 1620:
        flash = Image.new("RGBA", out.size)
        burst = ImageDraw.Draw(flash)
        center = ((tx - 40) * 4, (ty - 48) * 4)
        for end in [((tx - 61) * 4, (ty - 63) * 4), ((tx - 20) * 4, (ty - 69) * 4),
                    ((tx - 8) * 4, (ty - 46) * 4), ((tx - 24) * 4, (ty - 28) * 4),
                    ((tx - 63) * 4, (ty - 31) * 4)]:
            burst.line((center, end), fill=(236, 235, 230, 210), width=8)
        burst.ellipse((center[0] - 10, center[1] - 10, center[0] + 10, center[1] + 10),
                      fill=(123, 35, 48, 235))
        out.alpha_composite(flash)
    if labels:
        d = ImageDraw.Draw(out)
        colour = "#18151A" if light else "#E4DDE3"
        d.text((32, 24), "KUGAI / NEW ACTION ART", font=FONT, fill=colour, stroke_width=1)
        d.text((32, 56), "KIRI / REUSED SUPPORT ART", font=FONT, fill=colour, stroke_width=1)
        d.text((32, 88), "PREVIEW STRIKE / NO HP EVENT", font=FONT, fill=colour, stroke_width=1)
        text = phase(ms)
        box = d.textbbox((0, 0), text, font=FONT)
        d.text(((1536 - (box[2] - box[0])) // 2, 824), text, font=FONT, fill=colour, stroke_width=1)
    return out


if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
count = round(M["duration_ms"] * M["fps"] / 1000)
for index in range(count):
    render(index * 1000 / M["fps"]).save(OUT / f"{index:04d}.png", optimize=True)

render(1500, "dark").save(P / "scene.dark.v01.png")
render(1500, "light").save(P / "scene.light.v01.png")
pixel_native = render(1500, "dark", labels=False, smooth=False).resize((384, 216), NN)
pixel_native.save(P / "scene.pixel-native.v01.png")
pixel_native.resize((1536, 864), NN).save(P / "scene.pixel-4x.v01.png")

subprocess.run(["ffmpeg", "-v", "error", "-framerate", "60", "-i", str(OUT / "%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                str(P / "kugai-cover.v01.mp4"), "-y"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-framerate", "60", "-i", str(OUT / "%04d.png"),
                "-plays", "1", "-f", "apng", str(P / "kugai-cover.v01.apng"), "-y"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-framerate", "60", "-i", str(OUT / "%04d.png"),
                "-vf", "fps=15,scale=768:432:flags=neighbor", "-loop", "0", str(P / "kugai-cover.v01.gif"), "-y"], check=True)

report = {"frames": count, "fps": 60, "duration_ms": M["duration_ms"],
          "dark_and_light_stills": True, "pixel_scene_exact_4x": True,
          "smooth_layer": "separate glow, bilinear, screen blend",
          "output_directory": str(OUT)}
(P / "render-validation.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
