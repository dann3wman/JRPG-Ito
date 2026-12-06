# Hisui Water casting, 2026-12-06 continuation

Partial correction. Draft, not a production pass. Exactly one actor sheet inspected; no portrait or effect atlas edited.

Fixed lower boot contour/highlight flicker in HW03..HW07 by copying HW02 local y82..85 at unchanged cell coordinates. 203 pixels changed (42,35,45,39,42 respectively). HW01, HW02, HW08 and the upper body remain pixel-identical; the previous HW08 fringe repair remains intact. This is the held casting phase, without an authored foot lift. The four-row patch keeps the lower-leg join intact in the inspected stills. FFVI/FFRK held keys and exposure timing are retained.

## Source and rotation

Selected Hisui, least-recent named character in persistent rotation v33, last reviewed November22. Current default `ccr-d8829a5a-ays4x1` is `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91`. Open review and action PRs were inspected, including48/46 for Water and36 for Blood Strike. Continued existing draft PR48 from `27897dce8f0d2f389b0b07b4b8af3ac4c1b6f5d9` instead of duplicating pending work. Its original default-branch base remains current. No unrelated branch or review was modified.

Fresh Library `hisui-casting.v02.png` is byte-identical to PR48: SHA256 `a274894be866e912c1ed4d1eec736f0239cb060b6fb0ba09c823dd2914e0f4e0`. This resolves the prior unknown Library parity. v02 stays in the repository and original v01 remains at PR46 commit `b6ebeee6f0bf0d2cf8eb08490c5c53b444587649`. Output v03 SHA256 `e15766bdb7f0adeac57c112a6d3f47098913406a1b66fddc40fc022717c32d6b`.

## Geometry and timing

384x192 native RGBA, 4x2 row-major, eight96x96 cells, no gutters; pivot48,86; safe bounds8..87;24 opaque colours and alpha0/255. One sequence: ready, gather, cross, raise, release, lower, relax, settle, return ready. Exposures250/200/250/200/250/250/250/350/1000ms, total3000ms. Gameplay one-shot ending on ready; previews repeat only for inspection. Half-speed previews6000ms. No timing assumptions or changes.

## Checks and limits

All eight native poses and before/after enlarged frame pairs inspected, including boot seams. The updated PNG was reopened before rebuilding all previews. Exact decoded GIF pixels and delays, preserved regions, palette, binary alpha, safe padding, bounds, ORA layer recomposition and4x nearest-neighbor replication pass. `bash tools/check.sh` exited0, with existing documented Quick Song/Delay drift and creature attachment notices. No LFS convention exists on this branch; all new files are small.

Live playback is unavailable in this session. The previously refused/denied cloud-local route was not bypassed. GIF decoding is a technical check, not a live animation review. No claim of normal/slow continuous inspection or professional motion approval is made. Existing FFRK reference contact samples were inspected for held-cast staging; continuous reference rhythm was not reviewed.

Remaining: entry and settling foot placement shifts (2px then1px), head/coat/shoulder-flower continuity, blade arcs, follow-through and weight shifts need continuous artistic inspection. No physical actor contact occurs in this cast; Water/target impact at1280ms is outside this actor-only review. Engine compatibility is untested. This standalone eight-pose atlas must not be fed to the standard54-pose importer. PR46 integration must substitute the actor PNG/ORA and matching atlas metadata while retaining effects, target choreography and cues.

## Reproduce and files

Run `python3 assets/player-sheets/hisui-water-v03/build.py` with Pillow and NumPy. It defaults to sibling v02 and rejects an unexpected source hash. All preview frames derive from the reopened exported PNG. The ORA retains its three disjoint value layers.

[Asset directory](../../../assets/player-sheets/hisui-water-v03/) | [Validation](../../../assets/player-sheets/hisui-water-v03/validation.json) | [Review record](review.json) | [Repository checks](repository-checks.txt) | [Draft PR48](https://github.com/dann3wman/JRPG-Ito/pull/48)

## Saved outputs

- [hisui-casting.v03.png](https://chatgpt.com/library?file_id=libfile_fde3_f-5192380ca87881919b91156615110158_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [hisui-casting.v03.json](https://chatgpt.com/library?file_id=libfile_fde3_f-1bbd86179c2c81919dd54669fbcc2eb8_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [hisui-casting.v03.ora](https://chatgpt.com/library?file_id=libfile_fde3_f-093be3dbbfd081918540cf0a65911d90_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [hisui-casting.v03.4x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-0c40de55a7a48191bea1ca5e179243ac_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [frames.before-after.2x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-cee970972290819184410f4e0366c85d_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [boots.before-after.4x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-7ca90e529aac8191aa606741e92ee064_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [casting.before.normal.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-f27d27be669c819192841938c4bf95bd_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [casting.after.normal.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-8751e8a311c8819188a78a7cce2186bd_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [casting.before.slow.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-a2e75cc3ab8c81919cb99d753daaf98e_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [casting.after.slow.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-6e269c1fb0b48191b0a3e00ad233f9d0_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [build.py](https://chatgpt.com/library?file_id=libfile_fde3_f-2650855ffa70819189b41d62ec996991_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [validation.json](https://chatgpt.com/library?file_id=libfile_fde3_f-4a2ae3b2d57c8191b358f06daf58e6b2_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
