# Ren: Quick Shot action v01

## Purpose and selection

Build exactly one new playable battle-action preview for Ren's Quick Shot. The action is useful because the current design and prototype already define Quick Shot as Ren's zero-MP, Delay 2 light attack, but no Quick Shot action package or equivalent open PR existed on the freshly inspected default branch. It gives Ren a short low-commitment attack and avoids duplicating Delay Shot, Fire, Spiral Cut, Cure, or any open review correction.

Actual package: [`assets/party-fx/ren-quick-shot-v01`](../../assets/party-fx/ren-quick-shot-v01/README.md).

## Confirmed inputs

- Ren's role and action: `docs/design-doc.md` identifies Ren as Delayer and Quick Shot as Delay 2. `index.html` defines 0 MP, enemy target, light damage, acts again sooner, and 0.95 ATK.
- Identity: current Ren Delay Shot v02 and Ren Fire action sheets establish pale captain, wide dark hat, long charcoal coat, boots, pistol, scale, and left-facing battle silhouette.
- Continuity: Miren Recovery Bridge v01 and Natsu Halo Glance v01 are specifications only. Repository Halo Glance v02 supersedes the latter's source and masks. The current review rotation and PR #101 are separate Character Animation Review work and remain unchanged.
- References: fresh stills were extracted from all five supplied FFRK clips at the noted action windows. They inform timing, directional movement, overlap, brief target-centered holds, activation light, residue, and recovery. No footage is included.
- Status before build: reference available and action established; Quick Shot art, timeline, exports, technical checks, artistic approval, and engine integration were absent.

## Implemented scope

Preparation, compact draw, compressed aim, snap-fire, muzzle flash, needle projectile, single contact, target recoil, broken tempo-ring residue, follow-through, weapon lower, ready recovery, and terminal cleanup. One labeled context target is reused. No balance, HP, status, CTB, or engine rule changes are in scope.

New art comprises eight actor drawings and eight effect drawings. Runtime choreography translates only the projectile and target response, applies deterministic light envelopes, and changes opacity through the authored effect exposures. The actor remains planted. No camera shake, random perturbation, procedural particle cloud, or interpolated actor art is used.

## Exact contract

- Generated source: 1774x887 RGBA, four proportional columns by two rows.
- Actor import: 384x192 atlas, 4x2 cells, 96x96 cell, no gutter/margin, pivot (48,86), local baseline y86, 24 colors, binary alpha.
- Effect import: 512x256 atlas, 4x2 cells, 128x128 cell, no gutter/margin, pivot (64,64), 18 colors, binary alpha.
- Scene: 384x216 native, 1536x864 output, top-left origin, y180 baseline, safe x8..375/y8..207, Ren at (280,180), target at (104,180), facing left.
- Timing: 2800 ms one-shot at 60 fps, effects 620..1800 ms, projectile 750..850 ms, damage cue once at 850 ms, cleanup complete at 2800 ms.

Pixel layers use source-over blending, nearest filtering, and exactly 4x preview scaling. Smooth light is authored at 768x432 with continuous alpha, linear filtering, source-over rear light, and restrained screen-blended foreground light. Layer order and all rectangles, exposures, motion keys, cues, and terminal state are machine-readable in `timeline.v01.json`.

## Delivery and status

Delivered source prompts and generated RGBA, reproducible builder and renderer, native atlases, exact 4x previews, layered ORA sources, labeled review sheet, self-contained HTML player, MP4, APNG, GIF, timeline/import JSON, scene samples, tests, and actual validation results.

Reference available: yes. Specified: yes. Generated and built: yes. Exported: yes. Technically checked: yes. Artistically approved: no. Engine-tested: no.

The HTML supports replay, pause, normal/half speed, seeking, light/dark backgrounds, and cue history. Replay resets state. Seeking does not dispatch events. HTML/gameplay is one-shot; APNG/GIF are looping review derivatives. Sampled phase and background review is complete. Continuous normal and half-speed playback could not be performed in a usable graphical player, so this remains an incomplete visual-review draft.

## Complete copy-ready creation prompt

Build exactly one new Ren Quick Shot v01 battle action for FINAL FANTASY: THE HUMMING CRYSTAL. Preserve Ren's established pale airship-captain identity, wide dark hat, long charcoal coat, leather boots, left-facing silhouette and same-hand flintlock. Generate eight coherent full-body keys: ready, compact draw, compressed aim, snap-fire, recoil, coat follow-through, weapon lower, and settle. Generate eight separate effects: chamber glint, hooked muzzle flame, needle-straight ivory-violet projectile, compact contact, restrained fracture burst, broken tempo ring, collapsing ring, and final smoke hook. Clean both sheets to binary-alpha native pixel atlases, preserve controlled dark gothic palettes, register Ren on fixed feet and a stable right-body anchor, and do not blur or cross-fade pixel art. Author one 2800 ms sequence at 60 fps with preparation, action, contact, target recoil, residue, recovery, and complete cleanup. Keep it smaller and faster than Delay Shot. Pixel layers use nearest filtering and exact 4x previews. Smooth light stays separate at 2x authored resolution with continuous alpha, linear filtering, and restrained screen compositing. Export reproducible source, layered ORA, native and 4x atlases, review sheet, timeline/import JSON, self-contained player with replay/pause/1x/0.5x/light/dark/seek, rendered MP4/APNG/GIF, sampled scene stills, README, and validation. Reuse only a clearly labeled secondary target for context. Emit one damage cue but do not change HP, CTB, status, balance, gameplay code, or any Character Animation Review files. Report continuous playback limitations honestly and do not claim artistic or engine approval from technical checks.
