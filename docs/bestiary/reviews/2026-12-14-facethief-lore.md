# Face Thief lore refinement, 2026-12-14

## Source and reconciliation

- Default branch: `ccr-d8829a5a-ays4x1`, commit `98dd195aeba2c73e7c2726251a20ee7966f413a1`.
- Newest tracker: PR109 head `9139947d6bfeaf5b87f6845621722b0a45581443`, generation 29 / revision 61. It supersedes PR106 28/59, PR103 27/57, PR100 26/55, PR97 25/53, PR94 24/51, PR91 23/49 and default 22/47.
- All open PRs 89 through 110 inspected by current head and file list. PR97/100/103/106/109 carry independent lore changes and shared tracking files. PR103/106/109 also touch boss lessons. Party artwork including PR107/108/110 does not change Face Thief assets or lore. No duplicate Face Thief lore delivery found.
- Branch starts at current default. Only queue metadata is carried from the newer heads; unrelated unmerged implementation is not copied. Merge future viewer changes by entry and retain each dated lesson and review. Reconcile the queue by generation, revision and task history, not whole-file replacement with an older head.
- All 30 prior task records, blocker reasons and delivery references are retained unchanged. B001/B002 historical tracker labels are inherited, not new claims that those tasks merged or passed visual review. B020 remains pending visual review.

## Refreshed audit and selection

There were no actionable pending tasks. Generation 30 adds B031, one concrete lore correction. Fresh loader counts are 45 enemies, 37 encounters, 22 viewer rigs, 88 clips and six battle mappings. [Inventory](2026-12-14-inventory.json) records all current viewer lore, rig/clip metadata, decoded sheet sizes/hashes and open PR file lists.

| Category | Evidence and disposition |
| --- | --- |
| Image assets | All 22 viewer sheets decode. Face Thief sheet visually inspected, retaining stitched body, blank head and removable features. Existing attachment notices alone do not prove bad art. No pixel edits justified by this bounded pass. |
| Animation | Existing 88 clips and checks reviewed. Face Thief Creep, Stare, Steal and Return code inspected. No animation edited or playback approved. |
| Skeleton rigging | Current rigs and six battle mappings checked. Face Thief uses separate feature bones; this technical fact belongs in a comment. Prior integration and attachment blockers remain. |
| Enemy AI | Current scripts, queued implementation history and behavior regressions checked. Face Thief's actual Stare, phase targeting and heal-plus-hit counterplay inspected. No fresh correctness defect selected and no balance change made. |
| Lore | All 22 viewer descriptions read, with unmerged lore deliveries excluded from duplicate work. Face Thief has a confirmed authoring-language defect and omits its Chapter 18 personal threat. This is a feasible player-facing improvement independent of B020. |

This is a bounded current-source audit, not a visual certification or proof that every remaining entry is defect-free. Six blocked tasks remain: B004/B005/B006/B008 need visual/integration validation, B010 needs the finale design decision, and B011 needs encounter capabilities. Their detailed original reasons remain in the tracker.

## Defect and implementation

Before: "A stitched girl with a blank head. Her eyes, nose and mouth are borrowed, and each is its own bone so she can take them off."

After: "A stitched girl with a blank head takes faces from the sleepers in Ostrel's empty houses. Her eyes, nose and mouth are borrowed. Now she wants Kiri's face."

The viewer now conveys the documented setting and threat in plain present-tense prose. The feature-bone detail remains in a non-rendered comment. Chapter 18 and the Face Thief spec support every added story fact. The separate revelation about Kiri is not repeated. No origin is invented. Assets, atlas geometry, rigs, clips, battle scripts, combat values and the B020 warning are unchanged.

## Validation and limits

- Exact text assertion passes through `loadViewer()` executing the actual viewer script.
- `tools/check.sh` passes: data integrity, 17 behavior regression programs, generated-reference freshness, 5,368 animation poses across 88 clips, six viewer/battle rig comparisons, authoring checks and 185 smoke battles. See [transcript](2026-12-14-checks.txt).
- Two existing documented drift warnings and 16 attachment review notices remain. They are not new failures or visual approval.
- `node tools/animation-check/browser.js` attempted and failed at Chromium launch: missing `chromium_headless_shell-1234/chrome-headless-shell-linux64/chrome-headless-shell`. No live browser, normal/slow playback, layout approval or art approval is claimed. Draft delivery preserves those limits.
- Generated reference is current; no changed combat numbers require a simulator baseline update.
- Final diff and retained task-history equality checked before delivery.

## Delivery

Branch: `bestiary/2026-12-14-facethief-lore`.
Implementation commit: `e8428f481ce8588acf517c3a6f36651606ebf96b`.
Draft PR: https://github.com/dann3wman/JRPG-Ito/pull/111.

B031 is delivered for review, not merged or fully accepted. Actionable pending: **0**. Blocked: **6**. Next: editorial/browser acceptance when feasible, then reevaluate current sources and PR heads before selecting another independent refinement.
