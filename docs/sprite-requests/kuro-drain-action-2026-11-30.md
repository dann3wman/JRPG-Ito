# Kuro: Drain v01, battle-action implementation

2026-11-30, America/New_York. Exactly one new 4600ms standalone action, built and exported. Incomplete visual review, not artistically approved or engine-tested.

## Selection and continuity

Drain is canon Black Magic in Kuro's Hollow section: damage to one enemy and healing equal to half that damage. This package establishes the separation between extraction and receipt without changing combat values. The FFVI/FFRK precedent is a held caster gesture with large target-centred magic and a readable return. Here the target seems to surrender a small piece of its breath. Timing and cloth/pearl motif are proposed art choices, not new gameplay canon.

Fresh default branch: `ccr-d8829a5a-ays4x1`, commit `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91`. Recent commits, open creation/review PRs through #69, equivalent Drain PR search, root AGENTS, applicable art guidance, current cast/design and actual embedded sprite/portrait inspected. No Drain action package found. Read [PR #69](https://github.com/dann3wman/JRPG-Ito/pull/69)'s actual README and build.py: Haste has unresolved fork/hand continuity, no corrective art or approval. Review task files are untouched. Haste, Shell and Mix are different existing drafts, not sources of new Drain drawings.

Read current [Miren recovery brief](https://chatgpt.com/library?file_id=libfile_6bfe860bb62c8191afed0871b6e0e0c2&account_id=personal), [Natsu Halo Glance brief](https://chatgpt.com/library?file_id=libfile_ba10f229c3608191af2cf0b314dc8e73&account_id=personal), repository [Halo Glance v02](natsu-halo-glance-v02-2026-11-14.md), and [review rotation version 28](https://chatgpt.com/library?file_id=libfile_fde3_f-e3bd1f9d5db0819185bc1c703e5bf682_5857d73f1cec8191b4bdff001e4a3037&account_id=personal). Neither micro-specification is promoted to completed art. The historical Spiral Cut components are not dependencies; existing repository choreography already supersedes that old priority.

## Actual build and sources

[Package](../../assets/party-fx/kuro-drain-v01/README.md). Twelve new generated full-body drawings, eight new generated cloth/aperture/pearl drawings, registered and palette-cleaned. The secondary training target PNG is reused unchanged from `assets/party-fx/kuro-dark-v01/target-context.png` at the base commit and visibly labelled PLACEHOLDER. No primary actor is a placeholder. Export/player utilities derive from [Haste PR #67](https://github.com/dann3wman/JRPG-Ito/pull/67), with a new Drain renderer and choreography. No prior action pixels are reused for Kuro or Drain effects.

Kuro remains a thin young woman with long drifting purple-black hair, hollow eyes, layered violet/black robes, pale skin, muted brass waist trim and no weapon. Portrait serves identity only. No portrait was changed. Current static references were extracted through `party_art.py refs kuro`, viewed, and used as generation inputs. Their source remains `index.html` and `.claude/skills/party-art/references/cast.json` at the base commit.

All five supplied local clips were available; their sampled contact sheet was inspected again. This is sampled evidence, not fresh continuous footage playback or precise timing measurement. Generic menus/charging are excluded. Authored 4600 ms is not a measurement from those clips.

- [20150430_3VYVy_-wuQ.mp4](https://chatgpt.com/library?file_id=libfile_3d08908cd9608191bfd139d2d53d011c&account_id=personal), sampled seconds 8, 11, 14: travel, hold and recovery.
- [20150522_vNXuejzstyQ.mp4](https://chatgpt.com/library?file_id=libfile_bde1fc1da2408191baeb0cf4de9e3547&account_id=personal), sampled seconds 8, 11, 14: directional trails and contact.
- [20150323_9h9tSnldEE8.mp4](https://chatgpt.com/library?file_id=libfile_5ea2416c3fc08191afb807b6f13ec63b&account_id=personal), sampled seconds 12, 14.5, 17: small cue before large target-centred layers.
- [20150123_OIw2mFut1No.mp4](https://chatgpt.com/library?file_id=libfile_585af039e0708191996443e0c5c5bfc0&account_id=personal), sampled seconds 8, 9.5, 11: convergence before resolution.
- [20150123_0qY82e8qugk.mp4](https://chatgpt.com/library?file_id=libfile_643cd8293c4c81918fee2fa51a3decf4&account_id=personal), sampled seconds 13, 14.25, 15.5: recipient visible under supporting light.

## Geometry, registration and timing

Top-left origin, x right/y down. Actor atlas 384x288, four columns/three rows,96x96 cells. Effect atlas 512x256, four columns/two rows,128x128 cells. Zero gutters/margins. Every cell has 8 px safe inset; no labels inside imports. Actor fixed pivot(48,86), last shoe row 85. Actor feet(302,180), source cell origin(254,94), facing left. Scene 384x216, output 1536x864. Target 64x64, pivot(32,57), initial feet(104,180). Scene safe box inclusive(8,8)..(375,207). Transparent atlas backgrounds.

| Drawing | State | Rectangle x,y,w,h | Hold ms |
| --- | --- | --- | ---: |
| KR01 | ready | 0,0,96,96 | 300 |
| KR02 | inhale | 96,0,96,96 | 200 |
| KR03 | raise elbow | 192,0,96,96 | 200 |
| KR04 | open palm | 288,0,96,96 | 250 |
| KR05 | extend halfway | 0,96,96,96 | 150 |
| KR06 | extend full | 96,96,96,96 | 200 |
| KR07 | draw inward | 192,96,96,96 | 200 |
| KR08 | pull | 288,96,96,96 | 800 |
| KR09 | receive | 0,192,96,96 | 300 |
| KR10 | close palm | 96,192,96,96 | 250 |
| KR11 | lower hand | 192,192,96,96 | 250 |
| KR12 | settle | 288,192,96,96 | 300 |
| KR01 reused exposure | terminal ready | 0,0,96,96 | 1200 |


| Drawing | State | Rectangle | Time ms | Pivot |
| --- | --- | --- | --- | --- |
| DF01 | seed | 0,0,128,128 | 900 to 1100 | [64, 64] |
| DF02 | slit | 128,0,128,128 | 1100 to 1350 | [64, 64] |
| DF03 | aperture | 256,0,128,128 | 1350 to 1600 | [64, 64] |
| DF04 | collapse | 384,0,128,128 | 1600 to 1800 | [64, 64] |
| DF05 | return pearl | 0,128,128,128 | 1800 to 2700 | [96, 64] |
| DF06 | receiving loops | 128,128,128,128 | 2700 to 2950 | [64, 64] |
| DF07 | unravel | 256,128,128,128 | 2950 to 3200 | [64, 64] |
| DF08 | residue | 384,128,128,128 | 3200 to 3400 | [64, 64] |


Actor holds total 4600 ms. Twelve unique drawings, thirteen exposures. Effect holds total 2500 ms beginning 900 ms, hidden 3400 ms. No interpolation between unrelated actor drawings. KR08 holds while the pearl begins its return; KR09/10 receive and close at the chest. Cues exactly once: cast 900, drain_contact 1600, drain_heal 2700, effect_clear 3400, action_complete 4600. These are preview event cues, not dispatches to game state. Seeking fires no events and cannot re-arm passed cues; Replay resets history, time, actors and all effects.

Target recoils once: x 104 at 1600,98 at 1700,104 at 1950; feet y 180,178,180 at the same times. Smoothstep interpolation, rounded native positions. Aperture follows target at(tx,ty-40). On collapse the target redraws above it so contact is readable. Returning pearl runs 1800..2700 from(104,140) to(300,138), with e=smoothstep(clamp((t-1800)/900)), x=104+196e, y=140-2e-32sin(pi*e). Round final pixel positions. Arrival point equals KR10's measured palm. No runtime actor translation, rotation or scaling. Per-pose palms are in JSON. The seed and receiving keys attach to those palms, not a fixed screen point. No camera shake.

## Rendering and cleanup

Actor 24 opaque colours, effect 16, exact palettes in JSON. Crisp cluster treatment and dark actor contours retained; not a claim that every contour has artistic approval. Binary alpha 0/255; no pixel-layer blur or fractional placement. Sheet-wide colour quantisation without dithering added. Actor source actual 1254x1254 is sliced proportionally 4x3 then all cells reduced to 60x80 nearest-neighbour. Boots align to row 85; only central mask(30,80,36,6) is copied from KR01, avoiding the cape-copy problem recorded by PR60. Effect source 1536x1024 reduced to 96x112 for DF01..05. DF06..08 reduced to 72x84 after playback showed receiving art masking too much torso; centred in 128 px cells. Source transparency threshold 200 except intentionally faint DF08 threshold 40. Originals retained, including their non-binary alpha. No generated background is treated as proof of transparency.

Layer order: opaque 384x216 background, rear light/echoes at 768x432, crisp 384x216 target/aperture/actor/pearl/bloom, then receipt/contact light screen composite. Pixel layers source-over, nearest filtering, exactly 4x enlargement. Light layers continuous alpha, linear 2x enlargement to 1536x864. Glow is restrained ivory/violet: palm radius 26, aperture 55, travelling pearl 21, receipt 40 native pixels. Return echoes reuse generated DF05 at delays 45/90/135ms on the separate smooth canvas, alpha 0.18/0.12/0.06 with a fade envelope. This is smooth supporting compositing, not blurred actor art. Pixel-only preview omits these layers entirely.

Review 552x664, enlargement 2208x2656. Actor origins(8+136c,24+112r); effect origins(8+136c,368+144r). Native bitmap labels outside cells, borders immediately outside. Original files, atlases and ORA are separate. ORA has three real editable value-separated layers: Highlights, Midtones, Ink and cavities. They recompose exactly; they are not semantic limb rigs or an Aseprite animation document.

## Exports and verification

Actual stable v01 exports: `kuro-draincast.v01.png/.ora/.4x.png`, `drain-folds.v01.png/.ora/.4x.png`, `review.v01.png/.4x.png`, `timeline.v01.json`, `kuro-drain.v01.html/.mp4/.apng/.gif`, light/dark scene PNGs and pixel-only native/4x PNGs. Source generation PNGs, complete prompts, build.py, render.js, player.template.html, export.cjs, encode.py, test.cjs, check-render.cjs, validate.py, README, provenance and validation reports accompany them. Aseprite format is not produced; layered OpenRaster is the supplied alternative. No footage or raw movie-frame bundle committed.

HTML is self-contained, supports Replay, Play/Pause, 1x/0.5x, seek, light/dark backgrounds and no auto-loop. Gameplay choreography is one-shot. MP4/APNG are 4600 ms, 276 slots at 60 fps slots; APNG can merge identical holds. GIF 768x432 is a viewing derivative with 10 ms timing quantisation preserving 4600 ms and one repeat. It is not the exact 4x pixel authority. Both pixel previews are exactly 4x. Plain scene colours are context, not a background commission.

Validation: actual geometry, bounds, palettes, alpha, frame order, nonempty cells, anchors, boot-mask equality, ORA reopening/recomposition, 4x pixel replication, 4601 runtime states, 461 rendered layer samples, five cues with one contact/one heal, terminal cleanup and initial/terminal pixel parity. Decode every APNG frame back against all 276 rendered slots, sum GIF delays, decode MP4 and verify 60 fps/4.6s. Repository check passes with existing Quick Song/Delay warnings already tracked in implementation-status and unrelated creature attachment advisories. Validation report records actual results and hashes.

GIMP reopened GIF with 132 layers and played at normal/half speed. Live samples showed ready, return pearl, receiving loops and recovery. The oversized receiving loops prompted the 72x84 revision. Complete continuous visual judgment and live HTML control interaction are unverified, so this is an incomplete draft, not polished/finished/production-approved. Revised art is inspected in stills and revalidated; a continuous review of the revised sequence is still required. Hand/head silhouette transitions and final residue readability remain artistic review items. Engine import and combat cues have not been tested in the actual game.

## Complete copy-ready creation prompt

Create exactly one playable Kuro Drain action for FINAL FANTASY: THE HUMMING CRYSTAL. Preserve the character and scope above. Produce twelve new planted caster drawings and eight new effect drawings using these complete image prompts, then implement the exact geometry, exposure tables, per-pose anchors, target recoil, return path, layer rules, cues, cleanup and exports above. Reuse only the labelled training target and utility code as disclosed. Do not change gameplay or the 54-frame standard sheet. Assemble and play the result, correct observed defects, validate actual exported bytes and report visual/engine approval separately. A generated sheet or specification alone is not delivery.

# Full generation prompts

## Actor

Create an action-specific pixel sprite sheet for Kuro, FINAL FANTASY: THE HUMMING CRYSTAL. Attached sprite and portrait define identity. Use portrait only for identity, never its ink hatching. A thin young woman with very long lank purple-black hair, pale face and hollow shadowed eyes, layered dark violet/black robes, muted brass waist trim, no weapon. Hair drifts in an invisible wind. She faces LEFT in a three-quarter battle view in every cell. Crisp 16-bit FFVI/FFRK-like clusters, restrained 24-colour appearance, dark one-pixel-style outlines. Exactly TWELVE full-body poses in a regular FOUR COLUMN by THREE ROW grid, transparent 1536x1536 canvas. Each equal cell 384x512, actor occupies same 240x400 extent, feet at local y460, centre x192, ample transparent padding. No text, grid, shadow, glow, particles, magic or labels. Same face size, costume, feet and body volume in all cells. Feet remain planted in identical stance. One continuous deliberate Drain gesture row-major: 1 ready open hands low; 2 slight inhalation chin lowered; 3 leftward casting elbow lifts; 4 palm opens at shoulder height; 5 forearm extends left halfway; 6 arm extends left fully palm cupped; 7 fingers draw inward as if pulling a thread; 8 elbow slowly retracts a quarter way, palm still open; 9 hand retracts to chest receiving stolen breath; 10 palm closes gently over sternum; 11 hand lowers halfway; 12 returns almost to ready with hair and sleeve settling. Motion in shoulders elbows wrists sleeves and hair, not cutout translation. Keep one visible casting hand anatomically clear, five fingers simplified as coherent clusters, other hand near waist. The long hair trails right subtly in middle poses and settles through last three. No props or dramatic head turns. These are new raster drawings for one short action, not the standard 54-frame sheet.

## Effect, successful simplified prompt

Make a transparent pixel-art spell effect atlas for a gothic fantasy game. Eight separate magical cloth and pearl drawings in a regular4column2row layout,1536x1024. No people, anatomy, injury, text, grid, backdrop or ground. Equal384x512cells, each drawing centred192256 with48pixelpadding. Crisp16bit pixel clusters, controlled ivory, desaturated violet and charcoal palette, dark outlines only where useful. No gradients or blur, soft light added later in animation. Read order:1 small luminous ivory pearl with two violet fabric curls;2 narrow vertical dark aperture surrounded by violet folded fabric;3 larger oval dark aperture, beautifully layered fabric folds and inward-pointing ivory threads;4 aperture contracts to a compact pearl with folded cloth flaring outward;5 ivory teardrop pearl with three long violet ribbons trailing to the LEFT for travel right;6 pearl unfurls into six ivory looping ribbons around an empty centre;7 loops curl inward and unravel into long violet streamers;8 three tiny curling fragments and a dim pearl. Shape changes should tell a clear gathering, compression, travel, release, disappearance story. Main aperturemaximum260x320percell;travelpearl180x120;othersproportional. True alpha transparency between islands, no fake checkerboard. Keep the cavity opaque charcoal. Substantial authored shapes with deliberate contour detail, no isolated procedural-looking lines.

The first effect request was rejected by the image service. This successful prompt replaces anatomical language with non-anatomical cloth and pearl imagery. No rejected image exists.
