# Sayo: Haste v01

Built action, November 29, 2026, America/New_York. Incomplete artistic review, draft publication. Exactly one new 4600 ms self-cast with twelve new generated actor drawings and eight new generated effect parts. No reused action pixels, placeholder actors, combat edits or status-rule changes.

Haste is established White Magic in Sayo's section. No equivalent Haste package, branch or PR was found. It fills an unbuilt support action without extending an existing attack or repeating Cure. The FFVI/FFRK precedent is a readable stationary singer followed by a larger recipient-centered effect. Two hollow pendulums accelerate beside her, then a resonant crest opens and disappears. The familiar support spell becomes a quiet compulsion to move sooner.

Confirmed: current default branch ccr-d8829a5a-ays4x1 at b5d0e9f9ac45c21b2acf28784d75fd977d35eb91; current canon, extracted Sayo sprite and ink portrait inspected. Her wavy silver hair, pale blue/white high-collared choir dress, tuning fork and two following faces are retained. Proposed artistic choices implemented for review: self-target, spectral pendulums, 4600 ms timing and one activation at2000ms. These choices are not canon additions or artistic approval.

Current Miren recovery and Natsu Halo Glance source briefs were read. Repository Halo Glance v02 supersedes its source and masks. Neither micro-study is assumed built. Review rotation version27 and PR66's actual README/build.py were inspected: four Shio hair gaps repaired, no broad approval. Shell, Mix and Silence review work remains untouched. Shell PR64 supplies utility code only, not art or choreography. Source evidence is in the package's source/provenance.json.

## Geometry and layers

Top-left origin, x right, y down. All import sheets are clean RGBA, row-major with zero gutters and outer margins. Every cell has an8px internal safe margin. Actor is384x288, four columns by three rows of96x96. Actor pivot(48,86); last occupied boot row85, placed immediately above baseline180 with cell top-left(176,94). Facing left, fixed scale and feet(224,180). Central boot mask x30..65/y80..85 is identical across all12 poses; no camera shake, actor translation, stretching or interpolation between unrelated drawings.

Effect atlas is512x256, four columns by two rows of128x128. General effect pivot(64,64), scene anchor(224,132). Pendulum articulation uses the separate local pivot(64,14). Two repeated instances use the same generated parts; they are not additional drawings. Roots split from(224,82) to(180,82)/(268,82) over1350..1600ms using smoothstep. Swing is20 degrees times sin(2*pi*(0.9*u+0.85*u*u)+side*pi/2), u=clamp((t-1350)/1000,0,1.35), multiplied by the opening envelope and smoothstep settle over2350..2700ms. Angle and translation are rounded to native integers. Inverse nearest sampling makes rotations binary-alpha without canvas antialiasing. HP03 is used1350..1700, HP04 thereafter until2700. Roots stay connected to their stems. Do not resize parts independently.

Scene384x216, exact4x pixel output1536x864. Scene safe bounds x8..375/y8..207. Minimal two-tone floor is secondary context, not a commissioned background. Self-recipient responds through the sung apex, following choir faces and enclosing crest, then returns to ready. No enemy hit reaction is appropriate.

| Order | Layer | Authored size | Alpha / blend | Filtering / output scale |
| --- | --- | --- | --- | --- |
| 1 | Flat scene |384x216|Opaque, source-over|Nearest,4x|
| 2 | Rear light and delayed pendulum echoes |768x432|Continuous, source-over|Linear,2x to1536x864|
| 3 | Crisp pendulums, actor, then crest/residue |384x216 canvas using native atlases|0/255, source-over|Nearest,4x|
| 4 | Restrained activation light |768x432 reused light canvas|Continuous, screen at0.12*envelope|Linear,2x|

Actor palette24 opaque colours; effects16. Exact palettes are in timeline JSON. Alpha cleanup threshold200 removes generated haze, no RGB colour key. Sheet-wide palette mapping has no extra dithering. Preserve the deliberate clusters and dark contours; do not impose universal black outlines on the luminous inner edges. Original sources remain intact. Smooth light has radius55 native, core alpha0.20*envelope; envelope1100/2000/2500/3400. Three echo samples lag45/90/135ms with opacity0.21/0.14/0.07 times1350/1550/2400/2700 envelope. No unseeded randomness.

