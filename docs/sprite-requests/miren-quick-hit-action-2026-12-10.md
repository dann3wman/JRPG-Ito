# Miren: Quick Hit battle action v01

Date: December 10, 2026, America/New_York

## Implementation brief

Purpose: implement exactly one new established action, Miren's `Quick Hit: Delay 2`, as a short standalone battle test. It fills an unbuilt early-party role while remaining distinct from the existing Jump study and open battle-action pull requests.

Confirmed sources and dependencies:

- Current default branch and open pull requests inspected before selection.
- Miren Jump v03 192x128 atlas and review used as identity and contact-registration references only.
- Miren recovery bridge v01 and Natsu Halo Glance v01 read as continuity specifications, not treated as implementations. Repository Halo Glance v02 remains authoritative for its own future study.
- Current Library animation rotation and open Fuyori Mix review PR inspected. No separate review-task output is modified.
- All five supplied FFRK clips freshly materialized and sampled at their authored action windows. They guide scale, buildup, overlapping contact, and recovery only. No colors, characters, or copied effects are imported.

Scope: preparation, compression buildup, short dash, fused-spear contact, target recoil and one Delay cue, residue, release, return, and terminal cleanup. The package does not alter damage, CTB values, Stress, status rules, or the battle prototype.

Status: reference available; new artwork generated and built; package exported; technical checks recorded; artistic approval false; engine-tested false.

## Copy-ready creation prompt

```text
Create one transparent sprite production sheet for FINAL FANTASY: THE HUMMING CRYSTAL, exactly one action: Miren Quick Hit v01. Use the attached Miren Jump pose sheet as the identity reference. Miren is a brash young male Spearbound with short messy pale hair, a pale face, charcoal and oxblood-red armor, slate leg armor, a torn shouldercloth, and a spear shaft that grows directly from his RIGHT forearm with no gripping hand and no separate weapon. He faces screen-left and hovers just above the ground or balances on tiptoe. Preserve the reference's chibi proportions, head shape, body volume, palette mood, and dark gothic horror tone.

Draw a clean 4 columns by 2 rows sheet of eight complete, distinct, left-facing action key poses, one figure per equal cell, consistent scale and registration, ample transparent padding, no effects mixed into actor cells. Pose order: 1 hover-ready with spear-arm low; 2 anticipation drawing the fused spear-arm back and compressing the body; 3 deeper coil with free arm counterbalancing and cloth lag; 4 short forward hover-dash with torso leading and spear aligned; 5 fully extended precise spear-arm jab, readable silhouette; 6 contact brace with shoulder compressed and knees tucked, spear remains anatomically fused; 7 recoil with cloth and hair continuing forward; 8 controlled recovery to hover-ready. Keep head and torso volume consistent. Make the preparation, contact, recoil, and recovery unmistakable. Do not merely slide one drawing. No text, numbers, borders, labels, ground, shadow, checkerboard, glow, camera shake, extra limbs, extra spear, or detached hand.

Pixel-art treatment: crisp hand-placed 16-bit SNES / Final Fantasy Record Keeper style, 1-native-pixel near-black outlines, compact deliberate clusters, sparse internal dithering, roughly 20 to 24 colors, oxblood red as the only saturated costume color, light from upper left. True transparent background. Large authored canvas is acceptable, but keep each cell equal and every pose complete.

Create a second transparent pixel-effect production sheet for the same single action. Draw eight equal cells in a 4 columns by 2 rows layout, each containing one distinct stage of the same compact leftward spear-thrust effect. Use a thin ivory wound-thread, oxblood and muted violet compression arcs, a small broken clock-needle motif communicating a two-slot CTB delay, and restrained splinters. Stages: faint draw-back arc; compressed ring; narrow streak; longer thrust trail; compact contact star; broken circular turn marker; short residue; final incision stitch. Keep one consistent root and purposeful progression in size and brightness.

Use crisp 16-bit pixel clusters, 12 to 16 effect colors, true transparency, no blur or gradients in the pixel layer. No actor, target, text, numbers, borders, background, large explosion, yellow fire, or camera flash. Smooth light will be authored separately and must not be baked into the sheet.
```

## Exact build contract

Actor source is cleaned into a 384x192 atlas, 4x2 cells of 96x96, pivot (48,87), no gutters or margins, facing left. Effect source becomes 512x256, 4x2 cells of 128x128, pivot (64,64). Top-left origin. Pixel alpha is 0 or 255. Actor/effect palettes are shared within each sheet. The scene is 384x216 and displays at exact 1536x864 nearest-neighbor for pixel layers.

The browser player uses manual replay only. Gameplay is one-shot. Pause freezes time. Half speed scales elapsed playback time. Replay clears cue history and resets every actor/effect. Seeking samples visual state and disarms passed cues without dispatching gameplay. The Delay cue fires exactly once at 1100 ms during forward playback.

The target is secondary placeholder context, reused unchanged and labelled outside usable art. The only smooth layer is a restrained contact light authored at 768x432 with continuous alpha and linear filtering. It is composited separately from binary-alpha pixel assets.

## Actual validation

`validation.v01.json` records the real output checks and hashes. Programmatic checks pass for atlas geometry, row-major rectangles, pivots, binary alpha, timing totals, one gameplay cue, terminal cleanup, replay/reset/seek behavior, exact 4x replication, ORA reopening, and movie decode. Dark and pale contact stills were inspected. The first pass was revised for target occlusion and spear-to-recoil registration.

Continuous normal and half-speed live playback was unavailable, so this remains an incomplete visual-review draft. It is not artistically approved. The standalone preview does not apply CTB delay and is not engine-tested.
