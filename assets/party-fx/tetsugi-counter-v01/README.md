# Tetsugi: Counter v01

Exactly one new 4.0-second defensive battle action. Tetsugi sinks into guard, crosses his wrapped arms, takes the ward against his stitched chest, presents an open palm as Counter arms, then releases back to ready. The package does not perform a retaliation. The existing battle engine owns attacks that arrive while Counter is active.

**Built and exported; technically checked; incomplete continuous visual-review draft.** It is not artistically approved or engine-tested. Open `tetsugi-counter.v01.html` for Replay, Pause, Normal/Half speed, seek, and dark/pale backgrounds. Gameplay and HTML playback are one-shot. Replay clears cue history, actor state, and effects. Seeking samples visual state without gameplay events.

## New and reused work

New raster art: eight full-body Counter stance keys and eight counter-ward keys. The first generated ward source incorrectly included a robed actor. It was rejected and edited into an effect-only source before import. No actor or effect drawing is borrowed from Chakra or another action. Tetsugi's Chakra source was used only as the identity reference.

Reused engineering: the established player, OpenRaster, atlas, and validation approach from the Chakra package, rewritten for this action. No existing gameplay, review sheet, or separate Character Animation Review output changes. The secondary battle floor is preview context, not a background asset. There is no placeholder actor or target.

## Geometry and registration

Top-left origin, x right, y down. Actor atlas is 384x192, 4 columns by 2 rows, 96x96 cells, zero gutters and margins. Actor pivot is (48,87), all eight frames end on occupied row 85, and the scene anchor is (236,180). The two-pixel pivot gap preserves the existing package's floor placement. Actor faces left and receives no runtime translation, scale, rotation, or jitter.

Ward atlas is 512x256, 4 columns by 2 rows, 128x128 cells, zero gutters and margins. Ward pivot is (64,64), placed at (236,137). All pixel art uses binary alpha, shared per-sheet palettes, nearest filtering, and exact 4x preview enlargement. The generated 1536x1024 sheets are sliced as 384x512 cells, alpha-thresholded at 200, and reduced with one fixed sheet transform.

Scene is 384x216 native and 1536x864 output. Pixel layer is 384x216 and exported separately. Smooth ward light is authored at 768x432, uses continuous alpha and linear filtering, and is also exported separately.

## Drawings, exposures, and cues

The actor has eight distinct drawings and nine exposures. TC01 returns for the terminal hold.

| Cell | Drawing | Exposure start | Duration |
| --- | --- | ---: | ---: |
| TC01 | Low ready guard | 0 ms | 300 ms |
| TC02 | Heel sink | 300 ms | 250 ms |
| TC03 | Arms cross | 550 ms | 300 ms |
| TC04 | Compact brace | 850 ms | 450 ms |
| TC05 | Impact-receiving guard | 1300 ms | 500 ms |
| TC06 | Open-palm Counter apex | 1800 ms | 550 ms |
| TC07 | Controlled release | 2350 ms | 350 ms |
| TC08 | Ready recovery | 2700 ms | 300 ms |

TC01 holds from 3000 to 4000 ms. The ward begins at 700 ms and hides at 3150 ms.

| Cell | Drawing | Exposure start | Duration |
| --- | --- | ---: | ---: |
| CW01 | Stitch spark | 700 ms | 200 ms |
| CW02 | Two feather hooks | 900 ms | 250 ms |
| CW03 | Four hooked feathers | 1150 ms | 300 ms |
| CW04 | Closed feather brace | 1450 ms | 400 ms |
| CW05 | Taut stitched activation | 1850 ms | 450 ms |
| CW06 | Broken-rib recoil echo | 2300 ms | 350 ms |
| CW07 | Persistent ward ring | 2650 ms | 300 ms |
| CW08 | Residue barbs and thread | 2950 ms | 200 ms |

Cues are brace at 850 ms, counter_armed at 1900 ms, effect_clear at 3150 ms, and action_complete at 4000 ms. Only counter_armed is a gameplay event. It arms the established Counter-until-next-turn rule exactly once. No damage, healing, Stress, balance, or retaliation logic is implemented here.

## Layer rules

Back to front: opaque native battle floor; 768x432 rear ward light; rear half of the ward; actor; front half of the same ward cell; activation glint; review caption. Pixel layers are source-over, binary alpha, nearest-filtered, and previewed at exactly 4x. Smooth light uses continuous alpha, source-over plus a restrained screen glint, linear filtering, and 2x enlargement to output size. The effect remains readable with smooth light disabled.

Actor uses up to 24 opaque colours, ward up to 16. Exact palettes, rectangles, pivots, occupied bounds, tracks, events, and compositing rules are in `timeline.v01.json`. The ORA files contain real highlight, midtone, and ink value layers and reconstruct the native atlases exactly. They are editable sources, not semantic limb rigs.

## Files and reproduction

- `source/*.generated.png` and `source/generation-prompts.txt`: generated source and complete prompts.
- Native atlases, matching `.4x.png`, and `.ora`: clean import art and editable layers.
- `review.v01.png` and `review.v01.4x.png`: labels outside import cells.
- `tetsugi-counter.v01.html`, `.mp4`, `.apng`, and `.gif`: playable and rendered previews.
- `timeline.v01.json`, renderer/build scripts, and validation JSON: reproducible timing and checks.

Requirements: Python 3 with Pillow and NumPy, Node with `@napi-rs/canvas`, and ffmpeg/ffprobe.

```sh
python3 build.py
node export.cjs /tmp/tetsugi-counter-frames
python3 encode.py /tmp/tetsugi-counter-frames
node test.cjs
node check-render.cjs
python3 validate.py /tmp/tetsugi-counter-frames
```

## Validation and limits

Checks cover atlas dimensions, 16 row-major frame rectangles, bounds, pivots, shared palettes, binary alpha, common actor baseline, exact 4x replication, ORA reconstruction, 4000 ms timing, one Counter event, seek/replay/pause/half-speed behavior, 401 rendered layer samples, APNG pixel equality, GIF timing, MP4 frame count and decode, terminal cleanup, and self-contained player controls.

Generated sources, the contact sheet, sampled reference windows, and light/dark scene stills were visually inspected. Continuous normal and half-speed playback and live browser controls were unavailable in this workspace. The package remains a playable exported draft pending full continuous artistic review, user approval, and target-engine import.