## Cells and playback

Actor twelve unique drawings, thirteen exposures. Millisecond holds are authored, not measured from menu time. General effect eight unique parts; rows and rectangles below are exact. The part track selects the design beat, while HP03/04 are articulated as the pair described above. HP01/02 and HP05..08 render at the fixed general effect anchor.

| Cell | Row / col | Rectangle x,y,w,h | State | Exposure ms |
| --- | --- | --- | --- | --- |
| SH01 | 1 / 1 | 0,0,96,96 | ready | 300 + 1200 |
| SH02 | 1 / 2 | 96,0,96,96 | inhale | 200 |
| SH03 | 1 / 3 | 192,0,96,96 | hand to chest | 200 |
| SH04 | 1 / 4 | 288,0,96,96 | sing | 250 |
| SH05 | 2 / 1 | 0,96,96,96 | extend elbow | 150 |
| SH06 | 2 / 2 | 96,96,96,96 | extend fork | 200 |
| SH07 | 2 / 3 | 192,96,96,96 | raise wrist | 200 |
| SH08 | 2 / 4 | 288,96,96,96 | resonant apex | 800 |
| SH09 | 3 / 1 | 0,192,96,96 | soften song | 300 |
| SH10 | 3 / 2 | 96,192,96,96 | return fork | 250 |
| SH11 | 3 / 3 | 192,192,96,96 | lower hand | 250 |
| SH12 | 3 / 4 | 288,192,96,96 | settle | 300 |
| SM01 | 1 / 1 | 0,0,128,128 | seed | 200 |
| SM02 | 1 / 2 | 128,0,128,128 | awakening | 250 |
| SM03 | 1 / 3 | 256,0,128,128 | pendulum | 350 |
| SM04 | 1 / 4 | 384,0,128,128 | pendulum tension | 300 |
| SM05 | 2 / 1 | 0,128,128,128 | resonant crest | 700 |
| SM06 | 2 / 2 | 128,128,128,128 | release ribbons | 300 |
| SM07 | 2 / 3 | 256,128,128,128 | falling fragments | 250 |
| SM08 | 2 / 4 | 384,128,128,128 | last residue | 150 |

Actor playback SH01..SH12, then SH01. Holds300,200,200,250,150,200,200,800,300,250,250,300,1200ms total4600. Effect beat HP01..HP08 starts900ms; holds200,250,350,300,700,300,250,150ms total2500, ending3400. One-shot, not ping-pong. End state equals the initial ready image, all effects and trails hidden. A Haste status icon or persistent buff duration belongs to future engine integration, not this action.

Cues: cast900, haste_activate2000, effect_clear3400, action_complete4600. Exactly one activation and zero gameplay mutations. Seeking dispatches no cues and disarms passed ones without rearming past events. Replay resets time, actors, effects, armed cues and history. Pause retains time. HTML has no autoplay or automatic looping; normal and half speed, seek and light/dark controls are included. APNG plays once; GIF is a2x viewing derivative with one repeat (loop extension1), not gameplay loop policy. MP4 is60fps,276frames,4600ms. Source drawn holds remain intact beneath runtime animation.

## Actual deliverables and reproduction

Package: assets/party-fx/sayo-haste-v01. Native sayo-hastecast.v01.png and haste-pendulum.v01.png; matching .ora and .4x.png; actor4x1536x1152, effect4x2048x1024. ORA files are genuine editable three-layer value partitions (ink, midtones, highlights), not semantic limb rigs. Source PNGs and complete generation records are included. Aseprite format is not supplied; ORA is the editable alternative.

review.v01.png is552x664, review.v01.4x.png2208x2656. Bitmap labels and borders sit outside usable cells. Actor origins(8+136*c,24+112*r), effects(8+136*c,368+144*r). Import assets contain no labels or guides. timeline.v01.json supplies all rectangles, states, durations, anchors, palettes, cues, transforms and statuses. render.js and build.py are editable animation/raster sources. The self-contained sayo-haste.v01.html embeds its artwork and renderer; download and open it locally. MP4, APNG and GIF are actual rendered exports. Scene light/dark stills and pixel-native/pixel-4x checks are supplied.

