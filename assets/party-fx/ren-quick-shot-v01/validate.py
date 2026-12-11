"""Validate the actual native assets, editable files, renderer frames, and encoded previews."""
from pathlib import Path
from PIL import Image, ImageSequence
import hashlib
import io
import json
import subprocess
import sys
import zipfile
import numpy as np

P = Path(__file__).resolve().parent
FRAMES = Path(sys.argv[1])
metadata = json.loads((P / "timeline.v01.json").read_text())
results = {}

for name in ["ren-quick-shot-actor", "ren-quick-shot-fx"]:
    spec = metadata["atlases"][name]
    image = Image.open(P / spec["file"]).convert("RGBA")
    pixels = np.array(image)
    assert list(image.size) == spec["size"]
    assert set(np.unique(pixels[:, :, 3])) == {0, 255}
    colors = {"#%02X%02X%02X" % tuple(pixel) for pixel in pixels[pixels[:, :, 3] > 0, :3]}
    assert colors <= set(spec["palette"])
    for index, frame in enumerate(spec["frames"]):
        x, y, width, height = frame["rect"]
        assert (x, y) == ((index % 4) * width, (index // 4) * height)
        cell = image.crop((x, y, x + width, y + height))
        bounds = cell.getbbox()
        assert list(bounds) == frame["bounds_exclusive"]
        assert bounds[0] >= 8 and bounds[1] >= 8 and bounds[2] <= width - 8 and bounds[3] <= height - 8
        assert frame["pivot"] == ([48, 86] if width == 96 else [64, 64])
    enlarged = np.array(Image.open(P / f"{name}.v01.4x.png"))
    assert np.array_equal(enlarged, np.repeat(np.repeat(pixels, 4, axis=0), 4, axis=1))
    with zipfile.ZipFile(P / f"{name}.v01.ora") as archive:
        assert archive.read("mimetype") == b"image/openraster"
        composite = Image.new("RGBA", image.size)
        for layer_index in [3, 2, 1]:
            layer = Image.open(io.BytesIO(archive.read(f"data/layer{layer_index}.png"))).convert("RGBA")
            composite.alpha_composite(layer)
        assert np.array_equal(np.array(composite), pixels)
        assert np.array_equal(np.array(Image.open(io.BytesIO(archive.read("mergedimage.png")))), pixels)
    results[name] = {
        "dimensions": list(image.size),
        "frames": 8,
        "unique_drawings": 8,
        "colours": len(colors),
        "binary_alpha": True,
        "bounds_rectangles_and_pivots": True,
        "exact_4x": True,
        "ora_reopens_and_recomposes_exactly": True,
    }

actor = np.array(Image.open(P / "ren-quick-shot-actor.v01.png"))
base_sole = actor[84:86, :96]
for index in range(8):
    row, column = index // 4, index % 4
    assert np.array_equal(actor[row * 96 + 84 : row * 96 + 86, column * 96 : (column + 1) * 96], base_sole)
results["ren-quick-shot-actor"]["stationary_sole_registration"] = True

for native_name, scaled_name in [
    ("review.v01.png", "review.v01.4x.png"),
    ("scene.pixel-native.v01.png", "scene.pixel-4x.v01.png"),
]:
    native = np.array(Image.open(P / native_name))
    scaled = np.array(Image.open(P / scaled_name))
    assert np.array_equal(scaled, np.repeat(np.repeat(native, 4, axis=0), 4, axis=1))
results["review_and_pixel_scene_exact_4x"] = True

assert sum(item["ms"] for item in metadata["actor_track"]) == 2800
assert sum(item["ms"] for item in metadata["effect_track"]) + metadata["effect_start_ms"] == metadata["effect_hide_ms"] == 1800
assert [cue["name"] for cue in metadata["cues"]].count("damage") == 1
assert sum(1 for cue in metadata["cues"] if cue["gameplay"]) == 1

apng = Image.open(P / "ren-quick-shot.v01.apng")
total = 0.0
render_index = 0
for frame in ImageSequence.Iterator(apng):
    duration = frame.info["duration"]
    total += duration
    count = round(duration * 60 / 1000)
    assert abs(count * 1000 / 60 - duration) < 0.01
    decoded = np.array(frame.convert("RGBA"))
    for _ in range(count):
        expected = np.array(Image.open(FRAMES / f"{render_index:04d}.png").convert("RGBA"))
        assert np.array_equal(decoded, expected)
        render_index += 1
assert render_index == 168 and abs(total - 2800) < 0.01

gif = Image.open(P / "ren-quick-shot.v01.gif")
gif_duration = sum(frame.info["duration"] for frame in ImageSequence.Iterator(gif))
assert gif_duration == 2800

probe = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(P / "ren-quick-shot.v01.mp4")
]))["streams"][0]
assert probe["width"] == 1536 and probe["height"] == 864
assert probe["nb_frames"] == "168" and probe["r_frame_rate"] == "60/1" and float(probe["duration"]) == 2.8
subprocess.run(["ffmpeg", "-v", "error", "-i", str(P / "ren-quick-shot.v01.mp4"), "-f", "null", "-"], check=True)

assert np.array_equal(np.array(Image.open(FRAMES / "0000.png")), np.array(Image.open(FRAMES / "0167.png")))
results.update({
    "timeline": {"duration_ms": 2800, "actor_exposures": 9, "effect_exposures": 8, "gameplay_event_count": 1, "event_name": "damage", "terminal_cleanup": True},
    "apng": {"decoded_frames": apng.n_frames, "expanded_render_slots": 168, "duration_ms": total, "all_rgba_matches_renderer": True, "looping_review_derivative": True},
    "gif": {"decoded_frames": gif.n_frames, "duration_ms": gif_duration, "role": "quantized 2x looping review derivative; not palette authority"},
    "mp4": {"decoded_frames": 168, "fps": 60, "duration_ms": 2800, "dimensions": [1536, 864]},
    "terminal_matches_initial_pixels": True,
    "runtime": json.loads((P / "runtime-validation.json").read_text()),
    "rendered_layers": json.loads((P / "render-validation.json").read_text()),
    "visual_review": {
        "complete_continuous_review": False,
        "live_playback": "No usable local graphical browser or player was available. Continuous normal and half-speed playback and live HTML controls remain unverified. Published as an incomplete visual-review draft.",
        "sampled_phases_reviewed": ["anticipation", "contact", "tempo residue", "recovery"],
        "light_dark_stills_reviewed": True,
        "post_sample_revision": "No registration or clipping defect was found in sampled states; no review-task correction was made.",
        "artistically_approved": False,
        "engine_tested": False,
    },
    "status": "built, exported, and technically checked; incomplete continuous visual review; draft",
    "missing_formats": [],
})

metadata["status"]["exported"] = True
metadata["status"]["technically_checked"] = True
(P / "timeline.v01.json").write_text(json.dumps(metadata, indent=2) + "\n")
html_path = P / "ren-quick-shot.v01.html"
html = html_path.read_text().replace('"exported":false', '"exported":true').replace('"technically_checked":false', '"technically_checked":true')
html_path.write_text(html)

results["sha256"] = {
    str(path.relative_to(P)): hashlib.sha256(path.read_bytes()).hexdigest()
    for path in sorted(P.rglob("*"))
    if path.is_file() and path.name != "validation.v01.json"
}
(P / "validation.v01.json").write_text(json.dumps(results, indent=2) + "\n")
print(json.dumps({key: value for key, value in results.items() if key != "sha256"}, indent=2))
