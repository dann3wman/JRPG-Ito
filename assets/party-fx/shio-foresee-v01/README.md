# Shio: Foresee v01

One new 4.2-second, one-shot defensive battle action. Shio opens the eye in her palm, aligns the eyes in her hood, catches a black-violet Lost Turn inside a lidless clock omen, tears it out, and returns to guard. The minimal battle response removes the marked turn-order knot when the `lost_turn_removed` cue fires. The preview does not mutate combat rules.

## Play and inspect

- [Self-contained player](shio-foresee.v01.html): Replay, pause, normal/half speed, seek, dark/light background. No auto-loop. Replay resets Shio, omen, turn response and cue history. Seeking emits no events.
- [MP4](shio-foresee.v01.mp4), [APNG](shio-foresee.v01.apng), [GIF](shio-foresee.v01.gif), [4x review sheet](review.v01.4x.png).
- [Timeline/import metadata](timeline.v01.json), [validation](validation.v01.json), [implementation brief](../../../docs/sprite-requests/shio-foresee-action-2026-12-15.md).

## New and reused work

New: eight generated Shio drawings, eight generated omen drawings, the turn-order response, authored timing, renderer, playback controls, smooth light, atlases, ORA sources and rendered exports. Original generation sheets and copy-ready prompts are in `source/`.

Reused: the established Shio portrait and static sprite were identity references only. The offline-player/export framework derives from the existing Shio Shell package, but Foresee has new pixels, choreography, effect semantics, cue names and scene placement. No existing action frame is copied into either atlas. The neutral battlefield is review context, not import art. There is no placeholder actor.

## Geometry and rendering

| Layer | Layout | Native/authored size | Cell | Alpha and blend | Filter and preview |
|---|---:|---:|---:|---|---|
| Shio actor | 4x2 | 384x192 | 96x96 | binary, source-over | nearest, exact 4x |
| Omen | 4x2 | 512x256 | 128x128 | binary, source-over | nearest, exact 4x |
| Battle pixel composite | scene | 384x216 | n/a | opaque plus binary pixel layers | nearest, exact 4x to 1536x864 |
| Omen light | scene | 768x432 | n/a | continuous, rear source-over and front screen | linear, 2x to output |

Origin is top-left. Scene baseline is y180. Shio feet are at (278,180), facing screen-left, pivot (48,86). Omen pivot is (164,108), local pivot (64,64). Safe scene bounds are x8..375 and y8..207. Atlases have zero gutters and margins. Actor and effect cells use row-major order. Exact frame rectangles, occupied bounds, palettes and labels SS01..SS08 and SM01..SM08 are in the timeline JSON.

Generated sheets were 1774x887, so the builder derives rounded 4x2 slot boundaries rather than assuming divisible dimensions. Every actor slot receives the same 84x90 nearest-neighbor transform and is placed in a 96x96 cell. Only a narrow lower-foot centroid is aligned. Every omen slot receives the same 114x128 transform and is placed in a 128x128 cell. Alpha is thresholded to 0/255, then sheet-wide palettes are reduced to 24 actor colours and 16 effect colours. No per-pose zoom, blur, random jitter, camera shake, rotation or runtime scale is used.

## Timeline and events

Preparation 0..900 ms, omen buildup 900..1800, catch 1800..2100, activation/response 2100..2600, residue 2600..3400, recovery 3400..4200. Eight actor drawings use authored holds and controlled return exposures. Eight omen drawings run once from 900 through 3400 ms. Runtime transforms only change the smooth light envelope and the review-context turn token.

Five cues fire once: `cast` 900, `foresee_armed` 1800, `lost_turn_removed` 2100, `effect_clear` 3400, `action_complete` 4200. Gameplay should consume `lost_turn_removed` once. The preview does not seek-dispatch cues and does not implement MP cost, delay, turn-order mutation, damage, healing or status duration.

At 4200 ms the omen and smooth light are hidden, Shio is back in SS01, and the review-context Lost Turn remains visibly removed. Gameplay playback is one shot. APNG is one play. The GIF includes a viewing repeat extension and is not the palette authority.

## Editable and reproducible source

`shio-foresee.v01.ora` and `foresee-omen.v01.ora` are real OpenRaster archives with disjoint highlight, midtone and ink/cavity layers that recompose exactly. They are value-separated paint layers, not an anatomical rig. Aseprite source is not supplied. `build.py`, `render.js`, `export.cjs`, `encode.py`, `test.cjs`, `check-render.cjs` and `validate.py` reproduce and check the package.

```sh
python3 build.py
node test.cjs
node export.cjs /tmp/shio-foresee-frames
python3 encode.py /tmp/shio-foresee-frames
python3 validate.py /tmp/shio-foresee-frames
node check-render.cjs
```

## Status

Reference available: yes. Specified: yes. Generated/built: yes. Exported: yes. Technically checked: yes. Live browser review: complete at normal and half speed on dark teal and pale stone backgrounds. Pause, replay reset and clean seek were also exercised. No accidental jitter, pose pop, clipping or effect-anchor drift was observed, so no post-playback art correction was needed. Artistically approved: no. Engine-tested: no. This is a standalone import-ready study, not production approval. The separate Character Animation Review history and open Shio Shell review are untouched.