From repository root, with Pillow, NumPy, Node @napi-rs/canvas and FFmpeg installed:

```sh
python assets/party-fx/sayo-haste-v01/build.py
node assets/party-fx/sayo-haste-v01/test.cjs
node assets/party-fx/sayo-haste-v01/check-render.cjs
node assets/party-fx/sayo-haste-v01/export.cjs /tmp/haste-frames
python assets/party-fx/sayo-haste-v01/encode.py /tmp/haste-frames
bash tools/check.sh > assets/party-fx/sayo-haste-v01/repository-checks.txt 2>&1
python assets/party-fx/sayo-haste-v01/validate.py /tmp/haste-frames
```

Wait for the frame export to finish before encoding. No frame bundle or reference footage is committed. This standalone package does not replace the standard54-frame party sheet or change its importer.

## Verification and remaining review

Actual checks pass: dimensions, rectangles/order, safe padding, binary alpha,24/16-colour membership, measured pivots and shared boot strip; exact4x atlases/review/pixel-only scene; reopened ORA layers recomposite exactly. 4601 runtime states,461 rendered states, all effect/light bounds, four cues, one activation, replay reset, silent seek, pause and half-speed logic pass. All276 expanded APNG frame slots match renderer pixels and timing; MP4 fully decodes276frames at60fps. All formats total4600ms. First and last rendered pixels match. All twelve actor keys were inspected; no disconnected actor component smaller than five pixels found. Component counts are technical evidence, not anatomical approval.

GIF reopened as134 layers in GIMP and playback started at1x and0.5x; live samples show ready/recovery and release. Light and dark scene stills inspected. Full continuous motion judgment remains incomplete, including the pendulum acceleration and key-to-key head/hand volume. Native Chromium executable is absent, so live HTML interaction remains unverified; logic tests are not a browser pass. Small choir-mouth and tuning-fork readability, muted blue costume colour and nearest-sampled rotating contours still need artistic approval. No engine import or battle test performed. Do not call the output polished, smooth, production-approved or engine-tested.

Revisions within this build: adapt generated1254x1254 actor grid to proportional4x3 cell boundaries instead of assuming requested1536x1536; remove alpha haze; register the measured boot pair using a narrow mask; use inverse-nearest rotated pixels rather than antialiased transforms; advance crest onset2200 to2000ms to coincide with activation, preserving total2500ms effect duration. These corrections preceded playback. Playback samples did not establish a reliable new artistic correction, so no invented post-playback improvement is claimed.

Repository tools/check.sh passes with two pre-existing Quick Song/Delay drift warnings tracked in implementation-status, plus unrelated creature attachment advisories. Actual results and SHA256 manifest are in validation.v01.json and repository-checks.txt. Generated/built and exported: yes. Technically checked: yes. Artistically approved: no. Engine-tested: no. Reference available and specified: yes. Publication is a draft branch/PR, not a merge.

## Reference inspection

All five local MP4s are available. Their existing extracted contact sheet was viewed this run; this is sampled visual evidence, not a fresh continuous footage replay. Timing excludes charging/menu time and is independently authored. No reference ability, palette or full-party choreography is copied.

