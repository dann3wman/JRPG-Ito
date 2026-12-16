# Kuro Drain: canonical delivery review, 2026-12-13

Partial correction, not artistically approved. The merged PR72 sleeve-pixel repair was absent from the canonical action builder and playable exports. This review applies that existing correction to the actual delivery package and regenerates it. It does not manufacture a second artwork revision.

Source: default branch `ccr-d8829a5a-ays4x1`, commit `98dd195aeba2c73e7c2726251a20ee7966f413a1`. Prior review72 is merged. Kuro and Miren were tied least recently reviewed on December1; Miren has pending PR99. No pending Kuro correction was found. Sayo104 and all other pending reviews remain untouched.

The original canonical SHA256 is `37b88fd51418030b39c206e17ae83940cffec6c9e0a5de935888e03f2fad7353`. Corrected canonical, merged v02 and freshly downloaded Library v02 all match `3751321928133f775b73d5aa8974dbc4710bbce0cc198355345c3c137eba17b2`. Only KR04 cell(35,67), atlas(323,67), changes from RGBA(41,31,49,255) to transparent. Other11 cells are identical.

## Outputs

- [Corrected native PNG](../../../assets/party-fx/kuro-drain-v01/kuro-draincast.v01.png), [layered ORA](../../../assets/party-fx/kuro-drain-v01/kuro-draincast.v01.ora), [nearest4x sheet](../../../assets/party-fx/kuro-drain-v01/kuro-draincast.v01.4x.png).
- [Frame order, timing and import metadata](../../../assets/party-fx/kuro-drain-v01/timeline.v01.json), unchanged384x288,4x3 cells of96px, zero gutters, pivot48,86,8px safe padding. KR01..KR12 then KR01. Durations300/200/200/250/150/200/200/800/300/250/250/300/1200ms, total4600ms, nonloop. No timing assumptions or changes.
- [Playable HTML](../../../assets/party-fx/kuro-drain-v01/kuro-drain.v01.html), [full GIF](../../../assets/party-fx/kuro-drain-v01/kuro-drain.v01.gif), [MP4](../../../assets/party-fx/kuro-drain-v01/kuro-drain.v01.mp4), [lossless APNG](../../../assets/party-fx/kuro-drain-v01/kuro-drain.v01.apng).
- [Before normal](../../../assets/player-sheets/kuro-drain-v02/before.normal.gif), [after normal](../../../assets/player-sheets/kuro-drain-v02/after.normal.gif), [before slow](../../../assets/player-sheets/kuro-drain-v02/before.slow.gif), [after slow](../../../assets/player-sheets/kuro-drain-v02/after.slow.gif). Existing previews reused after exact reconstruction from reopened canonical PNG; no redundant copies committed.
- [Scene samples](scene-samples.png), [complete record](review.json), [integration checks](integration-validation.json), [repository checks](repository-checks.txt), [Library links](library-links.json).

## Inspection and limits

All12 poses and enlarged sleeve comparison were inspected. Planted boots, elbow anticipation, palm extension, inward pull and settle remain legible. Hair follows the arm and is intentional secondary motion. The800ms pull and1200ms terminal ready are authored holds, not stutter. No melee contact or weapon motion is specified. Extraction1600ms, receipt2700ms and clear3400ms are preserved.

Original and corrected GIF playback was sampled live at1x and0.5x. Every preview frame and exposure was reconstructed and checked against its sheet;12 rebuilt full-scene samples were inspected. This is not full continuous artistic review. Head/hand contours, robe highlight variation and receiving-effect overlap remain concerns. No engine approval or professional-animation signoff is claimed; PR stays draft. The available FFRK reference contact-sheet samples informed held-pose/recipient readability, with no copied timing.

Canonical runtime checks and461 render states passed. Lossless APNG matches all276 render slots;GIF andMP4 preserve4600ms. Binary alpha,24-colour actor palette,8px padding, unchanged pivots and boot registration, ORA recomposition and exact nearest4x all pass. tools/check.sh passed with existing Quick Song/Delay warnings and unrelated attachment advisories retained.

Rebuild using canonical README commands, then run `python docs/animation-reviews/2026-12-13-kuro-drain/check-integration.py`. This checks the one-pixel diff, versioned sheet parity, unchanged metadata, HTML embedding and both preview speeds. The original is recoverable from the base commit; v02 remains the versioned corrected source.

Published as [draft PR107](https://github.com/dann3wman/JRPG-Ito/pull/107) on branch `animation-review/2026-12-13-kuro-drain`. Artifact commit `c7396fc27bba8314545dae0c6231b84b78d84271`. Regenerated full-scene GIF was sampled live after publication: ready, palm preparation and receiving bloom observed. Continuous review remains incomplete.
