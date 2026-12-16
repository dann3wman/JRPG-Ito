# Kugai Cover v01 implementation brief

Date: 2026-12-13 America/New_York  
Scope: exactly one new battle action  
Purpose: make Kugai's existing next-hit protection rule readable before the protected ally is attacked

## Decision

Cover is established in the design doc and prototype, is used by Kugai's role test, and had no repository action package or open animation PR when selected. The current default branch already had Provoke and Protect packages. Open animation PRs covered Goku Howl, Ren Quick Shot, Miren Quick Hit, Tetsugi Counter, Sayo Counter-Melody, and Fuyori Esuna, so those actions were excluded.

Confirmed before build: Kugai is a left-facing Void Knight with a tower shield, broad sword, blood-red trim, and a featureless black face void. Cover targets one ally and halves that ally's next hit. The installed Kiri sheet provides supporting idle and hurt drawings. The current Miren recovery bridge and Natsu Halo Glance files are specifications only. The latest animation review record is a Kuro Drain canonical-delivery correction, not approval of this action.

Authored choices implemented: 8 new Kugai keys, 8 new ward/contact keys, a separate smooth oxblood glow, a 3800 ms preparation-to-recovery timeline, one Cover activation cue, and one preview-only impact used to show Kiri's protected response. The preview strike changes no HP, Stress, status, or combat balance.

## Geometry and layers

Actor atlas: 4 columns × 2 rows, 96 × 96 cells, 384 × 192, zero gutters/margins, pivot `(48,86)`. Ward and glow atlases: 4 × 2, 128 × 112 cells, 512 × 224, pivot `(64,56)`. Scene: 384 × 216 native, 1536 × 864 output, top-left origin, baseline y=180. Pixel layers use nearest filtering and exact 4× previews. Glow uses continuous alpha, linear filtering, and screen compositing as a separate layer.

Compositing order: battle background, reused Kiri target, smooth ward glow, new Kugai actor, crisp ward, target flash, preview labels. Pixel import cells exclude labels, borders, guides, and background.

## Reference use

All five supplied clips were freshly sampled from their stated action windows. The two movement clips informed anticipation, cross-field direction, impact overlap, and recovery. The apparition and convergence clips informed a small cue that grows into a complete form and then releases. The party light clip informed protection that connects to its recipient without obscuring the party. No menu time, source palette, source actor, or exact timing was copied.

## Complete copy-ready creation prompt

Create exactly one battle-action art set for FINAL FANTASY: THE HUMMING CRYSTAL: Kugai's Cover v01. Use the supplied current Kugai battle sprite as the exact identity, scale, costume and left-facing reference, and his portrait only for the faceless black-void helmet identity. Deliver two transparent 1536 × 1024 source sheets, each arranged as a strict 4 columns × 2 rows grid with generous empty spacing and no borders, labels, shadows, ground, UI or extra figures.

Sheet 1 contains exactly 8 full-body Kugai drawings. Style them as crisp hand-placed 16-bit JRPG pixel art at FFRK/late-SNES scale, suitable for reduction into 96 × 96 native cells. Use deliberate 1-native-pixel dark outlines, compact clusters and a controlled muted charcoal, bone and blood-red palette. Keep the same body volume, helmet, tower shield on the left arm, broad sword in the right hand, red trim, and smooth pure-black featureless face void in every pose. Face screen-left. Keep shield size and helmet silhouette consistent. The unique drawings are: KC01 guard-ready, shield low and sword back; KC02 notice the threatened ally screen-right, shoulders turn and knees compress; KC03 pivot, shield sweeps behind him and cloth lags; KC04 cross-step, body lunges right while still facing left, shield broadside; KC05 full interception, a wide planted brace with shield between an incoming hit from screen-left and the ally behind him; KC06 impact compression, shield and shoulders absorb one blow while knees bend; KC07 rebound with one small shield overshoot and trailing cloth; KC08 controlled recovery toward guard-ready. Make complete drawings with genuine articulation and secondary cloth motion, not rigid translations. Add no effects, particles, face features, separate weapon, blur or antialiasing.

Sheet 2 contains exactly 8 effect drawings suitable for reduction into 128 × 112 native cells. Draw a hollow arched ward shaped like Kugai's empty helmet in profile, built from bone-ivory cracks, a black interior void and restrained blood-red eye-shaped rivets. Keep its crisp pixel core readable, with modest translucent oxblood/violet light allowed around it. Do not draw an actor, holy cross, gold light, rainbow, generic bubble or random particle field. The unique drawings are: KE01 two small ivory points wake near the shield edge; KE02 points connect into a thin incomplete arch; KE03 arch expands toward the ally; KE04 helmet-shaped ward closes around a narrow black hollow; KE05 a sharp ivory fracture and compressed red crescent strike from screen-left; KE06 the fracture forks around the hollow; KE07 cracks loosen into short drifting fragments after the crescent passes; KE08 three falling fragments and a faint hollow outline remain. Make the form change deliberately in size, brightness and rhythm from buildup through impact, residue and cleanup.

Use true transparency, not a painted checkerboard or matte. Keep every figure/effect wholly inside its cell region. Do not add unrequested typography or another action.

## Status at publication

The package records reference availability, specification, generation/build, export and technical validation separately. Artistic approval requires an explicit reviewer decision. Engine-tested requires actual battle-engine playback and event integration. The standalone HTML scene is a playable test, not engine integration.
