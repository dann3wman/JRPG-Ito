# Miren: Quick Hit v01

One new 3.8-second standalone battle action. Miren compresses into a hover, crosses the battle space, drives his fused spear-arm through a compact contact, applies one Delay cue, follows the target recoil, then releases and returns to his ready hover. This implements his established early-party `Quick Hit: Delay 2` role without changing CTB rules or combat balance.

**Generated, assembled, exported, and technically checked as an incomplete visual-review draft.** It is not artistically approved or engine-tested. Open `miren-quick-hit.v01.html` from a local server for Replay, Pause, Normal/Half speed, seek, and light/dark backgrounds. The HTML and gameplay policy are one-shot. Replay resets actors, effects, time, and cue history. Seeking applies no gameplay events.

## Why this action

Quick Hit is established in the design document but had no action package on the current default branch or in the open action pull requests inspected on December 10, 2026. It gives Miren a short grounded role test distinct from his longer Jump study. Spiral Cut, Cure, Tetsugi Counter, Sayo Counter-Melody, and Fuyori Esuna were excluded because they already have built or open work.

## New and reused work

New generated raster art: eight complete Miren action keys and eight spear-thread/delay-marker effect keys. Both source images are retained under `source/`; the build cleans, registers, quantizes, packs, and exports them. The prepared actor keys change body gesture, fused-spear direction, hair, cloth, and knee articulation. Runtime translation supports the dash, but it is not the main animation.

Reused supporting context: `target-context.png` is an unchanged 64x64 training target from the existing Hisui Blood Strike package. It is secondary context and visibly labelled outside usable art. Miren's Jump v03 art was used as an identity reference only and is not packed into this action.

Runtime choreography is deterministic: smoothstep translation on native integer coordinates, target recoil, one separately rendered smooth contact light, and cue-state handling. There is no random jitter, camera shake, gameplay mutation, actor blur, resampled rotation, or interpolation between unrelated drawings.

## Geometry and import

Top-left origin, x right, y down. The pixel scene is 384x216 and the exact pixel preview is 1536x864 at 4x nearest-neighbor. Baseline is y180. Safe scene bounds are x8..375 and y8..207 inclusive.

Actor atlas: 384x192, four columns by two rows, 96x96 cells, zero gutters and margins, fixed pivot (48,87), facing left, binary alpha, 24-color shared palette. The generated cells are reduced proportionally on one common grid and their lowest occupied pixels are registered to local row86. No per-pose recentering is applied.

Effect atlas: 512x256, four columns by two rows, 128x128 cells, zero gutters and margins, pivot (64,64), binary alpha, 16-color shared palette. The effect remains target-centered during recoil. FX05 is composited behind the target so the response silhouette remains readable.

Layer order and rules:

1. Battlefield: 384x216 opaque pixel layer, source-over, nearest, 4x.
2. Smooth contact light: authored at 768x432, continuous alpha, source-over, linear, 2x.
3. Pixel effect, target, and Miren: 384x216, alpha 0/255, source-over, nearest, 4x.

The smooth light is not baked into either import atlas. All pixel art remains readable with the smooth layer hidden.

## Timeline

Actor exposures total 3800 ms: MQ01 320, MQ02 260, MQ03 200, MQ04 120, MQ05 140, MQ06 160, MQ07 180, MQ08 240, then MQ01 holds 2180 ms. The eight effect keys begin at 700 ms with holds 80,100,100,120,140,160,180,220 ms and clear at 1800 ms.

Miren begins at native anchor (290,180), reaches contact near x150, follows the target recoil from x150 to x138 through 1180 ms, releases at 1200 ms, and returns to x290 by 2100 ms. The target begins at x104, reaches x92 at 1180 ms, and settles by 1500 ms. Every runtime position is rounded to the native grid.

Cues: `dash_start` 780 ms; `delay_applied` 1100 ms exactly once; `effect_clear` 1800 ms; `action_complete` 3800 ms. The standalone preview reports the gameplay cue but does not mutate turn order. The target recoil is the visible response. At 3800 ms Miren is ready, the target is settled, and every transient effect is hidden.

## Files

- `source/*.generated.png`: original action-specific generated rasters.
- `miren-quick-hit-actor.v01.*`, `miren-quick-hit-effects.v01.*`: native PNG, exact 4x PNG, and layered OpenRaster source.
- `timeline.v01.json`: rectangles, pivots, exposures, motion, layers, events, and terminal policy.
- `review.v01.*`, `scene-contact.*`, `scene-pixel-*`: labelled and contrast review evidence.
- `miren-quick-hit.v01.html`, `.mp4`, `render.js`: playable and rendered previews plus runtime source.
- `build.py`, `test.cjs`, `validation.v01.json`: deterministic build and actual validation results.

Run from this directory:

```sh
python3 build.py
node test.cjs
```

Then run `tools/check.sh` at the repository root.

## Review status and limitations

Both generated source sheets, all sixteen cleaned keys, dark and light contact stills, the registered contact/release positions, and decoded movie metadata were inspected. The first assembled pass was revised because the contact star hid the target and the held spear failed to follow target recoil. The rebuilt version places contact FX behind the target and follows recoil through release.

Actual checks cover dimensions, row-major rectangles, fixed pivots, binary alpha, shared palettes, scene bounds, timeline totals, event count, terminal cleanup, replay/reset/seek behavior, exact 4x replication, ORA reopening, and MP4 decode. The rendered MP4 is 768x432 at 60 fps for practical review; the pixel-authority preview is the separate exact 1536x864 PNG and the browser displays the native canvas at exact 4x.

Continuous live browser playback was unavailable in this environment. Normal and half-speed control logic was tested, but full perceptual playback was not observed. The placeholder target is not production enemy art. CTB Delay application and scheduler behavior remain untested in the battle engine. Treat this as a playable/exported draft, not polished or production-approved.
