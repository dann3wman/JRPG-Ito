# Hundred Listeners lore · B029

2026-12-12. Branch: `bestiary/2026-12-12-listeners-lore`.
PR: https://github.com/dann3wman/JRPG-Ito/pull/106. Implementation commit: `5bd60fc26f8f904bed62406936c9b674636d78f5`. Draft, delivered for review, not accepted or merged.

## Sources and reconciliation

Code starts at current default `ccr-d8829a5a-ays4x1`, `98dd195aeba2c73e7c2726251a20ee7966f413a1`.
Latest queue: PR103 at `0bf117bfa5784e828b3329c016abebafdff1a54d`,27/57. Compared PR10026/55, PR9725/53, PR9424/51, PR9123/49 and default22/47. All28 previous tasks and blocker reasons preserved verbatim. Historical labels do not constitute new claims about B001 merging or visual acceptance.

All open PRs89-105 checked by current head and file list in [inventory](2026-12-12-inventory.json). PR97 Lamp, PR100 Grey Hound and PR103 Lake Hen edit other entries in the same viewer; those code changes and the PR103 lesson are not copied. New party work104/105 does not change this entry. Integrate independent lore changes and preserve the newest queue explicitly when reviewing these PRs.

## Defect and result

Before: “A mummified monk seated on a sealed coffin, one hand cupped to his ear, the other ringing a bell to see who answers. His jaw is hinged, so he can chant.”

After: “Beneath Varn's drill site lies a sunken monastery. A hundred monks starved themselves still to hear the Ear first. They are already dead. They are still listening. One sits on a sealed coffin, a hand cupped to his ear and a bell in the other.”

[Chapter15](../../design-doc.md) supplies the location and purpose; the [boss spec](../../bosses/listeners.md) and actual `SCRIPTS.listener` establish that they are already dead. [Glossary](../../glossary.md) distinguishes the Ear from the Hellstar/Listener. [House voice](../../style-guide.md) calls for plain, restrained fiction. This follows the project's Tombs-inspired treatment of burial: ordinary rest continues as an unresolved threat. No explanation of the Ear is invented.

The source sheet, four clips and rig were inspected. Preserve the illustrated coffin, bell and listening gesture. Move the jaw-hinge detail into a source comment. No raster, atlas, bone, clip, combat, stats or balance changes. No new baseline or generated reference content is needed. Existing B022/B023 AI fixes are not reimplemented or approved by this lore edit.

## Fresh five-category audit

The pending queue was empty, so generation28 follows a bounded current-source reassessment. Live inventory:45 enemy records,37 encounters,22 viewer rigs,88 clips and6 battle mappings. All22 sheets decoded and hashed; all22 viewer descriptions read, accounting for open lore PRs.

- Image assets: inspect Listeners sheet; retain existing art-review limitations. Attachment notices alone do not establish defects.
- Animation: current clip inventory and repository sampling checks; no new observed playback defect claimed.
- Skeleton rigging: preserve existing integration blockers, require actual visual evidence before changes.
- Enemy AI: inspect current records, task history, Abbot/Listener scripts and regression coverage. Known delivered work and open design decisions are not recycled into tasks.
- Lore: B029 has direct canonical evidence and a small independent scope. Other technical descriptions require their own canon assessment before queueing.

B029 is the sole new task and is delivered for review. Actionable pending:0. Blocked:6, retained B004/B005/B006/B008/B010/B011. Next: editorial/browser layout review for B029 and outstanding visual checks when feasible; refresh the audit before another implementation.

## Validation

Exact new text passes an assertion through the real `loadViewer()` script. Full checks are recorded in [transcript](2026-12-12-checks.txt). Final diff review confirms only one executable lore entry changes and all28 prior task records are unchanged. No balance effect is claimed.

Browser validation was attempted separately and failed to launch; see limitation below. No normal/slow playback, layout observation or art approval is claimed. The PR stays draft for editorial and browser layout review.

`tools/check.sh` passed (exit0):17 behaviour regressions, data integrity, reference freshness,5368 sampled poses across88 clips,6 battle-rig comparisons, authoring checks and185 smoke battles. Two existing Quick Song/Delay drift warnings and16 attachment notices remain. Post-documentation data-check and diff whitespace checks pass. Browser limitation: missing Playwright Chromium headless-shell executable under `/home/agent/.cache/ms-playwright/chromium_headless_shell-1234/`.
