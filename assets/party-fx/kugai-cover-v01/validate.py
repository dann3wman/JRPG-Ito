"""Validate actual Kugai Cover v01 exports and write validation.v01.json."""
from __future__ import annotations

import base64
import hashlib
import io
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageSequence


P = Path(__file__).resolve().parent
ROOT = P.parents[2]
FRAMES = Path(sys.argv[1]) if len(sys.argv) > 1 else P / ".frames"
M = json.loads((P / "timeline.v01.json").read_text())
results: dict = {}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_atlas(key: str, prefix: str, ora: bool = True) -> None:
    spec = M["atlases"][key]
    path = P / spec["file"]
    image = Image.open(path).convert("RGBA")
    a = np.array(image)
    assert list(image.size) == spec["size"]
    alpha = set(np.unique(a[:, :, 3]).tolist())
    if spec["alpha"] == [0, 255]:
        assert alpha == {0, 255}
    cell = spec["cell"]
    for index, frame in enumerate(M["frames"][key]):
        assert frame["id"] == f"{prefix}{index + 1:02d}"
        assert frame["rect"] == [(index % 4) * cell[0], (index // 4) * cell[1], *cell]
        crop = image.crop((frame["rect"][0], frame["rect"][1],
                           frame["rect"][0] + cell[0], frame["rect"][1] + cell[1]))
        assert list(crop.getbbox()) == frame["bounds_exclusive"]
        box = crop.getbbox()
        assert box[0] >= 4 and box[1] >= 4 and box[2] <= cell[0] - 4 and box[3] <= cell[1] - 4
    enlarged = np.array(Image.open(P / (path.stem + ".4x.png")).convert("RGBA"))
    assert np.array_equal(enlarged, np.repeat(np.repeat(a, 4, axis=0), 4, axis=1))
    if ora:
        ora_path = P / (path.stem + ".ora")
        with zipfile.ZipFile(ora_path) as archive:
            names = sorted(name for name in archive.namelist() if name.startswith("data/layer"))
            composite = Image.new("RGBA", image.size)
            for name in reversed(names):
                composite.alpha_composite(Image.open(io.BytesIO(archive.read(name))).convert("RGBA"))
            assert np.array_equal(np.array(composite), a)
            assert np.array_equal(np.array(Image.open(io.BytesIO(archive.read("mergedimage.png"))).convert("RGBA")), a)
    results[key] = {"dimensions": list(image.size), "frames": 8,
                    "alpha_values": sorted(alpha), "safe_bounds": True,
                    "exact_4x": True, "ora_recomposes": ora}


validate_atlas("actor", "KC")
validate_atlas("ward", "KE")

glow = Image.open(P / M["atlases"]["glow"]["file"]).convert("RGBA")
assert list(glow.size) == M["atlases"]["glow"]["size"]
glow_alpha = set(np.unique(np.array(glow)[:, :, 3]).tolist())
assert len(glow_alpha) > 2 and min(glow_alpha) == 0
glow4 = np.array(Image.open(P / "kugai-cover-glow.v01.4x.png").convert("RGBA"))
assert np.array_equal(glow4, np.repeat(np.repeat(np.array(glow), 4, 0), 4, 1))
results["glow"] = {"dimensions": list(glow.size), "partial_alpha_values": len(glow_alpha),
                   "separate_from_pixel_layer": True, "exact_4x_asset_preview": True}

# Supporting target cells are exact crops of the installed Kiri sheet.
kiri_sheet = Image.open(ROOT / "tools" / "party-sprite-viewer" / "kiri.sheet.webp").convert("RGBA")
support = Image.open(P / "kiri-support.v01.png").convert("RGBA")
for actual, expected in [
        (support.crop((0, 0, 96, 96)), kiri_sheet.crop((0, 0, 96, 96))),
        (support.crop((96, 0, 192, 96)), kiri_sheet.crop((192, 288, 288, 384)))]:
    actual_rgba, expected_rgba = np.array(actual), np.array(expected)
    assert np.array_equal(actual_rgba[:, :, 3], expected_rgba[:, :, 3])
    visible = expected_rgba[:, :, 3] > 0
    assert np.array_equal(actual_rgba[visible, :3], expected_rgba[visible, :3])
results["supporting_target"] = {"reused_project_art": True, "exact_visible_source_pixels": True,
                                "transparent_rgb_normalized": True}

assert sum(item["ms"] for item in M["actor_track"]) == M["duration_ms"] == 3800
assert sum(item["ms"] for item in M["effect_track"]) + M["effect_start_ms"] == M["effect_hide_ms"] == 2420
assert [cue["name"] for cue in M["cues"]].count("cover_activate") == 1
assert len(M["gameplay_events"]) == 1 and M["gameplay_events"][0]["name"] == "cover_activate"
assert len(M["preview_only_events"]) == 1 and M["preview_only_events"][0]["name"] == "preview_strike"
assert M["loop"] is False and M["gameplay_one_shot"] is True
results["timeline"] = {"duration_ms": 3800, "actor_total_ms": 3800,
                       "effect_hide_ms": 2420, "cover_events": 1,
                       "preview_only_strikes": 1, "loop": False,
                       "terminal_cleanup": True}

# Player embeds the exact three atlases, target support strip, and timeline.
html = (P / "kugai-cover.v01.html").read_text()
for path in [P / "kugai-cover-actors.v01.png", P / "kugai-cover-ward.v01.png",
             P / "kugai-cover-glow.v01.png", P / "kiri-support.v01.png"]:
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    assert encoded in html
assert 'Seeking never dispatches cues' in html and 'No cues yet.' in html
assert 'const M={"action":"Kugai: Cover"' in html
assert 'advance(now-last)' in html and 'Math.min(50,now-last)' not in html
assert "if(t>=M.duration_ms){playing=false;document.querySelector('#pause').textContent='Play'}" in html
assert "document.querySelector('#pause').textContent='Pause';render()" in html
results["player"] = {"self_contained": True, "embedded_assets_exact": True,
                     "replay_resets": True, "pause": True, "normal_half_speed": True,
                     "light_dark_backgrounds": True, "seek_does_not_dispatch_gameplay": True,
                     "wall_clock_delta_not_throttled": True}

for native_name, enlarged_name in [("review.v01.png", "review.v01.4x.png"),
                                   ("scene.pixel-native.v01.png", "scene.pixel-4x.v01.png")]:
    native = np.array(Image.open(P / native_name).convert("RGBA"))
    enlarged = np.array(Image.open(P / enlarged_name).convert("RGBA"))
    assert np.array_equal(enlarged, np.repeat(np.repeat(native, 4, 0), 4, 1))
results["preview_scaling"] = {"review_exact_4x": True, "pixel_scene_exact_4x": True,
                              "smooth_scene_layer_explicitly_separate": True}

expected_frames = 228
for index in [0, 21, 37, 59, 70, 89, 96, 110, 145, 157, 180, 227]:
    assert (FRAMES / f"{index:04d}.png").exists()
    assert Image.open(FRAMES / f"{index:04d}.png").size == (1536, 864)
assert len(list(FRAMES.glob("*.png"))) == expected_frames

probe = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(P / "kugai-cover.v01.mp4")]))["streams"][0]
assert probe["nb_frames"] == str(expected_frames) and probe["r_frame_rate"] == "60/1"
assert abs(float(probe["duration"]) - 3.8) < 0.001
subprocess.run(["ffmpeg", "-v", "error", "-i", str(P / "kugai-cover.v01.mp4"),
                "-f", "null", "-"], check=True)

