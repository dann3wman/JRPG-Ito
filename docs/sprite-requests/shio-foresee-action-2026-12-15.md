# Shio: Foresee action v01

2026-12-15, America/New_York. Exactly one new battle action: Shio's established Seer command Foresee. It costs 8 MP with Delay 3 in the current combat data and removes the next Lost Turn. This package adds presentation only and does not change those rules.

[Playable package](../../assets/party-fx/shio-foresee-v01/README.md) | [Player](../../assets/party-fx/shio-foresee-v01/shio-foresee.v01.html) | [MP4](../../assets/party-fx/shio-foresee-v01/shio-foresee.v01.mp4) | [Timeline](../../assets/party-fx/shio-foresee-v01/timeline.v01.json) | [Validation](../../assets/party-fx/shio-foresee-v01/validation.v01.json)

## Purpose and selection

Foresee is a core, targetless Seer defense command that had rules and character direction but no action package or open implementation PR. It fills turn-order defense coverage without duplicating Shio Blink/Shell, Spiral Cut, Cure, Counter-Melody, Cover or the recent physical attacks. Scope is one cast: preparation, eye alignment, broken-turn omen, one Lost Turn response, residue and recovery.

## Sources and continuity

- Confirmed identity: embedded Shio portrait and static sprite from the current default branch. Pale face, grey-blue hood and wrapped robes, no weapon, eyes on hands and hood lining.
- Confirmed behavior: current design/game data says Foresee removes the next Lost Turn. No target and no invented damage response.
- Reference clips freshly sampled: `20150123_OIw2mFut1No.mp4` for distributed motes, hold and convergence; `20150123_0qY82e8qugk.mp4` for readable support buildup and battlefield-scale light. The other three supplied clips were sampled for action scale and recovery pacing.
- Continuity inspected: Miren recovery bridge v01, Natsu Halo Glance v01 plus repository Halo Glance v02, current animation-review rotation, current open PRs, and historical Spiral Cut references. These are references, not proof of implementation. The separate review work remains unchanged.

## Confirmed implementation

Scene is 384x216 native and 1536x864 output. Shio uses eight new 96x96 cells in a 384x192 atlas. The omen uses eight new 128x128 cells in a 512x256 atlas. Both are crisp binary-alpha layers, source-over, nearest filtered and previewed at exact 4x. A 768x432 continuous-alpha light uses linear filtering and rear source-over plus front screen composition. Complete geometry, tracks, layer order, pivots, bounds, palettes, events and terminal cleanup are machine-readable in `timeline.v01.json`.

## Copy-ready creation prompt

```text
Create exactly one new battle action named Shio: Foresee for FINAL FANTASY: THE HUMMING CRYSTAL. Preserve the established pale young woman Seer in grey-blue hooded wrapped robes, her dark hair, pale face, no weapon, and small eyes on her hands and hood lining. Use crisp 16-bit JRPG pixel treatment with controlled cool grey-blue, bone, dark plum and muted mauve colours, one-native-pixel outlines where appropriate, deliberate clusters, sparse dithering and true transparency. Do not smooth the actor or crisp effect art.

Generate two transparent 4-column by 2-row source sheets. The actor sheet must contain eight consistent full-body keys facing screen-left on one foot baseline: guarded ready with eyes closed; calm inhale as hood eyes open; hand to sternum; palm turning outward; strongest activation with palm eye wide and every eye aligned screen-left; sustained focus with robe follow-through; controlled recoil; recovered guard. Keep identity, costume, head, shoulders and body volume consistent. Use meaningful gesture and cloth changes, not rigid translations.

The effect sheet must contain eight distinct drawings of a bone-ivory lidless clock-eye omen with eight tick marks and one black-violet broken Lost Turn tooth: separated ticks and slit; partial eye-clock; tooth caught; full omen; tooth torn free toward screen-left; missing-tooth hold; collapsing eye with fragments; last ticks. No text, UI, characters, generic circle or soft glow inside this crisp layer.

Clean and register the generated sheets into a 384x192 actor atlas with eight 96x96 cells and a 512x256 effect atlas with eight 128x128 cells, zero gutters and margins, top-left origin, row-major order, actor pivot (48,86), effect pivot (64,64), binary alpha and shared sheet palettes. Assemble a 4.2-second 60 fps one-shot at 384x216 native scene size and 1536x864 output. Place Shio's feet at (278,180) and the omen at (164,108). Use preparation, buildup, catch, activation, residue and recovery. Fire one lost_turn_removed cue at 2100 ms. Show a minimal turn-order rail response but do not change combat logic. The omen and light must clear, Shio must return to guard, and the review-context removed turn must remain visible at the terminal frame.

Keep optional smooth light separate at 768x432 with continuous alpha, linear filtering, rear source-over and restrained front screen blending. Export layered OpenRaster sources, native atlases, exact 4x nearest previews, a labeled review sheet outside import cells, timeline/import JSON, a self-contained player with replay/pause/normal/half/light/dark/seek, APNG, GIF, MP4, README and actual validation. Replay resets all actors, effects, response state and cue history. Seeking never emits gameplay events. Do not claim artistic approval or engine integration from dimensional checks.
```

## Status

Generated/built, exported and technically checked. The self-contained player was played continuously at normal and half speed on both dark and light backgrounds. Preparation, activation, Lost Turn response, residue and recovery remained readable without accidental jitter, pose pop, clipping or effect-anchor drift. Pause, replay reset and seek-without-events also passed. No post-playback art correction was needed. Not artistically approved and not engine-tested. Missing format: Aseprite source; real layered OpenRaster files are supplied instead.
