# Kuro: Darkga v01

New 4600 ms all-enemy battle-action study. **Incomplete visual-review draft**, not artistic or engine approval. [Playable offline HTML](kuro-darkga.v01.html), [MP4](kuro-darkga.v01.mp4), [APNG](kuro-darkga.v01.apng), [GIF](kuro-darkga.v01.gif).

Darkga is Kuro's established all-enemy spell (design-doc.md, Black Magic table), useful for the Lamp Hollow's three Wicks. A fresh all-state PR search found no Darkga animation package. This run creates one overhead hollow apparition and three synchronized target-centered pillars, with buildup, suspension, contact, target recoil, overlapping residue and cleanup. No combat rules, damage values or status logic change.

Eight NEW generated drawings: wisp, unfolding ribs, forming veil, open veil, pillar, flared impact, peeling ribbons and scraps. The source PNG and complete prompt are in source/. Twelve corrected Kuro casting drawings are reused unchanged from review PR72, via PR76 commit650fef368d36072976abf4b445cbd9534bba34d2. Actor SHA2563751321928133f775b73d5aa8974dbc4710bbce0cc198355345c3c137eba17b2. Renderer/export utilities derive from PR76; no Darkra flower art is reused. Three instances of the reused training target are secondary context, labelled outside usable art. Kuro is not a placeholder.

## Import contract

| Asset/layer | Geometry | Alpha/blend | Filtering/output |
| --- | --- | --- | --- |
| Kuro atlas | 384x288, 4x3 of96x96 | Binary,24 colors,source-over | Nearest,exact4x |
| Darkga atlas | 512x256,4x2 of128x128 | Binary,16 colors,source-over | Nearest,exact4x |
| Native pixel scene | 384x216 | Binary foreground over opaque context | Exact1536x864 nearest |
| Rear cold light | 768x432 | Continuous alpha,source-over | Linear2x |
| Contact accent | Same separate light buffer | Continuous alpha,screen | Linear2x |

Top-left origin; no gutters or margins, transparent safe inset at least8 pixels per cell. Actor feet(302,180), pivot(48,86), faces left. Target feet(60,180),(135,180),(210,180), target pivot(32,57). Canopy pivot(64,64), center moves from(135,90) to(135,72); pillar pivot(64,104), each target's x with ground y180. Safe scene rectangle inclusive(8,8)-(375,207). Canopy draws behind targets; pillars above targets; Kuro remains visible. Labels are UI context, not atlas content.

`timeline.v01.json` contains rectangles, per-frame bounds, palettes, holds, target motion and cues. Its motion.canopy_track and motion.pillar_track are the overlapping runtime tracks. effect_track is the eight-drawing exposure catalogue; its final four drawings are repeated simultaneously at three targets, not three new drawings. Actor has12 unique drawings,13 exposures. All actor feet are fixed; drawn hair/cloth changes supply secondary motion. The effect uses native-grid top-to-bottom reveal and fixed Bayer dissolution, not unrelated interpolated contours.

| Time ms | Authored beat |
| --- | --- |
| 0-900 | Kuro prepares and opens palm |
| 900-1900 | Wisp, ribs, rising apparition |
| 1900-2400 | Open veil suspended over enemy group |
| 2400-2550 | Three pillars descend together |
| 2550-2800 | Flared impact and one all-target contact cue; targets recoil four pixels left/two down, settle by3000 |
| 2600-3000 | Canopy dissolves while pillars remain |
| 2800-3200 | Pillars peel into ribbons, rise4pixels |
| 3200-3900 | Scraps dissolve; all light ends3400 |
| 3900-4600 | Clean ready hold |

Cues: cast900, darkga_contact2550, effect_clear3900, action_complete4600. Visual cues only. Gameplay one-shot; no HP or enemy selection code included. HTML does not loop; replay resets actor/effect/cue history, seek never dispatches events, pause and1x/0.5x controls are available, plus light/dark backgrounds. APNG plays once; GIF repeats once after initial pass; MP4 has no loop flag. Canvas is fixed1536x864 at browser100% zoom, with scrolling on smaller screens, preserving4x pixels.

## Sources and reproduction

`build.py` slices the generated4x2 source with proportional boundaries, thresholds real alpha at180, samples each full cell to96x96 nearest, places at(16,16) in128x128, and quantizes all effect drawings together without dithering. Small forms remain small. No per-cell bounding-box normalization. Native stepped shading is retained. Original generated high-resolution PNG is reference/source, not the import atlas.

