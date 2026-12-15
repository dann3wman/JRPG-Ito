# Sayo: Quick Song v01

## Purpose and scope

Quick Song is an established core Songweaver action and has no current action package. It is useful now because the Hound encounter explicitly expects it, while existing Sayo Haste, Silence and Counter-Melody work covers different actions. This build keeps exactly one action in scope and visualises the current three-slot implementation without changing its balance.

Sayo prepares with a breath and chest gesture, opens the song, releases a three-hook cadence toward an ally, visibly advances that ally's turn token, then lets the note fragments and light clear before returning to ready. The ally and queue are review context, not import art or engine integration.

## Sources and continuity

Confirmed references inspected: current cast JSON, extracted Sayo sprite and ink portrait, Sayo Silence and Haste packages, current default branch, open animation PRs, current Character Animation Review rotation, Miren Recovery Bridge, Natsu Halo Glance v01 and repository Halo Glance v02. The five supplied FFRK clips were freshly sampled in this session for buildup, layered activation, target response, residue and recovery. No clip is committed.

The new action preserves Sayo's wavy silver-white hair, pale blue and white high-collared choir dress, tuning-fork chain and two following pale choir faces. It does not modify the separate Sayo Haste or Counter-Melody work. The design document's older two-slot wording conflicts with current code and reference data; this standalone preview follows the current three-slot behavior and does not resolve that repository question.

## Dimensions, registration and layers

- Actor: 384x288 atlas, 4x3 cells, 96x96 each, zero gutters/margins, pivot `(48,86)`, 8-pixel safety inset, fixed world feet `(280,180)`.
- Effect: 512x256 atlas, 4x2 cells, 128x128 each, zero gutters/margins, pivot `(64,64)`, 8-pixel safety inset, runtime path from `(248,118)` toward the ally.
- Scene: 384x216 native and 1536x864 output, top-left origin, baseline 180, safe scene bounds `(8,8)` through `(375,207)` inclusive.
- Crisp layers: stage, ally context, Sayo, cadence and queue token, binary alpha, source-over, nearest filtering, exact 4x preview.
- Smooth layers: 768x432 resonance light and motes, continuous alpha, linear filtering, source-over and restrained screen composite at 2x into the 4x output.

## Drawn timing and runtime choreography

The actor atlas has twelve unique drawings: ready, inhale, hand to chest, opening note, open hand, sustain, vocal apex, release, soften, breath out, lower hands and settle. Drawn holds plus the final ready exposure total 4200 ms. The effect atlas has eight unique drawings from breath curl through last note, exposed from 850 to 3050 ms.

Runtime translation eases the cadence left across the battlefield. At 2100 ms one `quick_song_pull` cue fires and the ally review token moves from x129 to x69, exactly three 20-pixel slots. The ally rises three pixels and settles. The token remains in its advanced terminal hold; replay restores it and all other state. Seeking never dispatches events.

## Complete creation prompt

Use case: stylized-concept. Create one transparent production sprite sheet for Sayo performing exactly ONE battle action, QUICK SONG, for a dark gothic 16-bit JRPG. Preserve a young woman with soft wavy silver-white hair, pale blue and white high-collared choir dress, dark belt, dark stockings and boots, and a tiny tuning fork on a chain. One or two faint pale closed-eye choir faces must float behind her shoulders in every frame. She faces screen-left in every frame. Exactly 4 columns by 3 rows, twelve clearly separated full-body poses, equal-size cells, transparent background, no labels, borders, scenery, effects or musical notes. Crisp hand-placed-looking 16-bit pixel art, controlled ivory, pale blue, slate and muted mauve palette, one-native-pixel-looking dark contours, no antialiasing, blur, gradients or hatching. Pose order: planted ready; inhale; hand to chest; mouth opening; open hand left; stronger sustain; vocal apex; release; soften; breath out; lower hands; settled ready. Keep both feet consistently planted and maintain body volume, face, costume, hair mass and ghost-face scale.

## Actual output and status

The package contains original generated source PNGs, cleaned native atlases, exact 4x atlases, layered ORA files, labelled review sheet, timeline JSON, self-contained HTML player, MP4/APNG/GIF and actual validation results. Technical validation passes. Browser playback review and any resulting revisions are recorded in the validation file. This branch is a review draft, not artistic approval or engine integration.
