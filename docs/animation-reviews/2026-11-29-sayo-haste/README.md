# Sayo Haste animation review, 2026-11-29

**Partial review, no sprite edits, not a pass.** The fork/hand continuity issue remains unresolved. All 12 static poses were inspected, but live playback and engine compatibility were not verified. This draft records actual evidence without approving the motion.

## Source and selection

Exactly one actor sheet: `assets/party-fx/sayo-haste-v01/sayo-hastecast.v01.png` from [source PR67](https://github.com/dann3wman/JRPG-Ito/pull/67), commit `4858245dab205622f4e796f79faccd1b453a0fc6`. PNG SHA256: `184c1fec56810ab43911fa528b93ed67d1bb060b8af707b03abc2a85be37670d`. Additional source hashes are in `source-hashes.json`. The original PNG, editable ORA and timeline remain recoverable at that commit; unchanged copies are not added to this review.

Branch starts at current default `ccr-d8829a5a-ays4x1`, commit `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91`. Root AGENTS, animation/party-art guidance, asset/import conventions, source action brief, current review history and relevant open PRs were inspected. Haste is unreviewed. Sayo Silence PR51 is a different animation, with pending timing changes that this review does not replace. Last Library review was Shio Shell PR66. No existing Haste review was found before publication.

Exact-name and broader Library searches did not resolve a native Haste source; a differently named Sayo Silence sheet was found. There is no basis for claiming Library/GitHub byte parity or treating the Silence source as a newer Haste version. No source overwrite occurred. Repository rotation had 14 entries; Library rotation had 27. Both histories are preserved and appended independently.

## Geometry and timing

384x288 RGBA; 4 columns by 3 rows; 12 cells of 96x96, row-major SH01-SH12. Zero margin/gutter, 8px internal safe inset. Cell pivot (48,86), planted boot row85; source scene origin (176,94), feet (224,180). No translation or interpolation is introduced.

| Exposure | State | Duration ms |
| --- | --- | ---: |
| SH01 | Ready | 300 |
| SH02 | Inhale | 200 |
| SH03 | Hand to chest | 200 |
| SH04 | Sing | 250 |
| SH05 | Extend elbow | 150 |
| SH06 | Extend fork | 200 |
| SH07 | Raise wrist | 200 |
| SH08 | Resonant apex | 800 |
| SH09 | Soften song | 300 |
| SH10 | Return fork | 250 |
| SH11 | Lower hand | 250 |
| SH12 | Settle | 300 |
| SH01 | Ready recovery hold | 1200 |

One 4600ms non-looping action, returning to ready. Timing comes directly from source metadata; no timing assumption or adjustment. The 800ms apex and 1200ms terminal hold are deliberate holds, not automatically classified as stutter. GIFs repeat only for review convenience. Cast cue900ms, Haste activation2000ms, effect clear3400ms. Separate pendulum-effect atlas was not selected or edited. This is not a standard54-frame party sheet and no engine importer is changed.

## Inspection findings

- All 12 static cells and enlarged hand/fork crops were inspected. Anticipation raises the hand from ready to chest, extension proceeds through elbow/wrist poses, and recovery returns through lowered hand to ready. Feet remain registered; no obvious cell-edge clipping.
- Tuning-fork prongs read as a U in SH04/SH06/SH08/SH11, but appear filled or narrow in SH07/SH09/SH10. Some change could be a turn, but its spatial continuity is unresolved. Transplanting a fork from another pose would also change hand orientation. No reliable local repair was completed.
- Head/hair, hand and following-face contour variations require temporal assessment. Arcs, weight, follow-through, volume consistency, pixel flicker and the terminal seam are not approved based solely on static evidence.
- Sampled support-action reference contact sheet from `20150123_0qY82e8qugk.mp4` was inspected for buildup and recipient readability. This was not a continuous video replay and did not supply copied timing.

## Completed checks and limitations

`build.py` crops the pinned source sheet, uses exact source frame order/durations, scales by nearest neighbor, exports both speeds and decodes every GIF exposure back for exact pixel/duration comparison. Both pass: 13 exposures, 4600ms normal and 9200ms slow. All cells have binary alpha, 24 opaque colours and 8px safe padding. No new colours, blur or antialiasing were introduced in the review exports; source pixel scale was preserved.

GIMP live playback was attempted, but its file chooser could not resolve the preview path. Thus normal and slow previews exist, but **live motion was not visually verified**. No claim of smoothness, artistic approval, full action/effect parity, or engine compatibility is made.

`tools/check.sh` completed successfully; full output is in `repository-checks.txt`. Two existing Quick Song/Delay drift warnings are already tracked as open questions2/3 in `docs/implementation-status.md`; creature attachment art advisories are unrelated. These checks do not establish runtime compatibility for the unmerged Haste package.

No corrective PNG or before/after comparison is manufactured because no sprite edit was made. The next retry must finish playback inspection, resolve fork/hand continuity, then regenerate and inspect previews from the corrected atlas. Reuse this review branch/PR on retry.

## Outputs

- [build.py](https://chatgpt.com/library?file_id=libfile_fde3_f-370be02f959481918a7da56aa950ec94_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [haste.frames.3x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-1dccc93324488191856fa9ec37249547_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [haste.normal.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-14e43fcadaac8191971ab24037f6a1b3_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [haste.slow.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-ea6dd7910d108191b23cbd588b442fa9_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [repository-checks.txt](https://chatgpt.com/library?file_id=libfile_fde3_f-783458856c788191b5e71e490cb44ae4_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [source-hashes.json](https://chatgpt.com/library?file_id=libfile_fde3_f-1210e973eb3881919040ce700f29e8da_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [timing.json](https://chatgpt.com/library?file_id=libfile_fde3_f-d7751c9e6ae88191894af125d5e5b3d9_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [validation.json](https://chatgpt.com/library?file_id=libfile_fde3_f-37a5339d20888191874fcf19e253c248_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
