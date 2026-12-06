# Natsu: Arise v01

December 5, 2026. One NEW 4.6-second battle-action draft. [Play locally](natsu-arise.v01.html), [MP4](natsu-arise.v01.mp4), [APNG](natsu-arise.v01.apng), [GIF](natsu-arise.v01.gif). Download HTML and open it: all art and code are embedded. Replay, pause, normal/half speed, seek and light/dark backgrounds included. No auto-loop. Replay resets the ally to prone and clears cues. Seek dispatches no events. APNG plays once; GIF requests one repeat; gameplay is one-shot with revived ally held.

## New work and purpose
Arise is established White magic: revive one KO ally at full HP. No equivalent action package, branch or PR was found. This standalone demonstration changes no HP, status, combat balance or turn rules. New raster art: four Kuro recovery poses plus eight shroud/wing/cocoon/feather drawings. Reused: eight unchanged Natsu casting cells from PR81, preserving boot patches and prior halo rims. Kuro's existing PR72 ready cell, preserved in PR82, supplied identity reference only; all four recipient drawings are new. Preview floor/shadows are secondary context; no placeholder actors. Infrastructure derives from PR82 but no Regen effects are reused.

Preparation and prayer lead to a shroud unwrapping, mourning wings rising, a held arch, cocoon activation, ally pushing up and kneeling, opening wings, feather residue and recovery. Actor cells retain existing hair/robe follow-through. Recipient movement is newly drawn, not a rotated standing cutout.

## Exact geometry, layers and timing
[Timeline JSON](timeline.v01.json) is the machine-readable import contract. Top-left origin. Natsu384x192,4x2 cells96square; recipient384x96,4x1 cells96square; effects512x256,4x2 cells128square. Zero gutters/margins. Actor pivots48,87, last occupied baseline86; effect pivot64,106. World actor302,180; ally/effect104,180. Facing left. Safe inset8 pixels. Review552x664 becomes2208x2656, labels outside cells in bitmap font.

Pixel scene384x216 ->1536x864 exactly4x nearest-neighbour. Natsu24 colours preserved; new ally24 and effects16 colours, all binary alpha/source-over. Generated3-row source is cleaned at alpha220, proportional cells reduced to80square for recipient and96square for effects, then registered to baseline87/root106; no contour randomisation. Shared palettes avoid per-frame colour changes. Pixel transforms are inverse-sampled on native grid with nearest selection. A separate768x432 continuous-alpha ivory light canvas is linearly enlarged2x. Compositing: background, rear light source-over, shadows/rear wings, ally, Natsu, foreground cocoon/feathers, screen light accent. Separate light/pixel activation PNGs and renderer code preserve the distinction.

Natsu holds300,200,600,900,400,400,500,1300ms across8 exposures. Ally: prone2400, push-up350, kneel400, stand1450ms. Effects start900ms;8 holds250,350,400,500,250,250,250,450ms, clear3600. Visual cues: cast900, arise_activation2400, effect_clear3600, action_complete4600. No gameplay dispatch. Final Natsu ready, ally standing, all transient effects hidden. Initial and final scene pixels intentionally differ because the ally revives.

## Editing and reproduction
Original generated PNG and full prompt are under source/. Three genuine OpenRaster atlases contain non-overlapping Highlights, Midtones and Ink/cavities layers; these are editable value partitions, not semantic rig parts. Recomposition exactly matches native pixels. Aseprite is not produced; ORA plus PNG and code are the editable alternative.

Requires Python3/Pillow/NumPy, Node with @napi-rs/canvas, FFmpeg. From this folder run in order:

```sh
python build.py
node test.cjs
node check-render.cjs
node export.cjs /tmp/arise-frames
python encode.py /tmp/arise-frames
python validate.py /tmp/arise-frames
```

Set NODE_PATH to your module installation if required. All movie/player renderers share render.js. MP4/APNG1536x864,276 render slots at60fps,4600ms; APNG lossless scene pixels. GIF768x432128-colour viewing derivative,20/10/20ms pattern, not import art or exact4x authority.

## Evidence and remaining limitations
[Validation](validation.v01.json), [runtime](runtime-validation.json), [layer bounds](render-validation.json), [repository checks](repository-check.txt). Checks cover rectangles, bounds, palette/alpha, anchors, Natsu source identity/boot preservation, exact4x, ORA reopening/recomposition, cue/reset/seek/pause/half-speed logic, all APNG slots compared against rendered pixels, GIF duration and full MP4 decode. Layer bounds sampled461 times. Light/dark assembled stills and enlarged cells inspected.

Generated haze was removed and ground/root anchors registered before export. These are pre-playback corrections, not corrections after live review. Natsu's retained head/hair variation, new Kuro pose-to-pose proportions and wing transitions still need continuous visual inspection. No live normal/half-speed playback was inspected: native player unavailable; previously denied cloud-local route not retried or bypassed. No engine import/test, artistic approval or production pass. Technical decoding is not visual motion approval. Keep draft.

| Reference available | Specified | Generated/built | Exported | Technically checked | Artistically approved | Engine-tested |
| --- | --- | --- | --- | --- | --- | --- |
| Yes | Yes | 12 new drawings and sequence | Yes | See actual reports | No | No |
