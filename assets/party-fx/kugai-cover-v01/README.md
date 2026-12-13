# Kugai Cover v01

One new standalone battle action for Kugai. He notices a threatened ally, crosses the party line, raises his tower shield, forms a hollow faceless ward, absorbs one preview-only strike, then returns to guard. The gameplay event is a single `cover_activate` cue at 1180 ms. The staged strike proves the target response is readable but does not apply damage or another status.

## Why this action

Cover already exists in the prototype and is central to Kugai's Guardian role, including the Headless Sculpture role test. It had no action package or open animation PR on 2026-12-13. A visible handoff from ally to shield makes the next-hit rule legible before it matters.

## Art and motion

- New: 8 generated and cleaned Kugai actor drawings, `KC01..KC08`, in a 384 × 192 native atlas of 96 × 96 cells.
- New: 8 generated and cleaned crisp ward/contact drawings, `KE01..KE08`, in a 512 × 224 native atlas of 128 × 112 cells.
- New: separate partial-alpha ward glow derived from the authored ward, rendered with linear filtering and screen compositing.
- Reused: Kiri `idle1` and `hurt1` from the installed project sheet, exported exactly into `kiri-support.v01.png` for scene context.
- Runtime: deterministic integer translation, fixed ward anchor, one ally recoil, and a 60 fps 3800 ms one-shot. Drawn holds remain deliberate.

The actor and crisp ward use binary alpha, nearest filtering, and exact 4× asset previews. Their order is background, Kiri, glow, Kugai, crisp ward, target flash, preview labels. Smooth light is never packed into an import cell.

## Geometry and playback

The scene is 384 × 216 native and 1536 × 864 output. Top-left is the origin. Baseline is y=180. Kugai starts at feet `(286,180)`, intercepts at `(232,180)`, and returns home. Kiri is at `(326,180)`. The ward pivot `(64,56)` sits at world `(258,143)`.

Gameplay and HTML playback are one-shot and hold the cleaned terminal state. The HTML does not auto-loop; Replay starts a new pass and resets actors, effects, target response, and cue history. The GIF alone loops for convenient review. Seeking updates imagery and records cues as non-dispatched history; it never applies gameplay events.

## Files

`kugai-cover.v01.html` is the self-contained player with Replay, Pause, normal/half speed, seek, and light/dark backgrounds. `kugai-cover.v01.mp4`, `.apng`, and `.gif` are rendered derivatives. `timeline.v01.json` is the import and choreography record. `validation.v01.json` records automated checks, while `browser-validation.v01.json` records the published continuous playback and control review. The ORA files hold one editable full-atlas layer per unique drawing. Original generated sources and exact prompts are retained under `source/`.

## Rebuild and validate

```sh
python3 build.py
python3 render_export.py /tmp/kugai-cover-v01-frames
python3 validate.py /tmp/kugai-cover-v01-frames
```

Run `tools/check.sh` from repository root after package validation. This package is technically checked after those commands pass. It is not engine-integrated, engine-tested, or artistically approved merely because its exports decode correctly.

## Continuity

The current Miren recovery bridge and Natsu Halo Glance documents were read as unbuilt specifications, not implementation evidence. The current animation review rotation and open Kuro Drain review PR were inspected and left unchanged. Fresh reference sampling used the supplied five FFRK clips for readable preparation, directional movement, layered activation, impact rhythm, and party-scale protection. No reference character, palette, or timing was copied.
