# Natsu: Cura v01

December6,2026. One new4600ms standalone battle action, incomplete visual-review draft. [Self-contained player](natsu-cura.v01.html), [MP4](natsu-cura.v01.mp4), [APNG](natsu-cura.v01.apng), [GIF](natsu-cura.v01.gif). Download HTML and open locally. Replay/pause, normal/half speed, seeking and light/dark backgrounds included. No auto-loop. Replay resets actors/effects/cue history; seek dispatches no events and consumes passed cues. APNG plays once, GIF requests one repeat, gameplay contract is one-shot ending ready.

## Purpose and actual contribution
Cura is canon White magic, rank3, healing one ally about twice Cure. No equivalent Cura package, branch or PR was found. This supplies its own spectral-hand choreography rather than re-exporting Cure, Regen or Arise. No HP calculation, damage, status rules or balance changes. Exactly one visual healing cue.

Eight NEW generated raster drawings: curled fingers, unfolding palms, cradling hands, enclosure, pearl contact, release, ribbons, residue. Reused unchanged: Natsu's eight casting cells corrected in PR81, and Kuro's ready cell preserved in PR82 from the PR72 corrected source. Utility code derives from PR82; no previous spell effect art reused. Both actors are actual project art, with retained draft limitations. Flat floor and shadows are secondary context, not import art.

Prayer builds into two spectral hands around Kuro. The hands expand, hold and gently compress around an ivory pearl, then open into broad silk ribbons. Kuro gives one restrained breath lift and settles. Natsu's existing hand gesture, hair/robe follow-through and recovery accompany the new effect. Runtime translation, scale, restrained rotation and fixed Bayer dissolution support the drawn art; no camera shake.

## Exact import and rendering contract
[Timeline JSON](timeline.v01.json) records every rectangle, palette, anchor, exposure, cue and transform. Top-left origin, x right/y down. Natsu atlas384x192,4columns2rows,96square cells, pivot48,87, last sole row86. Kuro context96square, pivot48,86. Effects512x256,4columns2rows,128square cells, pivot64,64. Zero gutters/margins. Cell safety inset8. Natsu feet302,180, Kuro feet104,180, effects centre104,140. Facing left; integer positions.

Native pixel scene384x216 ->1536x864 exactly4x nearest-neighbour. Natsu24 colours unchanged; effects16 opaque colours plus transparency, binary alpha and source-over. Generated source is alpha-thresholded220 then proportional full cells reduced to96square and placed at16,16 in128square cells; sheet-wide palette mapping without dithering. No automatic per-frame crop/recentring. Pixel transforms inverse-sample on native grid. Review552x664 ->2208x2656, bitmap labels outside import cells; empty third actor row reserved.

Layers: opaque background; separate768x432 continuous-alpha ivory-rose light, linear2x source-over; native shadows, rear hands, Kuro, Natsu, foreground contact/ribbons, nearest4x; brief screen-composited light accent. Separate pixel/light activation PNGs are included; animated light is reproducible in render.js. Smooth light is excluded from exact4x pixel tests.

Actor holds300,200,600,900,400,400,500,1300ms across8 exposures (ready and settle have identical pixels). Effects begin800ms, hold300,350,450,500,200,300,400,400ms and clear3700ms. Cues: cast800, cura_activation2400, effect_clear3700, action_complete4600. Each fires once in forward playback. Recipient rises1px between2400 and2650 and settles by3150. Terminal effects/light hidden; actors ready.

## Editing and reproduction
Original PNG and complete prompt in source/. Native/4x atlases, labelled review, timeline, build/renderer/export/validation code included. Real OpenRaster atlases have three disjoint value layers: Highlights, Midtones, Ink/cavities. These editable raster partitions recompose exactly; they are not semantic limb rigs or original image-generation layers. Aseprite is not produced; ORA is the explicit alternative.

Requires Python3/Pillow/NumPy, Node with @napi-rs/canvas, FFmpeg. Run from this folder in order, waiting for each to finish:

```sh
python build.py
node test.cjs
node check-render.cjs
node export.cjs /tmp/cura-frames
python encode.py /tmp/cura-frames
python validate.py /tmp/cura-frames
```

Set NODE_PATH to the installed module directory if needed. Player and movie share render.js. MP4/APNG1536x864,276slots at60fps,4600ms. APNG lossless scene pixels. GIF768x432128-colour derivative uses20/10/20ms delays, not import palette or exact4x authority.

## Checks and limits
[Actual validation](validation.v01.json), [runtime](runtime-validation.json), [bounds](render-validation.json), [repository checks](repository-check.txt). Checks reopen atlases/ORA, verify rectangles/order/bounds/pivots/palettes/binary alpha, preserved Natsu pixels/boot patches, exact4x; compare every decoded APNG slot with renderer pixels, decode GIF duration and complete MP4; test reset/seek/pause/half-speed and once-only cues. Layer bounds sampled461 times. These are technical checks, not live player interaction.

Source haze removed and the inherited ground pivot replaced with a torso-centred pivot before export. Enlarged cells and light/dark scene samples inspected. No post-playback revision is claimed. Continuous normal/half-speed visual review is unavailable: native player APIs disabled, prior cloud-local route refused and policy-denied, not retried or bypassed. Head/hair drift in reused Natsu, spectral finger anatomy and shape-to-shape transitions require live artistic review. No engine import/test, production pass or artistic approval.

| Reference available | Specified | Generated/built | Exported | Technically checked | Artistically approved | Engine-tested |
| --- | --- | --- | --- | --- | --- | --- |
| Yes | Yes |8 new effect drawings and sequence|Yes|See reports|No|No|
