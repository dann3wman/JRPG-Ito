# Tetsugi: Counter action v01

Implementation brief, December 9, 2026.

## Selection and purpose

Exactly one new action: Tetsugi activates Counter. It is useful now because Counter is an established but unbuilt command and the defining action for his Counter Bruiser role. Chakra already proves the stitched monk's identity, but it does not cover his defensive specialty. This build adds a complete preparation, ward buildup, activation, residue, and recovery sequence without changing balance.

The action arms the existing Counter-until-next-turn state at 1900 ms. Actual retaliatory strikes stay with the battle engine and are outside this standalone test. No target placeholder is required because Tetsugi is the defensive recipient.

## Evidence and continuity

- Default branch inspected at commit `98dd195aeba2c73e7c2726251a20ee7966f413a1`; open animation and review PRs were checked before selection.
- Current Character Animation Review work in PR #95 edits Kugai Protect. This package does not touch it.
- Miren recovery bridge v01 and Halo Glance v01 were reread. Halo Glance v02 remains the superseding source/mask brief. Neither specification is treated as implementation.
- The current Library review rotation was read as `animation-review-rotation.json`; its separate correction work is preserved.
- Tetsugi Chakra source and review sheet were inspected for identity only. No Chakra raster is reused.

Fresh sampled-frame inspection of the supplied clips:

| Reference | Sample | Applied principle |
| --- | ---: | --- |
| `20150430_3VYVy_-wuQ.mp4` | 11 s | Keep activation distinct from recovery |
| `20150522_vNXuejzstyQ.mp4` | 11 s | Give the pose a readable directional intent |
| `20150323_9h9tSnldEE8.mp4` | 14.5 s | Separate actor, ward, and light layers |
| `20150123_OIw2mFut1No.mp4` | 9.5 s | Establish the area before the bright activation |
| `20150123_0qY82e8qugk.mp4` | 14.25 s | Keep the actor readable beneath large light |

These are sampled windows, not fresh continuous playback. Menu time and reference colours were not copied.

## Scope and status

| Item | Reference available | Specified | Generated/built | Exported | Technically checked | Artistically approved | Engine-tested |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tetsugi Counter v01 | Yes | Yes | Yes, 16 new drawings | Yes | See package validation | No | No |

Confirmed choices: established Tetsugi identity, left-facing fixed-feet stance, exactly one Counter event, 4.0-second one-shot, no target placeholder, no combat mutation beyond the action cue.

The package includes cleaned generated sources, clean atlases, editable separated PNG layers, exact 4x lossless WebP previews, a labeled review sheet, timeline JSON, reproducible renderer, offline package player, MP4, and actual validation results.

## Geometry, drawings, and timing

Actor source is 1536x1024, sliced 4 by 2 into 384x512 source cells. Import atlas is 384x192 with eight 96x96 cells, zero gutters/margins, pivot (48,87), common lowest occupied row 85, scene anchor (236,180), facing left. Ward source is 1536x1024, also 4 by 2. Import atlas is 512x256 with eight 128x128 cells, pivot (64,64), scene pivot (236,137).

Actor drawings: low guard, heel sink, crossed arms, compact brace, receiving guard, open-palm apex, controlled release, ready recovery. Exposures are 300,250,300,450,500,550,350,300 ms, followed by a 1000 ms return to the first drawing.

Ward drawings: stitch spark, two hooks, four hooks, closed brace, stitched activation, broken-rib echo, persistent ring, residue. The ward begins at 700 ms with exposures 200,250,300,400,450,350,300,200 ms and hides at 3150 ms.

Cues: brace 850 ms, counter_armed 1900 ms, effect_clear 3150 ms, action_complete 4000 ms. Only counter_armed is a gameplay event. The gameplay sequence is one-shot and holds ready after completion. The HTML never auto-loops. The rendered MP4 is a 4000 ms, 60 fps viewing derivative.

## Rendering rules

Pixel layers are authored at 384x216, binary alpha, source-over blend, nearest filtering, and exact 4x output. Smooth ward light is authored separately at 768x432, continuous alpha, source-over plus a restrained screen glint, linear filtering, and 2x output. Compositing is background, rear light, rear ward half, actor, front ward half, activation glint, review-only caption. No actor translation, runtime scale, rotation, camera shake, or random offsets.

