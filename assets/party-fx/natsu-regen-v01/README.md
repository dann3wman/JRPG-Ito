# Natsu: Regen v01

Built December 4, 2026, America/New_York. **Incomplete visual-review draft**, one new 4.6-second action, standalone and not installed in the battle engine.

Open [the self-contained player](natsu-regen.v01.html), or download [MP4](natsu-regen.v01.mp4), [lossless APNG](natsu-regen.v01.apng) or [GIF](natsu-regen.v01.gif). Player includes replay, pause, normal/half speed, seek and pale/dark backgrounds. It starts paused and does not auto-loop. Replay resets time, actors, effects, armed cues and cue history. Seeking dispatches nothing and consumes passed cues. APNG plays once; GIF's loop=1 is one repeat after the first play. Gameplay contract is one-shot only, ending in ready with effects hidden.

## Purpose and new contribution
Regen is an existing White spell, but no equivalent Regen action file, branch or PR was found. Its canon effect is one ally healing 5% max HP at the start of their next five turns. This package depicts application only. It does not show an immediate heal or dispatch status, HP, damage or turn events. The existing delayed-healing rule is unchanged.

Eight newly generated raster drawings form an ivory and verdigris living lantern: seed, split seed, open ribs, closed ribs, renewal bud, rising fronds, husks, residue. These are substantial new effect shapes, not renamed Cure art. Runtime scaling, restrained rotation, integer-grid drift, fixed Bayer dissolution and separate light support those drawings. No camera shake. Natsu prays, charges, opens her hands, follows through and settles; Kuro responds with a one-pixel breath lift and settles. That restrained recipient movement is preview choreography, not a new Kuro action.

