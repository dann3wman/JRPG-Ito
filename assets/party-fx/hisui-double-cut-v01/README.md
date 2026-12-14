# Hisui: Double Cut v01

New standalone 3.6-second battle action built 2026-12-14. Hisui lowers into anticipation, bursts toward the target, cuts on two opposite diagonals with one blade per contact, holds the crossed wound briefly, and returns to ready. The target recoils separately on both damage cues.

[Playable player](hisui-double-cut.v01.html) | [MP4](hisui-double-cut.v01.mp4) | [APNG](hisui-double-cut.v01.apng) | [GIF](hisui-double-cut.v01.gif) | [Timeline](timeline.v01.json) | [Validation](validation.v01.json) | [4x review](review.v01.4x.png)

## New and reused work

New: eight generated actor drawings, eight generated crossing-cut drawings, all cleaned native atlases, editable ORA value layers, runtime choreography, smooth trail/contact-light layer, two-contact target response, renderer, controls, and exports. Reused: the labelled 64x64 target context from `hisui-blood-strike-v01`. No actor or attack-effect drawing is reused.

Double Cut is useful now because it is Hisui's canonical basic skill and had no package or open animation PR, while Blood Strike and Water were already built. This package does not alter the two 0.75x gameplay hits, Delay 2, Stress, Bloom, or turn rules.

## Geometry, layers, and timing

Top-left origin. Actor faces left. Native scene 384x216, output 1536x864. Baseline y180, safe scene inset 8 pixels. Actor home pivot 48,87 at 280,180. Target feet 104,180. Actor atlas 384x192, 4 columns by 2 rows of 96x96 cells. Effect atlas 512x256, 4 columns by 2 rows of 128x128 cells. No gutters or margins. All frame rectangles, measured bounds, palettes, anchors, exposures, and motion keys are in `timeline.v01.json`.

Pixel composition order: opaque stage, target, actor, crossing cut. Pixel alpha is 0/255, blending source-over, filtering nearest, and preview scaling exactly 4x. Smooth composition: 768x432 rear trail and contact glow with continuous alpha, source-over or screen blend, linear filtering, and 2x authored scale before the 1536x864 output.

Duration 3600 ms, one-shot. Contacts and damage cues at 860 and 1540 ms. Effect hides at 2020 ms. Hisui returns home at 2800 ms and holds ready for 800 ms. Preview does not auto-loop; the APNG/GIF viewing derivatives repeat once where decoder semantics require it. Replay resets actor, target, effects, and cue history. Seeking applies no events.

## Source and reproduction

The generated source rasters and exact prompts are retained under `source/`. `build.py` performs proportional 4x2 slicing because the generator returned 1774x887 images, thresholds alpha, registers actor cells to baseline 87, uses one sheet-wide scale, maps shared 24/16-color palettes without dithering, and exports native PNG, exact 4x PNG, ORA, review sheet, and timeline JSON. It does not copy a fixed boot strip across the stepping poses.

Run from the repository root:

```sh
python3 assets/party-fx/hisui-double-cut-v01/build.py
node assets/party-fx/hisui-double-cut-v01/test.cjs
node assets/party-fx/hisui-double-cut-v01/export.cjs /tmp/hisui-double-cut-frames
node assets/party-fx/hisui-double-cut-v01/check-render.cjs
python3 assets/party-fx/hisui-double-cut-v01/encode.py /tmp/hisui-double-cut-frames
python3 assets/party-fx/hisui-double-cut-v01/validate.py /tmp/hisui-double-cut-frames
bash tools/check.sh
```

## Status and limitations

Built, exported, and technically checked. The ORAs reopen and recompose exactly, but they are value-partitioned raster layers rather than a semantic limb rig. The target is supporting placeholder context and is labelled only in the player, outside import art. Standalone browser playback has been reviewed at normal and half speed on light and dark backgrounds, with the exact result recorded in `validation.v01.json`. This package is not artistically approved and has not been imported into the battle engine.