| Reference | Sample seconds | Applied principle |
| --- | --- | --- |
| [20150430_3VYVy_-wuQ.mp4](https://chatgpt.com/library?file_id=libfile_3d08908cd9608191bfd139d2d53d011c&account_id=personal) | 8,11,14 | Separate anticipation, large authored action and recovery |
| [20150522_vNXuejzstyQ.mp4](https://chatgpt.com/library?file_id=libfile_bde1fc1da2408191baeb0cf4de9e3547&account_id=personal) | 8,11,14 | Directional trails follow the action rather than jitter |
| [20150323_9h9tSnldEE8.mp4](https://chatgpt.com/library?file_id=libfile_5ea2416c3fc08191afb807b6f13ec63b&account_id=personal) | 12,14.5,17 | Small casting cue precedes a larger layered shape |
| [20150123_OIw2mFut1No.mp4](https://chatgpt.com/library?file_id=libfile_585af039e0708191996443e0c5c5bfc0&account_id=personal) | 8,9.5,11 | A deliberate buildup precedes release |
| [20150123_0qY82e8qugk.mp4](https://chatgpt.com/library?file_id=libfile_643cd8293c4c81918fee2fa51a3decf4&account_id=personal) | 13,14.25,15.5 | Keep the recipient readable beneath support magic |

## Complete copy-ready creation prompt

```text
Build exactly one Sayo Haste self-cast battle action for FINAL FANTASY: THE HUMMING CRYSTAL. Use the attached current Sayo sprite for pixel identity and ink portrait for character identity only. Produce twelve registered96x96 actor keys on384x288 and eight128x128 effect parts on512x256. Zero gutters/margins,8px internal safe area, left-facing actor pivot48,86 and fixed scene feet224,180. Preserve her silver hair, high-collared pale blue/white choir dress, tuning fork and two following choir faces. No placeholders, gameplay changes or full-character-set commission.

Generate the two source sheets using the complete art directions below, then clean alpha, apply one24-colour actor palette and one16-colour effect palette, register soles and pack native sheets. Preserve original generated sources. Do not treat requested dimensions as evidence: measure the returned canvas and slice proportional boundaries.

Use case: stylized-concept. Create one transparent production sprite sheet for Sayo performing Haste, a dark gothic JRPG battle action. Reference image 1 is her current pixel sprite for costume and scale; reference image 2 is her ink portrait for identity only. Render crisp 16-bit pixel art, no hatching. Young woman, wavy silver-white hair, pale blue and white high-collared choir dress, dark belt, boots, small tuning fork on chain. Two small pale closed-eye choir faces always float behind her shoulders. Do not turn her into a priestess or add a halo.

Canvas 1536x1536, exactly FOUR columns by THREE rows of equal 384x512 cells, twelve full-body animation drawings. Transparent background, no text, no dividers, no ground or shadows, no spell effects. Each figure faces screen LEFT, fixed three-quarter view, same proportions and head size, feet planted on same local baseline y450, center x192. Occupied body about 300px tall, enough margin for arms and hair. Clear deliberate pixels, connected hair strands, consistent palette of ivory, slate blue, silver and charcoal. Dark one-pixel-style contours. Keep the same boot pair and skirt hem registration.

Read row-major as one continuous casting gesture with small, intelligible in-betweens:
1 ready, arms relaxed, tuning fork hanging from right hand near waist, mouth closed.
2 breathe in, free left hand begins rising toward chest, chin slightly lowers.
3 left hand reaches chest, right elbow folds, fork near collar.
4 mouth opens singing, right wrist raises fork to shoulder height.
5 singing, right elbow unfolds forward-left halfway, left hand stays chest.
6 right arm extended forward-left, fork upright, mouth open, hair lags right.
7 right wrist arcs upward by a small amount, same elbow, sleeve follows.
8 resonant apex, upright fork at eye height, chin raised slightly, choir faces open mouths without moving position.
9 singing softens, right forearm lowers halfway, choir mouths close, sleeve trails.
10 fork returns toward chest, lips close, hair settles.
11 forearm lowers to waist, left hand descends from chest.
12 both hands nearly ready, hair settles back, same feet as frame1.
This is a tightly registered animation sequence, not twelve character redesigns. Do not vary head mass, dress design, shoe scale or the choir faces. No baked glow, motion lines, notes, particles or additional weapon. Preserve transparent background.

EFFECT ART
Create a transparent pixel-art effect sheet for ONE gothic JRPG spell: Sayo's Haste. No characters, no text, no clock numerals, no background or ground. Exactly four columns and two rows, eight separate motifs in equal cells. Canvas1536x1024. Each cell384x512. Consistent centered anchor x192 y256. Keep all artwork at least45pixels from cell edges. These are reusable ANIMATION/RIG PARTS, not complete scenes. Crisp hand-placed-looking 16-bit clusters, dark slate contours, ivory and muted ice-blue highlights, pale violet shadow. No blur, baked glow or checkerboard. Fully transparent negative space.
Top row:
1 seed: a small closed ivory bud enclosing a tiny dark slit, centered, about55x80.
2 awakening: same bud elongated with two opening petal lips and a dark central throat, about85x150.
3 pendulum: full long spectral pendulum, thin branching sinew stem above a substantial hollow teardrop-shaped ivory weight, stem and weight continuously connected, about110x270. Tip points down.
4 pendulum tension: same full pendulum with teardrop slightly open like a singing mouth, stem slightly curved, same size and central anchor.
Bottom row:
5 resonant crest: wide hollow oval ornament made from two opposed bowed ivory sinews and small toothed edges, negative space in center, about250x260.
6 release: crest opening into two beautifully curved featherlike bone ribbons, wide but within300x300.
7 falling fragments: five distinct ivory curved fragments tracing a coherent outward arc, within280x280.
8 last residue: three delicate disconnected curled ivory fragments, within170x180.
Substantial sculptural shapes, clean negative space, quiet anatomical wrongness. This spell accelerates time through swinging spectral pendulums; it is not a shield, explosion, fire or magic circle. All eight cells must be fully separated by transparency. The pendulum parts will be articulated and layered at runtime, with smooth light rendered separately.


Assemble a 384x216 scene at 1536x864 output. Actor order SH01 through SH12, then SH01. Holds: 300, 200, 200, 250, 150, 200, 200, 800, 300, 250, 250, 300, 1200 ms. Total 4600 ms, one-shot. Effect order HP01 through HP08 starts at 900 ms, with holds 200, 250, 350, 300, 700, 300, 250, 150 ms. All effects clear at 3400 ms. General effect pivot (64,64) sits at (224,132).

Use HP03/04 as two articulated pendulums, local pivot (64,14). Roots split from (224,82) to (180,82) and (268,82) over 1350 to 1600 ms. Swing by 20 degrees times sin(2*pi*(0.9*u+0.85*u*u)+side*pi/2), with u=clamp((t-1350)/1000,0,1.35). Multiply by smoothstep opening and settling envelopes, settling from 2350 to 2700 ms. Switch HP03 to HP04 at 1700 ms; hide the pair at 2700 ms. Quantize angles and translations and use inverse nearest sampling. Keep Sayo planted and unscaled. Crest HP05 starts at 2000 ms, release HP06 at 2700, fragments HP07 at 3000, last residue HP08 at 3250.

Composite the flat scene, a separate 768x432 rear light/echo canvas, crisp pendulums, actor, front crest, then restrained screen light. Pixel alpha is 0/255 with source-over and exact 4x nearest enlargement. Smooth layers use continuous alpha and linear 2x enlargement. Light radius is 55 native pixels, core opacity 0.20 times the 1100/2000/2500/3400 envelope. Top screen opacity is 0.12 times that envelope. Pendulum echoes lag 45/90/135 ms, with opacity 0.21/0.14/0.07 times a 1350/1550/2400/2700 envelope. No random jitter or camera shake.

Emit cast at 900 ms, haste_activate at 2000, effect_clear at 3400 and action_complete at 4600. Exactly one activation, no gameplay mutation. Terminal state is ready with every effect hidden. Offline HTML must support replay resetting all state and history, pause, normal/half speed, silent seeking and light/dark backgrounds. No automatic HTML loop. Export a 60 fps MP4 and lossless APNG, plus a GIF viewing derivative with declared loop policy. Also provide native PNG, genuine layered ORA as the Aseprite alternative, exact 4x previews, a labeled 552x664 review with 2208x2656 enlargement, timeline JSON, reproducible build/render/export/test code, README and actual validation. Labels stay outside import cells. Actor 4x is 1536x1152; effect 4x is 2048x1024.

Validate dimensions, palette, alpha, every rectangle/pivot/safe bound, boot registration, timing totals, cue count/reset/seek/pause, terminal cleanup, exact 4x replication, ORA recomposition and decoded rendered pixels/timing. Play at normal and half speed on light/dark backgrounds. Repair observed defects. Explicitly record unverified continuous playback and engine checks and retain draft status until approved. Preserve separate review work. Publish only this action package, brief, index entry and its correction log on a dedicated branch and PR. Never merge automatically.
```
