# Miren Jump recovery review, 2026-12-15

**Partial correction, not artistic approval.** Exactly one character sheet reviewed. Draft PR112: https://github.com/dann3wman/JRPG-Ito/pull/112

Miren previously held spread-leg recoil until an abrupt hover switch at3300ms. v04 reuses the compact airborne MJ04 pose for3000–3180ms, then MJ01 while the last120ms of return travel completes. This follows the held-key rhythm of FFVI/FFRK action animation without adding frames or changing the travel arc. The180ms bridge is an authored timing assumption.

Native sprite pixels are unchanged. The actual fix is in render.js and matching timeline.json. Existing silver-hair/oxblood study identity is preserved; it remains provisional relative to canonical pale-gold hair/red armor. Original v03 remains untouched.

## Source and rotation

Current default ccr-d8829a5a-ays4x1 at98dd195aeba2c73e7c2726251a20ee7966f413a1. Repository assets/player-sheets/miren-jump-v03/poses.png and downloaded Library miren_jump_v02_poses.png match SHA2569f2737479e35760455f14513c407be767e93aa5f9e95acbcc029fe78d69f168c. Renderer, rebuild and target blobs were also matched against current remote objects.

Miren was least recently reviewed (December1) in Library rotation version41. Open animation PRs through111 were inspected. PR99 addresses Miren Quick Hit and has no Jump changes. Library has41 prior entries and repository34; each history is preserved separately. Shared corrections-log additions in pending PRs will need ordinary merge reconciliation.

## Geometry and timing

192×128 RGBA,3×2 grid of64×64 cells, no gutters, pivot32,56. Frame order MJ01 hover, MJ02 coil, MJ03 ascend, MJ04 suspend, MJ05 dive, MJ06 recoil. One nonlooping4400ms sequence; on completion hold hover and clear transient effects.

| Phase | Time, ms | Pose |
|---|---:|---|
| Hover |0–400|MJ01|
| Coil |400–800|MJ02|
| Ascend |800–1200|MJ03|
| Suspended |1200–1900|MJ04|
| Dive |1900–2140|MJ05|
| Contact |2140–2220|MJ05|
| Recoil |2220–2550|MJ06|
| Return |2550–3000|MJ06|
| Compact recovery |3000–3180|MJ04|
| Settle while returning |3180–3300|MJ01|
| Hover |3300–4400|MJ01|

The five airborne turn slots are compressed into700ms for preview only. Engine must wait for jump_due. Existing launch800ms, dive1900ms, contact2140ms, effect-clear3000ms and completion3300ms remain unchanged. Preview GIFs loop for review convenience, with132 rendered states at30fps using30/30/40ms exposure cadence. Normal4400ms, half-speed8800ms. Authoring canvas remains1536×864 at60fps; delivered comparison previews are768×240 at30fps.

## Inspection and evidence

All six native keys inspected enlarged: coil anticipates the launch, spear-first ascent/dive are readable, and suspension is a deliberate hold. Miren remains airborne, so foot planting does not apply. The prior v03 target-following contact fix is retained. Compact MJ04 reduces the direct spread-leg-to-hover silhouette change. Recovery comparison images at2967,3100,3233ms were inspected. Coarse head/spear orientation changes and costume/volume continuity still require artistic work.

Before/after staged GIFs were rebuilt from the delivered native PNG itself using old/new renderers. Normal and0.5x live playback was sampled in the browser: normal return2867ms/finalhover3867ms, slow recoil2633ms/coil600ms. This is partial playback evidence, not continuous verification of every transition or a professional-animation pass. Existing reference-video contact-sheet samples from20150123_0qY82e8qugk.mp4 were inspected; continuous reference playback was not completed.

4,401 integer-ms states checked: exactly300 pose states differ; all other state fields, travel, cues and contact remain identical. Binary alpha,21 opaque colors,8px cell padding and nearest-neighbor4x enlargement pass. No native blur or antialiasing introduced. Both GIF durations validated. Full state, palette and bounds results are in asset-validation.json and motion-validation.json.

## Rebuild and limitations

From the repository root, with Node @napi-rs/canvas and Python Pillow/numpy available:

```sh
node assets/player-sheets/miren-jump-v04/rebuild.cjs /tmp/miren-jump-frames
python assets/player-sheets/miren-jump-v04/export.py /tmp/miren-jump-frames
```

Rebuild references unchanged v03 target_poses.png and render.js. review.html embeds both actors and renderers for offline comparison; live controls remain unverified. No new engine installation is claimed. The six-pose study is not the54-frame canonical import contract.

Repository tools/check.sh passed on the available older5c6e4bfc55362271e12bc15a57238a4fc0b061b1 checkout, not a complete current-head checkout. Normal Git fetch failed certificate validation (self-signed certificate in certificate chain); publication used connected GitHub tools without bypassing validation. Full current-head checks remain outstanding. Draft status also reflects incomplete continuous playback/artistic review and engine testing.

Branch animation-review/2026-12-15-miren-jump. Artifact commit6a65d181d07545eac77fd60ae19e9950d8183017. Reuse PR112 on retry. Rotate to another eligible character next independent run.

## Saved outputs

- [poses.png](https://chatgpt.com/library?file_id=libfile_fde3_f-99b54605e9ac81919ba6b000b0e456d0_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [poses.4x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-f1e1103c49288191b0b5c5c5fd574f0f_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [timeline.json](https://chatgpt.com/library?file_id=libfile_fde3_f-8c473f99804081918a20b8b176eba3da_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [render.js](https://chatgpt.com/library?file_id=libfile_fde3_f-4244f082c1108191a350deec81267d33_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [rebuild.cjs](https://chatgpt.com/library?file_id=libfile_fde3_f-9f79f8f6e444819180544646806d4f40_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [export.py](https://chatgpt.com/library?file_id=libfile_fde3_f-a973d8b61a488191ba8921fe7fca619c_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [jump.before-after.normal.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-33d3b882ce5c81918be00285d4faa2a6_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [jump.before-after.slow.gif](https://chatgpt.com/library?file_id=libfile_fde3_f-5a1c615d38008191a92975efc267f773_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [recovery-comparison.png](https://chatgpt.com/library?file_id=libfile_fde3_f-e897f5950e908191ba8b0063479d161d_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [review.html](https://chatgpt.com/library?file_id=libfile_fde3_f-0d141bf6ebe081919c156ec6e208fb70_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [asset-validation.json](https://chatgpt.com/library?file_id=libfile_fde3_f-079adab4a6e08191802d65cf079ee9ab_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [motion-validation.json](https://chatgpt.com/library?file_id=libfile_fde3_f-b19fcfc5f3608191bddb80667ec235cb_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)

## Publication validation update

GitHub Actions tools/check.sh passed on published review commit ec816d16b928747a654dde80fa6b5e9a77377b51, based on current default98dd195aeba2c73e7c2726251a20ee7966f413a1. This supersedes the earlier local-check limitation. Artistic review, live controls and engine testing remain incomplete.

[Check result](https://github.com/dann3wman/JRPG-Ito/actions/runs/49471993955/job/152294371050). All17 published files matched local Git blob hashes exactly. No originals or unrelated assets were changed.
