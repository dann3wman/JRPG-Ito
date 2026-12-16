# Kugai Protect: integrate the merged cape repair

Partial review, not an artistic pass. Exactly one character sheet: Kugai Protect. The November27 review removed four detached cape pixels from KP06, but the default branch canonical player still embedded the original sheet. This run integrates that existing correction into the canonical PNG, editable ORA,4x sheet, builder, review images and rebuilt HTML/APNG/GIF/MP4. All other pixels, frame order, pivots, cues and timing are preserved. Existing paths remain stable; Git commits version the integration and preserve originals.

The fresh saved v02 PNG and repository v02 match SHA256 `9cb360ca63afad181662df07a53bd3213c2cb63d6532cac8d3f7437564f5e7ed`. Original canonical hash is `841d3a27ad3388d58515ca137792fb48155ed2d59a6466d5ee8c0384cdb76bdf`. Source default head is `98dd195aeba2c73e7c2726251a20ee7966f413a1`. Open PRs89 through94 were checked, including the unmerged Ren correction; none covers Kugai. Kugai is next in the rotation, last reviewed November27. Prior saved and repository logs retain their separate histories.

384x192 atlas, eight96x96 cells in4x2 row-major order, pivot(48,86),8px safe padding,24 colors, binary alpha. One non-looping3600ms Protect action: ready300, draw250, raise300, present350, brace400, hold400, lower300, settle300, terminal ready1000ms. No timing assumptions. Cast850, activation1500, clear2900, complete3600ms. These held poses are intentional. No attack recoil or new in-betweens are added.

All eight before/after poses and a rebuilt ward-composited still were inspected. The four detached pixels at KP06 local(76,80),(77,80),(76,81),(76,82) are absent. Boots remain planted; shield rises, holds and lowers. Fine shield, helmet and arm/cape contours still vary and need artistic judgment. This is an integration fix, not a newly invented raster correction or a professional-animation pass.

Asset checks passed: exact delta, source equality, ORA composition, palette/alpha/bounds, exact4x, runtime cue behavior,361 rendered samples and216 decoded APNG slots. GIF total3600ms and MP4216frames60fps verified. Native playback remains unavailable; normal/half-speed playback and reference video rhythm were not visually inspected. Full repository checks could not run on current source because Git transport failed and its proxy requires unavailable authentication. Pinned GitHub connector files were used instead, with blob hashes verified. Engine and54-frame importer compatibility remain untested. Keep this PR draft.

Reproduce with the canonical package scripts: `node export.cjs /tmp/kugai-frames`, `python3 encode.py /tmp/kugai-frames`, `node test.cjs`, `node check-render.cjs`, `python3 validate.py /tmp/kugai-frames`. Run `tools/check.sh` on a full current checkout before approval. The builder now retains the repair; its full generated-source rebuild was not rerun in this partial checkout.

## Outputs

[Native PNG, editable ORA, metadata,4x sheet and before/after normal/slow GIFs](../../../assets/player-sheets/kugai-protect-v02/README.md#delivered-files) remain available unchanged. Those actor-only previews isolate the exact same four-pixel delta. New canonical previews include the ward and lighting.

- [kugai-protect.v01.html](https://chatgpt.com/library?file_id=libfile_fde3_f-16100a33f8388191ae4fca688112e202_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [kugai-protect.v01.mp4](https://chatgpt.com/library?file_id=libfile_fde3_f-b5c5453a10dc81918cdd81455b079a9c_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [kugai-protect.v01.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-15fc0c4aa87c8191848330a2c32bacff_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [kugai-protect.v01.apng](https://chatgpt.com/library?file_id=libfile_fde3_f-bbe61ffb136881918f4b32d365720673_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [validation.v01(1).json](https://chatgpt.com/library?file_id=libfile_fde3_f-43b96673347c8191829986e4ef24bd6f_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)

## Publication

[Draft PR95](https://github.com/dann3wman/JRPG-Ito/pull/95), branch `animation-review/2026-12-08-kugai-protect`, asset commit `56b8e611b32e5dc70e7425d1ba13a77e751937ba`. No merge or auto-merge.