Two real OpenRaster files partition highlights, midtones and ink/cavities into nonduplicated editable value layers. Reopened layers recompose exactly. They are not semantic limb rigs. **Aseprite source is not supplied.** Source code is the editable animation; smooth light remains a separate buffer, reproduced by render.js. Labeled review cells use bitmap text outside import bounds.

Dependencies: Python/Pillow/NumPy, Node/@napi-rs/canvas, ffmpeg/ffprobe. From package folder:

```sh
python build.py
node test.cjs
node check-render.cjs
node export.cjs /tmp/darkga-frames
python encode.py /tmp/darkga-frames
python validate.py /tmp/darkga-frames
```

Set NODE_PATH if needed. Export must finish before encode. Frames are temporary, not committed. [Actual validation](validation.v01.json), runtime-validation.json and render-validation.json check native geometry, anchors/soles, binary alpha/palette, safe bounds, exact4x, ORA layers, all276 decoded APNG slots/delays, MP4 decode, GIF duration and initial/final equality. [Repository checks](repository-check.txt) run tools/check.sh. Known Quick Song/Delay warnings are already recorded in docs/implementation-status.md, open questions2/3; unrelated rig advisories are preserved.

## Review status and continuity

Reference available: yes. Specified/generated/built/exported: yes. Technical checks: see actual reports. Artistically approved: no. Engine-tested/integrated: no. Live normal/half-speed playback and browser controls: unverified. Native computer APIs remain unavailable; the preceding local-preview attempt in this conversation was denied by browser policy after ERR_CONNECTION_REFUSED. No workaround or repeat access attempt was made in this run. Static atlas, light/dark stages and contact samples were inspected, which does not establish smoothness. No post-playback revisions are claimed. Inherited head/hand volume variations and pose transitions need artistic review.

Fresh default: ccr-d8829a5a-ays4x1 at b5d0e9f9ac45c21b2acf28784d75fd977d35eb91. Open PRs through78 inspected. Read PR78's actual README and build.py: Kiri's humming poses move+8/+12/+10px in its separate corrected atlas, with effects needing reattachment. That work is untouched. Current animation-review log version31 was read, including full latest entry. Miren recovery bridge v01 and Natsu Halo Glance v01 remain specs; repository Halo Glance v02 supersedes older masks. No completion inferred from those requests.

All five supplied clips were available locally; their action-window samples were inspected. No fresh continuous footage review. Most relevant is20150323_9h9tSnldEE8 at12-17s: apparition overlapping target-centered pillars. The two movement clips inform overlap/recovery,20150123_OIw2mFut1No informs buildup/hold, and20150123_0qY82e8qugk informs coverage with visible actors. The4600ms duration is authored, not measured from menu/charging time. The hollow veil design is proposed; canon all-enemy Darkga and Kuro identity are confirmed.

Published only as a draft branch/PR. No merge, production approval or review-task modification.

## Dependency links

- [Corrected actor review PR72](https://github.com/dann3wman/JRPG-Ito/pull/72), retrieved from [PR76](https://github.com/dann3wman/JRPG-Ito/pull/76).
- [Preserved Kiri review PR78](https://github.com/dann3wman/JRPG-Ito/pull/78).
- [Miren bridge](https://chatgpt.com/library?file_id=libfile_6bfe860bb62c8191afed0871b6e0e0c2&account_id=personal).
- [Natsu glance](https://chatgpt.com/library?file_id=libfile_ba10f229c3608191af2cf0b314dc8e73&account_id=personal).
- [Review log v31](https://chatgpt.com/library?file_id=libfile_e3bd1f9d5db0819185bc1c703e5bf682&account_id=personal).
- [Launch/sweep footage](https://chatgpt.com/library?file_id=libfile_3d08908cd9608191bfd139d2d53d011c&account_id=personal).
- [Movement footage](https://chatgpt.com/library?file_id=libfile_bde1fc1da2408191baeb0cf4de9e3547&account_id=personal).
- [Apparition footage](https://chatgpt.com/library?file_id=libfile_5ea2416c3fc08191afb807b6f13ec63b&account_id=personal).
- [Convergence footage](https://chatgpt.com/library?file_id=libfile_585af039e0708191996443e0c5c5bfc0&account_id=personal).
- [Party column footage](https://chatgpt.com/library?file_id=libfile_643cd8293c4c81918fee2fa51a3decf4&account_id=personal).

Final code/timeline review caught an early reaction: contact/recoil started2400 while downward reveal reached the ground2550. Contact moved to2550, recoil peak2660 and settle3000; all exports and checks were rebuilt. This is a timing correction from code/still inspection, not a live-playback finding.

Measured impact celDF06 ends at native y104, not112. Its ground pivot is corrected to(64,104), so the opaque base reaches baseline180; peeling/ash then intentionally rise.
