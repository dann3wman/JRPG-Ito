# Kuro Drain sleeve cleanup, 2026-12-01

Partial review, not a professional-animation pass. Exactly one character sheet reviewed.

Source: PR70, commit f47650e47d62ab516e2b96acccde57068fb1df2a, assets/party-fx/kuro-drain-v01/kuro-draincast.v01.png. Original PNG and layered ORA remain recoverable in that commit. Source SHA256 37b88fd51418030b39c206e17ae83940cffec6c9e0a5de935888e03f2fad7353. Corrected SHA256 3751321928133f775b73d5aa8974dbc4710bbce0cc198355345c3c137eba17b2.

Selected the unreviewed Drain sheet after reading rotation version28, current default branch and open review PRs through69. Last reviewed Sayo Haste; Kuro Dark is a different sheet. Existing corrections were not overwritten. Default base b5d0e9f9ac45c21b2acf28784d75fd977d35eb91, branch ccr-d8829a5a-ays4x1. Exact Library source search returned older Kuro Dark assets, not a matching Drain PNG; source parity remains unknown. Do not substitute the Dark sheet for Drain.

## Actual correction

KR04 local(35,67), atlas(323,67), RGBA(41,31,49,255) became transparent(0,0,0,0). This dark speck was separated below the raised sleeve, absent from adjacent sleeve trajectories and not part of authored FX. Removed from PNG and corresponding full-size ORA layers. All other pixels, 11 other cells, palette, alignment and timing remain unchanged. Drifting hair fragments were preserved, since windblown hair is Kuro's established tell. No image regeneration or new pose fabrication.

## Geometry, order and intended action

384x288 RGBA; four columns, three rows, twelve96x96 cells, zero gutters, 8px safe inset. Pivot48,86; boots row85, fixed scene feet302,180. One non-looping4600ms Drain sequence. No runtime actor translation. The returning pearl and target effects are separate, not reviewed as a second sheet.

KR01 ready300ms; KR02 inhale200; KR03 raise elbow200; KR04 open palm250; KR05 extend halfway150; KR06 extend full200; KR07 draw inward200; KR08 pull800; KR09 receive300; KR10 close palm250; KR11 lower hand250; KR12 settle300; KR01 terminal hold1200. All timings from source metadata, no assumptions. GIFs loop for review convenience only. Source cues cast900, extraction1600, healing2700, clear3400, complete4600. Long pull and ready holds are intentional, not accidental stutter.

## Inspection and validation

All twelve before/after poses inspected at nearest-neighbor4x, plus enlarged sleeve comparisons. The anticipated elbow lift, extension, inward pull and lowering are readable in static sequence; planted feet stay registered. The detached sleeve speck is absent after correction. Broad head/hand and robe volume variations remain, and hair flicker versus intended wind motion needs temporal review. Contact/impact depends on the external target/effects and is not approved here.

Both before/after previews rebuilt from the actual PNGs at normal4600ms and half-speed9200ms. Every decoded GIF exposure exactly matches its source composite and duration. Native binary alpha, safe padding, one-pixel diff, merged ORA parity pass. The enlarged export uses nearest neighbor. tools/check.sh passed; existing Quick Song/Delay drift warnings and creature attachment notices remain. The two drift decisions are already recorded in implementation-status.

Corrected GIF opened in GIMP as13layers, but live playback inspection was not completed. Neither intended-speed nor slow motion is visually approved. Reference footage was identified in the source brief but not replayed in this cleanup. Full motion rhythm, arcs, follow-through, loop seam, artistic cleanup and engine compatibility remain unverified. Draft required.

Use corrected actor PNG in the pinned PR70 package in place of v01, updating its actor filename to v02; timing.json retains actor rects/pivots/order. No automatic engine installation or54-frame importer conversion. Rebuild: python build.py /path/to/pinned/kuro-drain-v01. Resume this branch/PR for retries.

## Saved outputs

- [README.md](https://chatgpt.com/library?file_id=libfile_fde3_f-b2a78da9a0f4819188ceea402dcaa71c_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [after.normal.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-52aec73db4808191b0f3f0a741636908_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [after.slow.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-87f7c5c2f96481919dfbb3ac71f31363_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [before.normal.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-23097d3472b881919a6030e51667146a_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [before.slow.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-d99b540f17088191ac5b771472638d0c_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [build.py](https://chatgpt.com/library?file_id=libfile_fde3_f-a9663437e90c819190e7572123f90b2b_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [kuro-draincast.v02.4x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-6657e61736208191915b6de4207e53ea_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [kuro-draincast.v02.ora](https://chatgpt.com/library?file_id=libfile_fde3_f-56308b6a19608191b15b7702a83755aa_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [kuro-draincast.v02.png](https://chatgpt.com/library?file_id=libfile_fde3_f-d3a4a40e0c84819186569cd03c9ea331_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [repository-checks.txt](https://chatgpt.com/library?file_id=libfile_fde3_f-4e4d4119a9ac81919d9c492f612327b4_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [sleeve.before-after.png](https://chatgpt.com/library?file_id=libfile_fde3_f-5b0dfb18648c8191b4d77e75b23e97f4_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [timing.json](https://chatgpt.com/library?file_id=libfile_fde3_f-abace74b5a2c8191a51864f5dffb141f_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [validation.json](https://chatgpt.com/library?file_id=libfile_fde3_f-ab3fa6f0174c8191ba193c2761d02213_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
