# Ren Delay Shot: canonical muzzle correction integrated

Partial review, not an artistic pass. Exactly one actor sheet was selected. The November26 correction was merged into the review package, but the primary v01 renderer, embedded player and video exports still used the detached flash. This run applies that existing correction to the primary package and rebuilds its outputs. Ren's PNG/ORA and pose holds are byte-for-byte unchanged; no speculative redraw or additional character sheet review.

## Sources and rotation

Default branch `ccr-d8829a5a-ays4x1`, base `98dd195aeba2c73e7c2726251a20ee7966f413a1`. Read repository instructions, character/action specifications, import metadata and prior review records. Ren is next after the latest Goku review and has the known integration defect. Open PR89 covers Goku, PR90 Fuyori Esuna, PR91 bestiary work; none duplicates this change.

Fresh Library v02 native PNG, repository v02 and canonical v01 all hash to `dfab49ce1b1041b39570bb423d01dd7f4df0286ace1f381af9fb31aabc30d661`. The corrected v02 renderer is the explicit authority for this integration. Library rotation v35 has35 entries; repository has34 and differing historical publication fields. Preserve both histories and append this entry independently. No unmerged source or newer art is replaced.

## Geometry, action and change

384x192 native PNG, 4x2 row-major96px cells, pivot(48,86),8px safe padding,24 opaque colors, binary alpha. Eight poses form one3600ms action. All timing comes from the existing specification; no assumptions added.

| Pose | Start ms | Hold ms |
| --- | ---: | ---: |
| RD01 ready | 0 | 400 |
| RD02 grip | 400 | 250 |
| RD03 raise | 650 | 250 |
| RD04 aim | 900 | 600 |
| RD05 recoil | 1500 | 100 |
| RD06 re-aim | 1600 | 300 |
| RD07 lower | 1900 | 350 |
| RD08 settle | 2250 | 350 |
| RD01 terminal ready | 2600 | 1000 |

The600ms aim followed by100ms recoil is deliberate timing. The flash now holds on the lifted recoil barrel at(250,135) during1500..1550ms, instead of starting at(246,139) and drifting immediately. Projectile travel occupies1550..1600ms, retaining the1600ms impact. Glow follows the aim/recoil barrel. Cast1500, clear2600 and completion3600 are unchanged. Original files remain recoverable in the pinned base commit. Existing v01 paths are retained for compatibility; the commit versions the integration. The prior v02 review package is unchanged.

## Inspection and validation

All eight actor cells were inspected at4x, plus final canonical discharge frames90..95. Fixed boot pixels and frame bounds pass. The rise, aim, lifted recoil and lowering silhouette are legible as still poses. Fine pistol/hand, hat/face/coat variation remains unresolved. Static inspection cannot certify arcs, perceived weight, secondary motion or professional smoothness. This is a one-shot with terminal ready, not an authored idle loop.

Canonical state equals the corrected v02 renderer at3601 integer timestamps. Explicit muzzle-hold and contact assertions pass. Builder metadata matches the delivered timeline. Bounds, palette, alpha, pivots, exact4x and ORA recomposition pass. Rebuilt APNG decoded pixels match216 canonical render slots; GIF total exposure is3600ms; MP4 is216 frames at60fps. The separate soft-light layer intentionally has continuous alpha; actor pixels remain unfiltered. GIF and MP4 are viewing derivatives; PNG/APNG retain the source pixels.

`tools/check.sh` exited0. The existing Quick Song/Delay drift warnings and16 unrelated attachment notices remain; implementation-status already records the drift decisions. This does not test engine integration. Normal and half-speed playback were not visually observed this run: native playback is unavailable and the previously denied cloud-local route was not bypassed. No fresh continuous reference-video rhythm comparison was possible. Engine compatibility and full artistic cleanup remain incomplete, so the PR is a draft.

## Reproduce

From the repository root, with the existing Node canvas and Python/Pillow/NumPy/ffmpeg dependencies:

```sh
node assets/party-fx/ren-delay-shot-v01/export.cjs /tmp/ren-export
python3 assets/party-fx/ren-delay-shot-v01/encode.py /tmp/ren-export
node assets/party-fx/ren-delay-shot-v01/test.cjs
node assets/party-fx/ren-delay-shot-v01/check-render.cjs
python3 assets/party-fx/ren-delay-shot-v01/validate.py /tmp/ren-export
python3 docs/animation-reviews/2026-12-08-ren-delay-shot/make-contact.py /tmp/ren-export
bash tools/check.sh
```

## Outputs

The [existing native PNG, editable ORA,4x sheet and before/after normal/slow previews](../2026-11-26-ren-delay-shot/README.md#saved-outputs) are retained. Those comparisons isolate pixel art and omit glow. The new canonical exports below include the separate glow. The [before canonical MP4](https://github.com/dann3wman/JRPG-Ito/blob/98dd195aeba2c73e7c2726251a20ee7966f413a1/assets/party-fx/ren-delay-shot-v01/ren-delay-shot.v01.mp4) remains pinned in Git history.

- [ren-delay-shot.v01.html](https://chatgpt.com/library?file_id=libfile_fde3_f-a423344b11788191be25be8f3427f509_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [ren-delay-shot.v01.mp4](https://chatgpt.com/library?file_id=libfile_fde3_f-30db28f8a4f88191bd65e7fe06d0fe98_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [ren-delay-shot.v01.apng](https://chatgpt.com/library?file_id=libfile_fde3_f-75591d7fbfec8191bdf122b55777c4b0_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [ren-delay-shot.v01.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-8cb20e08b20c8191a1df8e6c92d76aa1_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [timeline.v01(1).json](https://chatgpt.com/library?file_id=libfile_fde3_f-48fbd88da6048191bc80e4ddf4e06973_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [validation.v01.json](https://chatgpt.com/library?file_id=libfile_fde3_f-f223e339d370819187a1d30d4df0079e_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [canonical-discharge.4x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-5cca3c5c49c48191b7a81a3fb46a8e0a_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)

## Publication

[Draft PR92](https://github.com/dann3wman/JRPG-Ito/pull/92), branch `animation-review/2026-12-08-ren-delay-shot`, asset commit `b72282723024da492186a088d55d06d86afde72b`. The following publication-record commit changes only review records. No merge or auto-merge.