## Complete copy-ready creation prompt

```text
Create exactly one new playable battle action for FINAL FANTASY: THE HUMMING CRYSTAL: Tetsugi Counter v01. Preserve the established Tetsugi identity from the supplied Chakra reference: lean muscular young adult monk, close-shaved grey stitched scalp, stitched neck and chest, tan sleeveless gi, dark rope belt with rust-red ties, white wrapped fists, dark shoes, one pale collar feather. Use crisp hand-placed 16-bit pixel art, controlled dark gothic colours, one-native-pixel contours where appropriate, real transparency, and fixed native registration.

Draw exactly eight full-body actor keys on a transparent 1536x1024 4 by 2 contact sheet: low ready guard; heel-sink anticipation; arms crossed over the stitched chest; compact forearm brace; impact-receiving guard with the chest stitch taut; Counter apex with one fist chambered and one palm forward; controlled release; ready recovery. Face screen-left. Keep head size, body volume, costume details, scale, and planted foot placement coherent. Do not add effects, shadows, text, labels, grids, or cropped pixels.

Draw exactly eight standalone ward-effect keys on a second transparent 1536x1024 4 by 2 sheet: tiny rust stitch spark; two ivory feather hooks; four hooked feathers; closed oval bone-feather brace; bright activation oval with taut rust-red stitched X and ivory notches; recoil echo with a broken outer rib; thin persistent ward ring; three fading residue barbs and loose rust threads. No actor, robe, face, weapon, scenery, text, or baked glow. Use restrained bone-ivory, ash grey, near-black, and rust red.

Clean both sheets into binary-alpha shared-palette import atlases. Actor cells are 96x96 in a 384x192 atlas with pivot (48,87) and scene anchor (236,180). Ward cells are 128x128 in a 512x256 atlas with pivot (64,64) and scene pivot (236,137). Use top-left origin, zero gutters and margins. Export exact 4x nearest lossless WebP previews and real separated PNG art layers.

Assemble a 4000 ms, 60 fps, one-shot action. Actor exposures are TC01 300, TC02 250, TC03 300, TC04 450, TC05 500, TC06 550, TC07 350, TC08 300, then TC01 1000 ms. Begin the ward at 700 ms with CW01..CW08 durations 200,250,300,400,450,350,300,200 ms and hide it at 3150 ms. Emit brace at 850, counter_armed exactly once at 1900, effect_clear at 3150, and action_complete at 4000 ms. Only counter_armed is gameplay. Retaliation remains engine-owned.

Render pixel art at 384x216 with nearest filtering and exact 4x output. Keep smooth ward light separate at 768x432 with continuous alpha, linear filtering, source-over and restrained screen blend. Do not translate, scale, rotate, shake, or randomly offset the actor. Include a minimal floor scene, light/dark backgrounds, Replay, Pause, normal/half speed, seek, cue history, and no auto-loop. Replay resets all state and cue history; seeking emits no events.

Deliver cleaned generated sources and prompts, build/renderer code, native atlases, 4x previews, layered sources, labeled review, machine-readable timeline, offline HTML playback package, MP4, README, and actual validation JSON. Check dimensions, rectangles, pivots, bounds, palettes, alpha, exact 4x replication, 4000 ms total, one Counter event, effect cleanup, replay/seek/pause logic, and decoder timing. Keep artistic approval and engine testing separate from technical validation.
```

## Review limits

The generated sources, labeled keys, sampled reference windows, and assembled light/dark stills were inspected. Continuous normal/half-speed playback and live HTML interaction were not available in this workspace. The outputs are a real playable/exported draft, not production-approved art or engine integration.

APNG, GIF, OpenRaster, and raw 1536x1024 generator sheets are absent from the published branch because the authenticated GitHub publisher rejected blobs above its transfer limit. Cleaned native generated sources, separated editable PNG layers, exact 4x lossless WebP previews, and the 60 fps MP4 are published and validated instead.
