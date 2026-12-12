# Sayo Haste v02: fork continuity repair

Partial correction, not an artistic pass. Sixteen pixels restore separate readable fork prongs in SH07, SH09 and SH10. Hands, wrist positions, all other pixels and the 4600ms timing are preserved. All12 before/after poses and fork crops were inspected.

Source: `assets/party-fx/sayo-haste-v01/sayo-hastecast.v01.png` at `98dd195aeba2c73e7c2726251a20ee7966f413a1`, SHA256 `184c1fec56810ab43911fa528b93ed67d1bb060b8af707b03abc2a85be37670d`. This matches the hash recorded in the prior Library review. No native Haste source was resolved there; Sayo Silence is a different sheet. Prior Haste PR69 is merged, so this new review has its own branch. Open Counter-Melody PR93 is untouched.

## Outputs and import

- Native `sayo-hastecast.v02.png`, editable three-layer `sayo-hastecast.v02.ora`, exact nearest-neighbour `sayo-hastecast.v02.4x.png`, labelled `sayo-haste.review-4x.png`.
- `timeline.v02.json`: 384x288 atlas, twelve96px cells, row-major SH01..12, pivot48,86, eight-pixel safe inset. Actor path points to v02; unchanged effect atlas has a repository-relative reference. Source cues, holds and one-shot policy are unchanged.
- `haste.before-after.normal.gif` and `.slow.gif`: original on left, corrected on right, all13 exposures,4600/9200ms. GIFs repeat only for review.
- `build.py` verifies the original SHA256, applies the16 recorded pixel changes, patches existing ORA layers, rebuilds previews from the reopened output PNG and checks exact decoded pixels/delays.

From repository root: `python assets/player-sheets/sayo-haste-v02/build.py`. Originals remain at their existing paths and in Git history. This is a standalone actor correction; v01 scene movies/embedded HTML and battle imports do not automatically load it. Use the supplied timeline for the versioned actor, and retain the existing effect source. No new effect atlas was selected or edited.

## Validation and limits

Asset checks pass: same cell geometry/order/count,8px padding, unchanged measured bounds,24 original colours, binary alpha, no resampling or antialiasing, identical feet and unedited pixels, ORA recomposition, exact4x, all13 GIF exposures and authored delays. `tools/check.sh` passed with existing design-data warnings and unrelated creature attachment advisories. See `repository-checks.txt` and `validation.json`.

Original and revised normal/slow browser playback was sampled. The published side-by-side exports show the corrected SH07/09 prongs; SH10 was checked in enlarged stills. These samples do not establish a complete continuous motion-quality pass. Full continuous motion approval, broader head/hand/choir-face continuity, actor/effect composition and engine compatibility remain incomplete. Keep the PR draft. No polished-animation pass is claimed.

## Saved outputs

- [build.py](https://chatgpt.com/library?file_id=libfile_fde3_f-7ac3d2debd108191b83896b49f278dd4_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [sayo-hastecast.v02.png](https://chatgpt.com/library?file_id=libfile_fde3_f-4785d40e0f8881918b98b432f3c59bfa_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [sayo-hastecast.v02.ora](https://chatgpt.com/library?file_id=libfile_fde3_f-6552f03163d0819192adf48b1058424a_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [sayo-hastecast.v02.4x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-7dabafecaa7c8191a5823d4d1f83fa35_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [sayo-haste.review-4x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-da687055aacc8191a2bc3bbf90894544_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [haste.before-after.normal.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-a71b714a17a48191a20757a4d3c45ca0_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [haste.before-after.slow.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-378e756c008c8191918d6ee4a242d20a_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [timeline.v02.json](https://chatgpt.com/library?file_id=libfile_fde3_f-402d381cae3881919ecb2be7f5c40bdd_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [validation.json](https://chatgpt.com/library?file_id=libfile_fde3_f-fb4642332300819188409d29ecc30e3e_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [repository-checks.txt](https://chatgpt.com/library?file_id=libfile_fde3_f-65df567d0f1c8191a504488b5485dff5_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)

## Publication

[Draft PR104](https://github.com/dann3wman/JRPG-Ito/pull/104), branch `animation-review/2026-12-12-sayo-haste`, artifact commit `bea07155b13b387b7b3c48f64fb79ef19ca2b939`. Local inspected tree equals published artifact tree. Retry on this branch and PR. No merge or auto-merge.
