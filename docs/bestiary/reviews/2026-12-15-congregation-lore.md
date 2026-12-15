# Congregation lore refinement, 2026-12-15

## Source identity and reconciliation

Default branch `ccr-d8829a5a-ays4x1`, commit `98dd195aeba2c73e7c2726251a20ee7966f413a1`. Latest tracker is PR111 head `6a1e4297fd11d143ccf909fa4fe4e0398cb9da86`.

PR111 30/63 supersedes PR109 29/61, PR106 28/59, PR103 27/57, PR100 26/55, PR97 25/53, PR94 24/51, PR91 23/49 and default 22/47. Preserve all 31 prior tasks exactly. Import queue metadata only, not unrelated unmerged implementation. Reconcile shared viewer entries, README, queue and dated lessons during integration. Historical labels are inherited, not new merge or acceptance claims.

Current heads and file lists of all open PRs 89 through 114 inspected. PR97/100/103/106/109/111 contain independent lore and shared tracking edits. PR103/106/109/111 also update boss lessons. New PR112/113/114 concern party animation, without Congregation overlap. All 31 prior task records and blocker reasons retained unchanged; B001/B002 inherited labels do not constitute new merge claims. B015 remains pending visual review.

## Refreshed audit

No actionable pending task remained. Generation 31 adds B032. Fresh counts: 45 enemy records, 37 encounters, 22 viewer rigs, 88 clips and six battle rig mappings. See [inventory](2026-12-15-inventory.json), including all current viewer lore, rig/clip metadata, decoded sheet hashes and current open PR file lists.

| Category | Finding |
| --- | --- |
| Images | All 22 sheets decode. Congregation sheet inspected: fused crowd, separate heads, poles and girl banner match the retained identity. No image edit selected. |
| Animation | Current clip inventory and continuity checks reviewed; Waiting, Stare, Murmur and Confuse source inspected. No playback acceptance claimed. |
| Rigging | Existing rig metadata and battle mappings inspected; attachment notices alone are not defects. Existing visual/integration blockers retained. |
| Enemy AI | Existing behavior regressions and task history reviewed. Actual Congregation stare, damage gate, critical/Limit retargeting and split inspected. B015 is delivered, not eligible for reimplementation. No balance lever changed. |
| Lore | All 22 descriptions read and open lore deliveries excluded from duplicate work. Congregation's visible authoring jargon and missing Natsu threat are directly supported defects with a small independent fix. |

This bounded source audit is not a full visual certification. B004/B005/B006/B008 retain visual/integration blockers; B010 retains the finale-design dependency; B011 retains encounter-capability dependencies. No completed task was recycled.

## Concrete change

Before: "A crowd that moves as one body under a banner of the girl they are waiting for. Every head is its own bone, so they bob and turn out of step."

After: "The crowd that wanted Natsu burned has grown together in the square where she speaks. Beneath a banner of the girl, it moves as one body. It is still staring at her."

The source comment retains the independent head-bone detail. Chapters 17 and 21 and the boss spec support the hostility, square and stare. Existing art and lore support the banner. The description does not invent a cause for the fusion or reveal the three-Face phase change. No image, atlas, bone, animation, combat rule or value changed.

## Validation and limitations

- Exact text assertion passes through `loadViewer()` executing the real viewer script.
- `tools/check.sh` passes: 17 behavior regression programs, data integrity, reference freshness, 5,368 sampled poses across 88 clips, six battle-rig parity comparisons, authoring checks and 185 smoke battles. [Transcript](2026-12-15-checks.txt).
- Two existing documented drift warnings and 16 attachment notices remain. No new balance numbers require a baseline refresh; generated reference is current.
- Browser check attempted and fails at launch: missing `chromium_headless_shell-1234/chrome-headless-shell-linux64/chrome-headless-shell`. Browser layout, normal/slow playback and art approval are not claimed. Editorial acceptance remains outstanding.
- Final diff and exact equality of all 31 retained task records checked before delivery.

## Delivery

Branch: `bestiary/2026-12-15-congregation-lore`.
Implementation commit: `2fef15bc926740903e6874d1769e7f1ade722780`.
Draft PR: https://github.com/dann3wman/JRPG-Ito/pull/115.

Delivered for review, not merged or fully accepted. Actionable pending: **0**. Blocked: **6**. Next: editorial/browser acceptance when feasible, then reevaluate current sources and open heads for the next justified independent task.