Reused unchanged: all eight Natsu casting cells from [review PR81](https://github.com/dann3wman/JRPG-Ito/pull/81), including its 304-pixel boot repair and earlier protected halo-rim correction. No Halo Glance facial edits are made. Kuro's ready cell is cropped unchanged from the corrected PR72 sheet preserved in [PR76](https://github.com/dann3wman/JRPG-Ito/pull/76). Both actors retain their existing draft-art limitations. There are no placeholder actors. The flat floor and shadows are secondary preview context. Renderer/export/player infrastructure derives from Darkra v01; no Darkra effect drawing or attack choreography is reused.

## Import geometry and rendering
Top-left origin, x right and y down. Natsu atlas 384x192, four columns/two rows of 96x96, eight cells, pivot (48,87), last sole row86. Scene feet (302,180), facing left. Kuro context 96x96, pivot (48,86), feet (104,180), same native scale. Effect atlas 512x256, four columns/two rows of 128x128, eight cells, pivot (64,106), root (104,180). Zero gutters and outer margins. Import cells contain no labels. Bounds and rectangles are individually recorded in [timeline JSON](timeline.v01.json), with eight-pixel cell/scene safety margins.

Pixel scene 384x216, output1536x864 at exactly4x nearest-neighbour. Natsu retains24 opaque colours; effects use16 plus transparency. All pixel-layer alpha is binary, source-over blend, integer placement. Actor source pixels are not quantised again. Effects use shared-palette mapping without dithering, alpha threshold180, full proportional cells reduced to96x96 inside128 cells, and measured root registration. Generated high-resolution source remains available alongside reproducible cleanup code.

Layer order: opaque native background; separate 768x432 continuous-alpha verdigris light with linear2x source-over; native shadows, rear lantern, ally, Natsu and foreground renewal fronds in that order, nearest4x; brief screen-blended reuse of the light at activation. The light is authored independently and is not part of the exact4x pixel check. [Pixel layer sample](layer.pixel.activation.v01.png) and [light layer sample](layer.light.activation.v01.png) remain separate; animated light is reproduced by render.js. No universal six-colour or outlined-glow constraint is applied.

## Timing and events
Actor exposures: ready300, anticipation200, prayer600, charge900, release400, follow-through400, recovery500, settle1300 ms. Total4600 ms, eight distinct source cells (ready and settle have identical pixels).

Effect starts900 ms. Holds250,350,400,500,250,250,250,450 ms across eight distinct drawings, ending3600 ms. Cue times: cast900, regen_activation2400, effect_clear3600, action_complete4600. Each occurs once during forward play; these are diagnostic visual cues only. The closed lantern holds500 ms before opening. Growth uses small eased scale changes around the root; after activation the detached fronds rise and rotate gently before residue dissolves. No loop, extra heal ticks or repeated contact bursts.

## Sources, editing and reproduction
[Implementation brief](../../../docs/sprite-requests/natsu-regen-action-2026-12-04.md) contains the full generation prompt and continuity references. [Source provenance](source-provenance.v01.json) pins hashes and commits. [Native effects](regen-lantern.v01.png), [Natsu](natsu-cast.v01.png), [review sheet](review.v01.4x.png), timeline and source files are included. Review labels are bitmap-rendered outside the cells. Review native552x664, output2208x2656; the reserved empty third actor row is deliberate.

Real layered OpenRaster files separate non-overlapping Highlights, Midtones, and Ink/cavities into editable raster layers. They are value partitions, not a semantic limb rig or original generation layers. Reopening and compositing them must exactly reconstruct the atlas. Aseprite format is **not produced**; OpenRaster plus original PNG, Python build and JavaScript renderer are the editable alternative.

Requires Python3, Pillow, NumPy, Node, @napi-rs/canvas and FFmpeg. From this directory:

```sh
python build.py
node test.cjs
node check-render.cjs
node export.cjs /tmp/natsu-regen-frames
python encode.py /tmp/natsu-regen-frames
python validate.py /tmp/natsu-regen-frames
```

Set NODE_PATH to the installed Node module directory if needed. Wait for export completion before encoding. Movie exports use the same render.js as the player, 276 slots at60fps. MP4 is opaque compressed viewing output. APNG is lossless RGBA of the composited scene. GIF is a 768x432,128-colour viewing derivative with20/10/20 ms delays preserving4600 ms total; it is not an import palette authority or exact4x artifact.

## Actual validation and limitations
See [validation](validation.v01.json), [runtime checks](runtime-validation.json), [render bounds](render-validation.json) and [repository checks](repository-check.txt). Checks reopen native atlases and ORA layers, validate rectangles/order, palette/alpha, repaired boot patches, source identity, bounds, anchors, exact4x replication, duration/cues/reset/seek/cleanup; decode every APNG slot against actual rendered pixels and decode GIF/MP4 timing. Render bounds are sampled every10 ms on pixel and light layers. Control tests exercise real playback logic, not a live browser.

New source initially placed differently-sized drawings at varying cell heights. Before export, root-bearing drawings1–7 were registered so their last occupied row is105 with pivot106; this avoids a floating or walking root. Alpha haze was removed and shared-palette mapping keeps the native art crisp. Enlarged effect cells and light/dark assembled stills were inspected. These are pre-playback corrections, not revisions after continuous visual review.

Continuous playback at normal and half speed was **not visually reviewed**. Native computer/player access is disabled. The earlier local-player cloud route failed connection and was denied by URL policy; that route was not retried or bypassed. Five reference clips are available and their action-window samples were inspected, but no fresh continuous rhythm comparison was possible. Frame decoding and simulation do not certify temporal quality. Head/hair volume variation and upper-boot transitions remain in the reused Natsu study; generated effect transitions and rotation need live review. Artistic approval, full smoothness review and engine integration remain unverified. Keep this PR draft.

| Reference available | Specified | Generated/built | Exported | Technically checked | Artistically approved | Engine-tested |
| --- | --- | --- | --- | --- | --- | --- |
| Yes | Yes | Yes, new effects and sequence | Yes | See validation | No | No |