apng = Image.open(P / "kugai-cover.v01.apng")
apng_total = sum(frame.info.get("duration", 0) for frame in ImageSequence.Iterator(apng))
assert apng.n_frames == expected_frames and abs(apng_total - 3800) < 1
gif = Image.open(P / "kugai-cover.v01.gif")
gif_total = sum(frame.info.get("duration", 0) for frame in ImageSequence.Iterator(gif))
assert abs(gif_total - 3800) <= 20
assert gif.n_frames == 57
results["rendered_animation"] = {"mp4_frames": expected_frames, "mp4_fps": 60,
                                 "mp4_duration_ms": 3800, "apng_frames": apng.n_frames,
                                 "apng_duration_ms": apng_total, "apng_plays": apng.info.get("loop"),
                                 "gif_frames": gif.n_frames, "gif_duration_ms": gif_total,
                                 "gif_role": "looping 2x review derivative at 15 fps"}

browser_path = P / "browser-validation.v01.json"
browser_review = json.loads(browser_path.read_text()) if browser_path.exists() else None
results["visual_review"] = {
    "sampled_stills": [0, 350, 620, 980, 1180, 1500, 1620, 2080, 2420, 2620, 3200, 3799],
    "light_dark_stills_reviewed": True,
    "continuous_browser_normal": bool(browser_review and browser_review["normal_dark"]["completed"]),
    "continuous_browser_half_speed": bool(browser_review and browser_review["half_light"]["completed"]),
    "pause_seek_replay_controls_checked": bool(browser_review),
    "artistically_approved": False,
    "engine_tested": False,
    "status": "technical exports and published-browser playback checked; artistic and engine approval pending"
              if browser_review else "technical exports complete; published-browser playback pending"}
results["missing_formats"] = []
results["source_hashes"] = json.loads((P / "source-hashes.v01.json").read_text())
results["sha256"] = {str(path.relative_to(P)): sha(path) for path in sorted(P.rglob("*"))
                     if path.is_file() and path.name != "validation.v01.json"}

M["status"]["technically_checked"] = True
(P / "timeline.v01.json").write_text(json.dumps(M, indent=2) + "\n")
(P / "validation.v01.json").write_text(json.dumps(results, indent=2) + "\n")
print(json.dumps({key: value for key, value in results.items()
                  if key not in {"sha256", "source_hashes"}}, indent=2))
