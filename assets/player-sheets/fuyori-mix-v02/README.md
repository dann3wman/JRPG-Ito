# Fuyori Mix v02: recovery registration

FM08's upper body sat one native pixel left while its boot strip stayed planted. Move rows 0..79 right by one pixel, preserving the boots, other seven poses, palette and all timing. Exactly 1423 pixel positions change; no visible pixel is added, removed, recoloured or interpolated. The original PNG and layered ORA remain under `assets/party-fx/fuyori-mix-v01`.

**Partial correction, not an artistic pass.** All eight before/after stills and final ankle joins were inspected. Normal and half-speed GIFs were rebuilt from the corrected PNG and decoded frame by frame. Published before/after GIFs were sampled live through GitHub at 1x/0.5x. Full continuous motion judgment, reference rhythm comparison, vial-hand transfer and broader contour/shading cleanup remain incomplete. Engine compatibility is untested; the canonical v01 scene player remains unchanged.

Geometry: 384x192 sheet, 4x2 row-major 96x96 cells, pivot (48,86), 8px padding, 24 colours, binary alpha. One 3600ms nonlooping sequence: FM01..FM08 thenFM01, holds 300/250/300/350/400/400/300/300/1000ms. Slow previews double those holds; GIFs repeat only for inspection. No timing assumptions or changes.

Source: current default 98dd195aeba2c73e7c2726251a20ee7966f413a1, native SHA256 a3ba223d913362a3766d6c1f03bb41bb27ae08813d91b6bc86a4dbc9450daee5, identical to the November28 recorded hash. Fuyori and Shio are the least-recent named characters in the 37-entry rotation. Open PRs 89..97 were inspected, including separate Fuyori Esuna work. Saved source download failed HTTP 401; current rotation text was read at version 37 and preserved, but fresh saved PNG parity is unknown.

Reproduce with `python3 assets/player-sheets/fuyori-mix-v02/correct.py` from a repository checkout (Pillow/NumPy). The source SHA is pinned. Checks pass for unchanged regions, visible pixel multiset, alpha/palette/bounds, ORA recomposition, exact 4x, all GIF pixels/durations and the existing action runtime. Local `tools/check.sh` stopped in the sparse checkout at a missing module. The full check subsequently passed in [GitHub Actions](https://github.com/dann3wman/JRPG-Ito/actions/runs/48475933756) for artifact commit 6588250.

The layered ORA retains the source's editable highlights, midtones and ink layers. The timeline points to the unchanged v01 vapour atlas. This 8-cell action package is not a 54-cell party importer asset. See [review.json](review.json), [validation.json](validation.json), [correct.py](correct.py) and [timing.json](timing.json).

## Deliverables

- [fuyori-mixing.v02.png](fuyori-mixing.v02.png) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-600c504deab8819181c1abdedc6ebe0d_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))
- [fuyori-mixing.v02.ora](fuyori-mixing.v02.ora) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-d8b858688f508191adddec0abd63e23c_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))
- [fuyori-mixing.v02.4x.png](fuyori-mixing.v02.4x.png) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-694a1ed83bc881918dae309d12cb4664_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))
- [frames.before-after.2x.png](frames.before-after.2x.png) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-9dd8207de2e481919b34ce58d5c9ba5b_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))
- [mix.before.normal.gif](mix.before.normal.gif) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-8423049cf0708191ada70b57353957cc_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))
- [mix.after.normal.gif](mix.after.normal.gif) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-1fc90d556a708191a3dc940d93b569ac_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))
- [mix.before.slow.gif](mix.before.slow.gif) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-d00281d86620819180e8b84836b9d26a_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))
- [mix.after.slow.gif](mix.after.slow.gif) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-15d6d5940bb08191b45bd28ba8b0a4d7_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))
- [timeline.v02.json](timeline.v02.json) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-0ab438e556308191b1a4a868f637b333_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))
- [timing.json](timing.json) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-820270dee4308191b561c55f8e9ff765_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))
- [validation.json](validation.json) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-3107f329b038819190595ac6184181a7_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))
- [correct.py](correct.py) ([saved copy](https://chatgpt.com/library?file_id=libfile_fde3_f-4d01292a43788191a6fafa7129b546a2_5857d73f1cec8191b4bdff001e4a3037&account_id=personal))

Draft PR: https://github.com/dann3wman/JRPG-Ito/pull/98

Branch: animation-review/2026-12-09-fuyori-mix

Asset commit: 658825057085c4174314de41f6654216743343b2
