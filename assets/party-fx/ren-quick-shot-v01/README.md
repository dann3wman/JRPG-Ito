# Ren: Quick Shot v01

New standalone 2.8-second battle action. Built, exported, and technically checked. Published as an incomplete continuous-visual-review draft. It is not artistically approved or engine-tested.

[Offline player](ren-quick-shot.v01.html) | [MP4](ren-quick-shot.v01.mp4) | [APNG](ren-quick-shot.v01.apng) | [GIF](ren-quick-shot.v01.gif) | [Validation](validation.v01.json)

Ren makes a compact draw, snaps the pistol level, fires one needle-straight shot, absorbs the recoil, and settles. The target recoils while a broken circular tempo sigil briefly closes around it. The action then clears to Ren's ready stance. This is useful now because Quick Shot is an established zero-MP, Delay 2 action in both `docs/design-doc.md` and `index.html`, but no Quick Shot animation package or open PR existed on the December 11 default branch. It gives Ren a fast, low-commitment attack that is visually distinct from Delay Shot.

## New and reused work

- New: eight generated and cleaned Ren actor drawings, RQ01 through RQ08.
- New: eight generated and cleaned shot, contact, tempo-ring, and smoke drawings, QF01 through QF08.
- New: Quick Shot timing, projectile motion, target recoil, light envelopes, self-contained player, rendered previews, source files, and validation.
- Reused: the 64x64 labeled secondary target from Ren Delay Shot as scene context only. No target pixel is an importable Quick Shot asset.
- Reused structurally: established package conventions and utility patterns. No actor or effect frame from Delay Shot was copied into the new atlases.

No combat balance, HP, CTB slot, status rule, or engine state was changed. The preview emits one `damage` cue at 850 ms. The canonical action remains light damage at 0 MP, Delay 2, with the existing 0.95 ATK multiplier. The standalone preview does not apply that formula.

## Continuity and references

The current default branch, open action PRs, open Character Animation Review PRs, recent commits, existing party effects, and repository instructions were inspected before selection. The newest separate review work is PR #101 for a four-pixel Shio Shell hair-contour repair. This package does not change Shell, the review rotation, the corrections log, or any player sheet.

`miren_recovery_bridge_v01_spec.txt` remains a specification, not proof of a built bridge. Repository Halo Glance v02 supersedes the v01 source and mask proposal where applicable. The current animation-review rotation is continuity evidence only. Historical Spiral Cut references were not used as proof of current completion.

Fresh action-window stills were extracted from all five supplied FFRK clips. The first two informed compact preparation, directional motion, contact synchronization, and recovery. The remaining three informed the buildup, brief target-centered hold, controlled residue, and activation layering. No reference footage is committed. The result uses original Humming Crystal colors and choreography.

## Geometry and layer contract

Generated source sheets are 1774x887 RGBA, divided into four columns and two rows with proportional source-cell boundaries. Generated alpha is thresholded at 200 to remove haze, then made binary. Actor drawings are cropped, scaled to 74 native pixels tall, anchored to a fixed right-body contour at local x76, based at local y86, and given an invariant two-pixel sole strip at y84..85. Actor cells are 96x96 in a 384x192 atlas with pivot (48,86).

Effect drawings are cropped and uniformly scaled to fit a 90x90 native box, centered in 128x128 cells. The effect atlas is 512x256 with pivot (64,64). Both atlases use four columns, two rows, zero gutters, zero outer margin, binary alpha, source-over blending, nearest filtering, and exact 4x nearest-neighbor previews. The actor atlas uses 24 colors. The effect atlas uses 18 colors. Actual palettes, rectangles, bounds, states, and pivots are in `timeline.v01.json`.

The scene is 384x216 native and 1536x864 output. Origin is top-left, x increases right, y increases down, baseline is y180, and safe scene bounds are x8..375 and y8..207. Ren's fixed feet are (280,180). Target feet begin at (104,180). The muzzle is (250,138). Contact is (104,150). Ren faces left.

Compositing order:

1. Opaque 384x216 background, nearest filtering, 4x output.
2. Rear light at 768x432, continuous alpha, source-over, linear filtering, 2x output.
3. Target, actor, shot, contact, and ring pixels at 384x216, binary alpha, source-over, nearest filtering, 4x output.
4. Foreground activation light at 768x432, continuous alpha, screen blend, linear filtering, 2x output.

Pixel art is never blurred or cross-faded. The smooth light is separate, restrained, and never imported as part of either pixel atlas.

## Timeline and motion

The one-shot duration is 2800 ms at 60 fps. Actor exposures total 2800 ms. Effects run from 620 through 1800 ms. The projectile travels from muzzle to contact during 750..850 ms with smoothstep interpolation rounded to integer native pixels. Target recoil moves from x104 to x96 and y0 to y-2, holds briefly, then settles by 1480 ms. Ren never translates.

| Cell | Actor state | Start / hold ms | Effect state | Start / hold ms |
| --- | --- | --- | --- | --- |
| R1C1 | RQ01 ready | 0 / 300 | QF01 chamber glint | 620 / 60 |
| R1C2 | RQ02 draw | 300 / 180 | QF02 muzzle hook | 680 / 70 |
| R1C3 | RQ03 compressed aim | 480 / 140 | QF03 needle projectile | 750 / 100 |
| R1C4 | RQ04 snap-fire | 620 / 120 | QF04 contact spark | 850 / 100 |
| R2C1 | RQ05 recoil | 740 / 120 | QF05 contact fracture | 950 / 120 |
| R2C2 | RQ06 follow-through | 860 / 220 | QF06 broken tempo ring | 1070 / 220 |
| R2C3 | RQ07 lower | 1080 / 260 | QF07 ring collapse | 1290 / 260 |
| R2C4 | RQ08 settle | 1340 / 260 | QF08 last smoke hook | 1550 / 250 |

RQ01 repeats from 1600 through 2800 ms. Cues are `prepare` at 300, `muzzle` at 680, `damage` once at 850, `effect_clear` at 1800, and `action_complete` at 2800. Replay resets actors, effects, time, and cue history. Seeking changes presentation state without dispatching cues. The terminal frame hides all effects, restores the target, and matches the initial pixels.

## Outputs and reproduction

`source/` contains both untouched generated RGBA sheets and the exact creation prompts. Native atlases have exact 4x companions. The two ORA files are real layered OpenRaster sources with editable highlight, color/midtone, and ink/cavity value partitions. They are not semantic costume rigs. The labeled review sheet keeps labels outside import cells.

The self-contained HTML includes replay, pause, normal and half speed, seeking, light and dark backgrounds, and cue history. It does not auto-loop. Gameplay is one-shot. The APNG and GIF are looping review derivatives. The 1536x864 MP4 is 60 fps and 168 frames. The GIF is a quantized 768x432 viewing derivative and is not palette authority.

Run from this directory with Python 3, Pillow, NumPy, Node, `@napi-rs/canvas`, ffmpeg, and ffprobe:

```sh
python build.py
node test.cjs
node check-render.cjs
node export.cjs /absolute/path/to/frames
python encode.py /absolute/path/to/frames
python validate.py /absolute/path/to/frames
```

## Validation and limitations

Validation reopens both atlases and ORA files, verifies dimensions, eight unique drawings per atlas, row-major rectangles, pivots, bounds, palettes, binary alpha, sole registration, exact 4x replication, ORA recomposition, 2800 ms timeline totals, one gameplay cue, replay reset, seek behavior, half-speed logic, terminal cleanup, 281 sampled rendered states, safe bounds, APNG/GIF timing, 168 MP4 frames, 60 fps, and final-frame decoding.

Sampled anticipation, contact, residue, and recovery stills were inspected on dark and light backgrounds. No clipping or registration defect was found, so the separate corrections log was not modified. A usable local graphical browser or player was unavailable. Continuous normal and half-speed playback and live HTML controls remain unverified. The package is therefore a draft, not a claim of smoothness, artistic approval, production approval, or engine integration. Ren's face, hat, coat volume, pistol handedness, and the tempo-ring symbolism still need an artist's continuous-playback review.
