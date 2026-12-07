# Goku Quake follow-up, December 6, 2026

Partial static review, not a pass. No sprite or timing changes. Exactly one existing character sheet inspected.

The newly merged default head is `98dd195aeba2c73e7c2726251a20ee7966f413a1` on `ccr-d8829a5a-ays4x1`. The fresh open PR list was empty. Goku is the least recently reviewed named character in rotation v34, last reviewed November 24. Prior PR52 source and review are now on default; this branch preserves them. Current PNG SHA256 is `e7f2087312d7c409fd775312967be40a69efbea1187c32d019d3c2476437949c`, identical to the earlier pinned source. Exact-name Library searches did not resolve a native counterpart, so cross-source byte parity remains unknown.

## What this adds

A self-contained [frame comparison player](goku-frame-review.html) embeds the actual native sheet. It offers normal and half speed, previous/current exposures, pause, individual pose stepping, seek, and light/dark backgrounds. The [hood diagnostic](goku-head-continuity.6x.png) shows every head at exact six-times scale. These tools support the unresolved artistic review; they do not substitute for it.

## Inspection

All eight full poses and hood crops were inspected. Brace, raised claw, extension, downward pressure and recovery are readable in stills. Boots remain identical through rows 80..85; bounds, padding and registration pass. Hood crown, fringe, face and trailing cords vary. The claw's large GQ03-to-GQ04 change may be deliberate extension, and GQ06 lowering can be follow-through. No safe correction was established without risking intended motion. Head replacement or blanket in-betweens would be speculative.

Atlas 384x192, four columns by two rows, 96x96 cells, row-major, zero gutters, pivot (48,86), eight-pixel safe padding, 24 opaque colors, binary alpha. One sequence GQ01..GQ08 then GQ01, with exposures 300/250/300/350/400/400/300/300/1000ms. Total 3600ms, one-shot then hold ready. No timing assumptions. Inspection GIFs repeat, slow duration 7200ms. Native scale, palette and all source pixels unchanged.

## Checks and limits

Rebuilt November24 evidence from current source; git confirms those files remain byte-identical. Exact decoded GIF pixels/delays, bounds, palette, alpha, fixed boots, nearest enlargement and editable ORA recomposition pass. New player logic tests cover normal/half speed, pause, stepping, seeking and terminal hold using a mocked canvas. `bash tools/check.sh` exited0 with existing documented drift and creature attachment notices.

Live playback is unavailable: native computer APIs are disabled, and the previously denied cloud-local route was not retried or bypassed. No fresh continuous normal/slow inspection or reference rhythm comparison is claimed. Full artistic cleanup and engine compatibility remain incomplete. Actor-only review does not verify separate stone impact at1500ms. Keep this PR draft. No merge or auto-merge.

## Reproduction and existing evidence

Run `python3 docs/animation-reviews/2026-12-06-goku-quake/build-inspector.py` from any directory. Test with `node docs/animation-reviews/2026-12-06-goku-quake/test-player.cjs docs/animation-reviews/2026-12-06-goku-quake/goku-frame-review.html`.

[Normal GIF](../2026-11-24-goku-quake/goku.normal.gif) | [Slow GIF](../2026-11-24-goku-quake/goku.slow.gif) | [All frames](../2026-11-24-goku-quake/goku.labelled.4x.png) | [Timing metadata](../2026-11-24-goku-quake/goku.timing.json) | [Validation](validation.json)

## Saved outputs

- [goku-frame-review.html](https://chatgpt.com/library?file_id=libfile_fde3_f-739569bec6508191a73093a63823cea8_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [goku-head-continuity.6x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-f105d0e50e088191bb8e520f14761b79_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [build-inspector.py](https://chatgpt.com/library?file_id=libfile_fde3_f-c13001ac464c819180252ea541ec749d_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [test-player.cjs](https://chatgpt.com/library?file_id=libfile_fde3_f-4b3ac8672a888191b40398f20a505c92_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [validation.json](https://chatgpt.com/library?file_id=libfile_fde3_f-082f020f71d0819189129bbbbbbbd049_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
