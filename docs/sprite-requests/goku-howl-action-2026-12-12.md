# Goku: Howl battle action v01

## Purpose and scope

Build exactly one new action: Goku's established Howl ability, an all-enemy Attack Down. Goku draws breath, releases a spectral jaw across three target placeholders, holds the weakening collar through one status cue, then recovers and clears. The package is standalone and must not change combat balance, status duration, other actions, portraits, or the separate animation-review task.

This is useful now because the repository has Goku identity art and a Quake package, but no built Howl. Recent open PRs already cover other party actions and review corrections. Howl adds a missing non-damage group debuff without repeating Spiral Cut or Cure.

## Confirmed references and dependencies

| Item | Status |
| --- | --- |
| Current Goku identity, cast and design docs | Inspected and used for costume, scale and horror tone. |
| Open PRs and recent commits | Inspected. No equivalent Goku Howl package found. Sayo Haste review PR #104 preserved. |
| Miren recovery bridge and Natsu Halo Glance records | Read as continuity specifications only. Halo Glance v02 remains the later repository record. |
| Current animation review rotation | Read as separate review work, not implementation proof. No review-task file is modified here. |
| Five supplied FFRK clips | Fresh action-window samples inspected for buildup, area coverage, layering and cleanup. Footage is not committed. |

The only reused raster is `target-context.png` from Goku Quake v01. It is secondary battle context, displayed three times and visibly labelled as placeholders. All principal Goku and Howl art is new.

## Implemented contract

Native scene 384x216, output 1536x864, top-left origin, baseline 180, safe bounds x8..375/y8..207, Goku feet (280,180), left-facing. Actor atlas 384x192, 4x2, 96x96 cells, pivot (48,86), zero gutter and margin. Effect atlas 512x256, 4x2, 128x128 cells, pivot (64,64), zero gutter and margin. Three target feet: (88,180), (120,164), (152,180).

Pixel layers are binary alpha, source-over, nearest filtered and previewed at exact 4x. Smooth light is separately authored at 768x432, continuous alpha, screen blended, linearly filtered and scaled 2x to output. Order: background, rear light, pixel actors/effect/status, foreground light.

There are eight unique Goku drawings and eight unique apparition drawings. Runtime only translates the effect, eases one deterministic target-group recoil and fades the separate light. Total is 4200 ms, no gameplay loop. Cues: breath 700, howl 900, attack_down 1900 exactly once, effect_clear 3300, action_complete 4200. The cue documents the canonical rule, attack -20% for three target turns, but the standalone preview does not apply it.

## Complete copy-ready creation prompt

```text
Create exactly one new playable battle action for FINAL FANTASY: THE HUMMING CRYSTAL: Goku's HOWL. Preserve the established dark gothic horror identity. Do not add another action, portrait, full character set, scenery or gameplay balance change.

Create two transparent PNG source sheets.

SHEET A: eight cohesive 16-bit JRPG pixel-art Goku action keys. Goku is a calm young woman with dark windswept hair, an earth-toned hooded cloak with layered hems, leather wraps, small bones on cords, whistle at belt and one oversized furred claw. Face LEFT. Controlled moss-brown, charcoal and old-ivory palette, hand-placed stepped clusters and one-native-pixel-looking dark outlines. Transparent 1536x1024 canvas, exactly four columns by two rows, eight equal 384x512 cells, no gutters, margins, labels, borders, effects, scenery or extra figures. Same scale in every cell, soles at local y450, body about 360px tall, head, torso volume and planted feet registered. Draw: 1 ready; 2 draw breath with compressed torso; 3 open chest and spread hands; 4 release howl with forward lean; 5 widest controlled howl apex with hair and cloak follow-through; 6 sustain with smaller secondary cloth wave; 7 exhale recoil; 8 settle to exact ready footprint. No blur, antialiasing, text, shadow, glow or Dragon Ball imagery.

SHEET B: eight cohesive 16-bit pixel-art Howl apparition keys. Dark plum-grey contours, bruised mauve interiors and sharp old-ivory highlights. The effect grows from a compact throat-knot into a huge spectral beast jaw, crosses the enemy group as pressure bands, closes into a weakening collar, cracks and leaves dying motes. Transparent 1536x1024 canvas, exactly four columns by two rows, eight equal 384x512 cells, no gutters, margins, labels, borders, actors or scenery. Use one consistent source scale and attachment origin local (192,256), all art within x32..352/y56..456. Preserve actual size progression. Draw: 1 small breath knot; 2 small opening jaw; 3 growing jaw with ivory inner incision; 4 full apparition apex with curling mane; 5 crossing pressure bands; 6 closing weakening collar; 7 broken collar with three downward chevrons; 8 sparse residue. No blur, baked smooth halo, floor, random particle cloud or repeated drawing.

Clean both sheets to binary alpha and controlled sheet-wide palettes with nearest-neighbor sampling. Actor output is 4x2 96x96 cells, atlas 384x192, pivot (48,86). Effect output is 4x2 128x128 cells, atlas 512x256, pivot (64,64). Preserve the effect sheet's common scale. Assemble a 384x216 top-left-origin scene, baseline 180, Goku feet (280,180), left-facing. Use three visibly labelled secondary target placeholders. Pixel layers render at exact 4x nearest-neighbor. Optional light stays separate at 768x432 with continuous alpha, screen blend and linear filtering.

Use all 16 unique drawings. Runtime may translate the apparition, ease a deterministic target-group response and fade only smooth light. Do not crossfade or rescale unrelated pixel drawings, add random shake or mutate combat state. Total duration 4200ms. Report attack_down exactly once at 1900ms, described as attack -20% for three target turns. Clear temporary visuals by 4200ms.

Export generated originals, editable ORA, clean native atlases, exact 4x previews, labelled review sheet, JSON timeline, renderer source, self-contained HTML, APNG, GIF and MP4. HTML needs replay, pause, normal/half speed, light/dark backgrounds and non-event seeking. Replay resets all actors, effects, response and cue history. Validate actual dimensions, rectangles, order, anchors, safe bounds, alpha, palettes, duration, cue count, terminal cleanup, exact 4x, decoded output and browser controls. Keep artistic approval and engine testing separate.
```

## Outputs and acceptance status

The actual package is [`assets/party-fx/goku-howl-v01`](../../assets/party-fx/goku-howl-v01/README.md). It contains generated sources, editable art, native and review assets, machine timeline, renderer/player source, HTML, APNG/GIF/MP4 and actual validation. The package is built, exported and technically checked. The published player ran to completion at normal and half speed; pause, seek, replay and both backgrounds were exercised. Artistic approval and engine integration remain open, so status is draft.
