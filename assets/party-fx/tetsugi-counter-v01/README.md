# Tetsugi: Counter v01

Exactly one new 4.0-second defensive action. Tetsugi sinks into guard, crosses his wrapped arms, receives a bone-feather ward against his stitched chest, presents an open palm as Counter arms, then settles to ready. The action does not perform retaliation. The battle engine owns attacks received while Counter is active.

**Built, exported, and technically checked. Continuous playback review, artistic approval, and engine testing remain outstanding.** Open `tetsugi-counter.v01.html` from this directory for Replay, Pause, normal/half speed, seeking, and dark/light backgrounds. Playback and gameplay are one-shot. Replay clears visual state and cue history. Seeking samples visuals without dispatching gameplay events.

## New and reused work

New raster art: eight full-body Counter stance drawings and eight counter-ward drawings. The first ward generation incorrectly included a robed actor, so it was rejected and edited into an effect-only source before import. No drawing is borrowed from another action. Tetsugi's Chakra art was used only as an identity reference.

Reused engineering: package conventions and validation structure from existing battle actions. The renderer, timing, and player are action-specific. There is no placeholder actor or target. The battle floor is preview context, not a new background asset.

## Geometry and registration

- Actor: 384x192 atlas, 4 columns by 2 rows, 96x96 cells, no gutter or margin, pivot `(48,87)`, common lowest occupied row 85, scene anchor `(236,180)`, facing left.
- Ward: 512x256 atlas, 4 columns by 2 rows, 128x128 cells, no gutter or margin, pivot `(64,64)`, scene pivot `(236,137)`.
- Scene: 384x216 native and 1536x864 interactive output, top-left origin, safe bounds `(8,8)` through `(375,207)`.
- Pixel art: binary alpha, shared per-sheet palette, source-over, nearest filtering, exact 4x lossless WebP previews.
- Smooth light: separate 768x432 layer, continuous alpha, linear filtering, source-over with a restrained screen glint, enlarged 2x to output.

The actor receives no runtime translation, scale, rotation, shake, or random offset. The generated source was reduced once per sheet with a fixed transform, then registered to the common baseline.

## Drawings and timing

The actor uses eight distinct drawings and nine exposures: ready 300 ms, heel sink 250, arms cross 300, compact brace 450, receiving guard 500, open-palm apex 550, release 350, recovery 300, then ready 1000. The ward begins at 700 ms and uses eight drawings for 200, 250, 300, 400, 450, 350, 300, and 200 ms before hiding at 3150 ms.

Cues are `brace` at 850 ms, `counter_armed` at 1900 ms, `effect_clear` at 3150 ms, and `action_complete` at 4000 ms. Only `counter_armed` is gameplay and it occurs exactly once. Damage, healing, Stress, balance, and retaliation logic are not implemented here.

## Files

- `source/*.cleaned-source.png`: cleaned native generated art.
- `source/layers/*.png` and manifests: editable ink, midtone, and highlight layers that reconstruct both atlases exactly.
- Native `.png` atlases and `.4x.webp` files: clean import art and exact nearest-neighbor previews.
- `review.v01.webp`: labeled keys with labels outside import cells.
- `tetsugi-counter.v01.html`, `render.js`, and adjacent atlases: offline interactive playback package.
- `tetsugi-counter.v01.mp4`: 384x216, 60 fps, 4000 ms rendered playback.
- `timeline.v01.json`, scripts, and `validation.v01.json`: machine-readable timing, reproduction, and actual checks.

APNG, GIF, OpenRaster, and the raw 1536x1024 generator sheets are not in the published package because the authenticated GitHub publisher rejected blobs above its transfer limit. Cleaned native sources and real separated PNG layers preserve the editable art used by the build. The complete generation prompts remain in `source/generation-prompts.txt`.

## Reproduce and validate

Requirements: Python 3 with Pillow and NumPy, Node with `@napi-rs/canvas`, and ffmpeg/ffprobe.

```sh
python3 build.py
node export.cjs /tmp/tetsugi-counter-frames
python3 encode.py /tmp/tetsugi-counter-frames
node test.cjs
node check-render.cjs
python3 validate.py /tmp/tetsugi-counter-frames
```

Validation covers dimensions, 16 row-major rectangles, occupied bounds, pivots, palettes, binary alpha, actor baseline, exact 4x pixels, editable-layer reconstruction, 4000 ms total, one Counter event, seek/replay/pause/half-speed behavior, 401 rendered samples, MP4 frame count/decode, effect cleanup, terminal state, and offline player controls.

Generated sources, labeled keys, five freshly sampled reference windows, and dark/light stills were inspected. Continuous normal and half-speed playback was unavailable in this workspace. This is a real playable exported draft, not production-approved art or target-engine integration.
