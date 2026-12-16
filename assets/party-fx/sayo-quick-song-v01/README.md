# Sayo: Quick Song v01

This is one new 4.2 second one-shot Tempo Support action. Sayo inhales, sings a widening cadence, pulls an ally's review token three slots sooner, then settles while the advanced token remains visible. The standalone scene dispatches visual cues only and changes no combat data.

## Art and assembly

- New art: twelve Sayo key drawings in `sayo-quick-song.v01.png` and eight cadence drawings in `quick-song-cadence.v01.png`. Generated originals remain in `source/`.
- Reused supporting art: `source/ally-context.reused.png` from Sayo Silence, rebuilt as binary-alpha `ally-context.png` and visibly labelled outside import cells. No reused actor or effect pixels appear in the new import atlases.
- Runtime choreography: deterministic leftward cadence translation, three light motes, one ally settle, and a 60-pixel token move representing three 20-pixel review slots.
- Pixel layers are 384x216 native, binary alpha, source-over, nearest filtered, and previewed at exactly 4x. Smooth light is separately authored at 768x432, continuous alpha, linear filtered, source-over then restrained screen composite.

## Import geometry

`sayo-quick-song.v01.png` is 384x288, 4 columns by 3 rows, 96x96 cells, no margin or gutter, pivot `(48,86)`. `quick-song-cadence.v01.png` is 512x256, 4 columns by 2 rows, 128x128 cells, no margin or gutter, pivot `(64,64)`. Both use top-left origin and an 8-pixel cell safety inset. The scene is 384x216 with baseline 180; Sayo stands at `(280,180)`, ally context at `(92,180)`, and cadence pivot starts at `(248,118)`.

## Playback and exports

Open `sayo-quick-song.v01.html` for Replay, Play/Pause, normal or half speed, seek, and light/dark backgrounds. Preview playback is manual and does not auto-loop. Gameplay policy is one-shot. Replay clears cue history and resets Sayo, ally, token and effect state. Seeking applies no cue or gameplay event.

Rendered downloads are MP4, APNG and GIF. Editable/reproducible source includes the two generated source PNGs, layered ORA files, build and renderer code, timeline JSON, player template and validation scripts. Aseprite source is not included; ORA is the layered alternative.

## Validation status

Dimensions, rectangles, order, pivots, safe bounds, palettes, binary alpha, exact 4x replication, ORA recomposition, 4.2 second timing, 252 decoded MP4 frames, APNG/GIF timing, cue count, three-slot terminal hold, replay reset, pause, seek and half-speed logic pass. Continuous browser review remains recorded separately in `validation.v01.json`. Generated/built: yes. Exported: yes. Technically checked: yes. Artistically approved: no. Engine-tested: no.

Rebuild in this directory with `python3 build.py`, `node test.cjs`, `node check-render.cjs`, `node export.cjs FRAME_DIRECTORY`, `python3 encode.py FRAME_DIRECTORY`, then `python3 validate.py FRAME_DIRECTORY`.
