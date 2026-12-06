# Kuro: Darkra v01

New 4.6-second standalone battle action, built 2026-12-02. **Incomplete visual-review draft.** Darkra is Kuro's established heavy single-enemy magic spell in `docs/design-doc.md`. No equivalent Darkra package or PR was found when selecting this action. This fills that spell's missing visual rather than changing combat balance.

Open [the self-contained player](kuro-darkra.v01.html), or view [MP4](kuro-darkra.v01.mp4), [lossless APNG](kuro-darkra.v01.apng) or [GIF](kuro-darkra.v01.gif). The HTML works offline after downloading. GitHub displays HTML source, so download it to play.

## What is new

Eight newly generated black-glass effect drawings, cleaned to a shared 16-color native palette and registered on the same center: seed, unfolding petals, open flower, closing cage, compressed point, fracture, hooked fragments and ash. No previous spell's effect art is included. Runtime choreography adds controlled native-grid rotation/scale, a 200 ms compression hold, a single target recoil and ordered ash dissolution. Separate smooth light supports the raster shapes. There is no camera shake.

Twelve corrected Kuro casting drawings are reused unchanged from [review PR #72](https://github.com/dann3wman/JRPG-Ito/pull/72), commit `3f2cd85128ddac476c92a3eda163f5826850f655`. The archived copy in [Doom PR #73](https://github.com/dann3wman/JRPG-Ito/pull/73), commit `bc5d5176f63b3e36788db7e7f94652e49457d20d`, is byte-identical to the corrected atlas: SHA-256 `3751321928133f775b73d5aa8974dbc4710bbce0cc198355345c3c137eba17b2`. PR #72's KR04 fringe-pixel repair is preserved. These are standalone casting poses, not the 54-frame party standard. The reused 64x64 training target is secondary context and explicitly labelled as a placeholder outside import art. Renderer/export infrastructure is adapted from PR #73, while this spell's effects, transforms, timing, contact and cleanup are new.

## Import and rendering contract

| Layer | Authored/native size | Alpha and blend | Filter and preview |
| --- | --- | --- | --- |
| Kuro atlas | 384x288, 4x3 cells of 96x96 | Binary, source-over | Nearest, exact 4x |
| Darkra atlas | 512x256, 4x2 cells of 128x128 | Binary, 16 colors, source-over | Nearest, exact 4x |
| Pixel scene | 384x216 | Binary foreground over opaque background | Nearest, exact 1536x864 |
| Rear violet light | 768x432 | Continuous, source-over | Linear, 2x to output |
| Activation light | 768x432 | Continuous, screen | Linear, 2x to output |

All coordinates use top-left origin. No atlas gutters or outer margins; each cell has at least 8 transparent pixels of safe inset. Actor pivot (48,86), feet (302,180), left-facing; effects pivot (64,64) at target-relative (tx,140); target pivot (32,57), feet initially (104,180). Scene safe bounds inclusive (8,8) to (375,207). The target moves to (98,182) at 2500 ms and eases home by 2900 ms. Effect cells are drawn behind the target for seed/unfold/open, then above it for closing/point/fracture/residue. Actor is above the opening effect. Light is separate from the crisp pixel buffer; UI labels are not import art.

The original generated sheet is preserved in `source/darkra-glass.generated.png`. `build.py` thresholds its real alpha at 180, slices the regular 4x2 grid, reduces each full cell to 96x96 with nearest sampling, places it at (16,16) in a 128 cell and quantizes all cells jointly without dithering. It does not normalize each shape's bounding box, so the seed and residue remain smaller than the flower. Generated stepped shading is retained, with a dark silhouette rather than imposing universal outlined light.

`timeline.v01.json` is authoritative for rectangles, order, frame holds, anchors, transforms, palettes, layer rules and cues. Twelve unique actor drawings have thirteen exposures, including reused ready at the end. Eight unique effect drawings run once. Runtime rotation/scale are integer-grid inverse nearest samples, not extra drawings or interpolated poses. Ash falls four pixels and dissolves through a fixed Bayer mask.

| Window (ms) | Beat |
| --- | --- |
| 0-900 | Breath, elbow rise, palm preparation |
| 900-1400 | Seed and unfolding petals |
| 1400-1800 | Open flower grows around the target |
| 1800-2200 | Cage turns and closes |
| 2200-2400 | Compressed ivory point held |
| 2400-2600 | Glass fracture and one contact cue |
| 2600-3400 | Hooked fragments, ash, recoil settling |
| 3400-4600 | Ready hold; every effect and light hidden |

Gameplay is one-shot. HTML has no auto-loop; Replay resets actors, effects and cue history. Pause, normal/half speed, background selection and seeking are implemented. Seeking never dispatches events and consumes crossed cue arms until replay. Cues are visual only: cast 900, darkra_contact 2400, effect_clear 3400, action_complete 4600 ms. No HP, status, balance or engine code changes. APNG plays once; GIF has one repeat after its initial pass. MP4 does not loop itself.

## Editable outputs and reproduction

Two real layered OpenRaster files contain separate highlights, midtones and ink/cavity pixels, not duplicate flattened layers. They recompose exactly to their native atlases. These are editable value partitions, not semantic limb rigs. Aseprite format was not produced. Source PNG, creation prompt, Python build/encode/validate scripts and shared JavaScript renderer/player are included. No source footage or redundant archive is committed.

Dependencies: Python 3 with Pillow and NumPy, Node with `@napi-rs/canvas`, ffmpeg/ffprobe. From this directory:

```sh
python build.py
node test.cjs
node check-render.cjs
node export.cjs /tmp/darkra-frames
python encode.py /tmp/darkra-frames
python validate.py /tmp/darkra-frames
```

At browser 100% zoom the player keeps a fixed 1536x864 canvas with scrolling on narrower windows. Code inspection caught and corrected inherited noninteger responsive scaling; this was not a playback finding.

Set NODE_PATH to your installed module directory if necessary. Run export to completion before encoding. The 276 render frames are temporary and need not be committed. `review.v01.4x.png` labels every cell outside import rectangles with rasterized bitmap labels. `scene.pixel-4x.v01.png` is the exact pixel-only 4x authority. Composited movies also contain separately rendered smooth light and UI labels. GIF is a palette-reduced 2x convenience derivative, not an import or palette authority.

## Verification and remaining work

The repository check passed. Its pre-existing Quick Song and Delay drift warnings remain documented in docs/implementation-status.md (open questions 2 and 3); unrelated rig art-review warnings remain unchanged. An initial check ran before validation.v01.json existed and reported that missing link, then passed after the actual validation output was created.

Actual results are in [validation.v01.json](validation.v01.json), [runtime-validation.json](runtime-validation.json), [render-validation.json](render-validation.json), and [repository-check.txt](repository-check.txt). Checks reopen ORA layers, inspect native dimensions/rectangles/alpha/palette/safe bounds/fixed boot pixels, prove exact 4x replication, decode all APNG render slots for pixel equality and duration, and fully decode MP4. Playback logic checks include one contact, no seek events, pause, half-speed time advancement, replay reset and terminal cleanup. Safe-bound sampling covers every 10 ms. Initial and final rendered states match exactly.

Light/dark stills, the atlas and contact samples were inspected. No continuous normal/half-speed visual review was completed: cloud browser navigation to the local player returned ERR_CONNECTION_REFUSED, and attempted failed-page inspection was denied by browser URL policy. Native computer APIs are disabled. No bypass or alternate browser route was used. Controls are logic-tested but not live-browser verified. Therefore no post-playback visual corrections or smoothness claim is made. Artistic approval, engine integration/testing and inherited casting head/hand consistency remain pending. Exporting and dimensional checks do not resolve those limitations.

## Continuity

Built from default `ccr-d8829a5a-ays4x1` at `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91`, on `battle-animation/2026-12-02-kuro-darkra`. Open asset/review PRs through #75 were inspected. [PR #75](https://github.com/dann3wman/JRPG-Ito/pull/75)'s actual Miren review files report no asset edits and an unresolved 3300 ms recovery snap; no part of that task is changed here. Current review-log version 30 was read, including the Dec 1 entry. Miren recovery-bridge v01 and Natsu Halo Glance v01 remain continuity specs, not implementation evidence. Repository Halo Glance v02 supersedes the older source/mask choices. Historical Spiral Cut is not reused.

All five supplied reference clips were locally available. Their action-window contact samples were inspected this run; this is not fresh continuous footage review. Most relevant precedent is the 20150123_OIw2mFut1No area establish/hold/converge rhythm (8-11 s), plus 20150323_9h9tSnldEE8's target-centered overlapping apparition/impact layers (12-17 s). The other clips support sweep scale, contact synchronization and layered recovery. Their supplied windows include context and are not copied as this action's duration. Menu/charging time is excluded from our authored 4600 ms. Canon Darkra and existing Kuro identity are confirmed; the black-glass visual interpretation is proposed and awaits artistic approval.

Status: reference available, specified, generated/built, exported and technically checked. **Not artistically approved; not engine-tested.** Publication is a draft branch/PR, not a merge.
