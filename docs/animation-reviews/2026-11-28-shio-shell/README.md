# Shio Shell: hair contour repair v02

Partial correction, not professional-animation approval. Exactly one existing actor sheet reviewed.

Four hair-strand gaps in SS02, SS03, SS04 and SS06 made the trailing tip appear detached. Added one existing outline-colour pixel to each gap, retaining the original tips and their movement. All other pixels are identical. Native PNG and the original ORA ink layer carry the same repair. No frame, timing, layout, pivot or palette changes.

Source: [PR64](https://github.com/dann3wman/JRPG-Ito/pull/64), commit `11ffd750e67021a75507326cd2fcb597d1855253`. Source PNG SHA256 `5e2bc514b8b5ba62d58a0f8b2cf28bd58ded306c0bd6c7548ec6ca3c4f78616a`. It is an unmerged draft. PNG/ORA/timeline copies match the pinned Git objects byte for byte. No matching Shell native source resolved in Library; older Shio Blink is a different action and its PR45 correction remains untouched. Preserve PR63 Fuyori Mix and the other open reviews. Detailed history and hashes are in review.json.

## Geometry and timing

384x192 PNG, four columns by two rows, eight96x96 cells, row-major SS01..SS08, pivot(48,86), binary alpha,24 opaque colours. The original4200ms one-shot order is1,2,3,4,5,6,7,4,3,2,8,1 with350,250,250,300,350,700,300,200,200,150,250,900ms holds. Ends holding SS01. No timing assumptions needed. GIFs repeat for review only; slow versions double every delay. The700ms receiving hold intentionally spans Shell activation at1800ms.

The versioned actor metadata identifies exact rectangles, timing and patches. Use this PNG as an actor-only replacement for PR64's actor image, keeping its membrane, cues and choreography. This is not a54-frame party sheet and is not installed into the party importer. Source timeline is retained as context, not changed or presented as a new full-action export.

## Inspection and validation

All eight before/after poses and enlarged head, hair and foot details inspected. Original and rebuilt corrected GIFs opened in GIMP and sampled in motion at1x and0.5x. The repaired tips are connected without flattening the hair motion. Central boots remain planted; the action has no attack impact or weapon contact. One-shot terminal ready pixels match its start. Palette/scale consistency and bounds are intact; no blur, resampling or new colours were introduced.

Checks pass for exactly four changed pixels, all other pixels unchanged, all eight actor cells connected, original bounds/pivots/palette, binary alpha, safe padding, ORA recomposition, exact nearest4x, and all decoded GIF pixels and delays. tools/check.sh completed with0errors,2existing QuickSong/Delay drift warnings and unrelated creature attachment advisories. See repository-checks.txt and validation.json.

Supplied reference20150123_0qY82e8qugk.mp4 was downloaded and sampled at13..15.5s. Stationary actor silhouettes remain distinct under protective light, supporting clear authored holds. This was a sampled comparison, not continuous reference playback. Reference footage is not redistributed.

Remaining: full continuous motion judgment, hand/hood volume and contour continuity, tiny eye readability, coarse recovery spacing, full membrane context and engine integration. Sparse live screenshots cannot establish a complete perceptual pass. Keep this PR draft. Resume this branch for further work; rotate the next independent review to another character.

Reproduce: `python3 assets/player-sheets/shio-shellcast-v02/build.py` from the repository root, with Pillow,NumPy,SciPy. Source files are included for reproducibility. Native assets, editable source, before/after normal/slow GIFs and enlarged sheets are under `assets/player-sheets/shio-shellcast-v02/`.

## Saved deliverables

- [shio-shellcast.v02.png](https://chatgpt.com/library?file_id=libfile_fde3_f-20368ecf97288191af8e1db651972999_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [shio-shellcast.v02.json](https://chatgpt.com/library?file_id=libfile_fde3_f-c0d53a52b1cc81919f4809ff712a6199_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [shio-shellcast.v02.ora](https://chatgpt.com/library?file_id=libfile_fde3_f-fe458bd5b2b081919e8e467434b63124_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [shio-shellcast.review-4x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-37a2cbb3ddf48191afa4d76a1330c1cc_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [shell.before.normal.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-822d5550ced48191887be35668a1a6a7_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [shell.after.normal.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-6ba307d346b48191a120230cc6ebc59d_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [shell.before.slow.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-1124a03f34248191a77da77cbf309371_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [shell.after.slow.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-4bff2c8d62f881919ef11a3f01f78740_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [hair-breaks.before-after.png](https://chatgpt.com/library?file_id=libfile_fde3_f-0286c1ca1ba08191a6f99ff768eb938c_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
