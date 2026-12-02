# Miren Jump recovery review, 2026-12-01

Partial, no edits, not passed. Exactly one character sheet: assets/player-sheets/miren-jump-v03/poses.png, current default b5d0e9f9ac45c21b2acf28784d75fd977d35eb91 (ccr-d8829a5a-ays4x1). All six poses inspected as enlarged frames. Native sheet and existing editable renderer remain unchanged and recoverable in Git.

## Rotation and authority

Read current Library rotation version29, repository records, instructions, animation/party-art guidance, prior correction log, timeline and renderer. Miren was last reviewed November12, before Kiri November13 and Natsu November14; newer eligible characters already have pending reviews. Kuro was the previous run and has another new sheet, but is not repeated. Open PR inventory through74 has no pending Miren review. Prior v03 contact correction is retained, not counted as new work.

Downloaded both Library poses.png (libfile_d1ff3abafd6c8191b96ed967dfd7a895) and miren_jump_v02_poses.png (libfile_53187fce6504819180fbda566f8b1746). Both exactly match repository SHA256 9f2737479e35760455f14513c407be767e93aa5f9e95acbcc029fe78d69f168c. No newer native drawing was established. This study's silver hair/oxblood costume remains provisional versus canonical pale gold hair/red armour; identity was preserved rather than silently redrawn.

## Sequence and findings

192x128 RGBA, 3x2 cells of64x64, zero gutters, pivot32,56. MJ01 hover, MJ02 coil, MJ03 ascend, MJ04 suspend, MJ05 dive, MJ06 recoil. One4400ms nonlooping Jump sequence. Source phase timing: hover0-400, coil400-800, ascent800-1200, suspend1200-1900, dive1900-2140, contact2140-2220, recoil2220-2550, return2550-3300, finalhover3300-4400. Five airborne turn slots are compressed to700ms for the study; not an engine timing claim. No new timing assumption except0.5x inspection speed. GIFs repeat for review convenience.

The coil anticipates the spear-first launch and dive; suspension is a deliberate hold. Miren remains airborne, so planted-foot criteria do not apply. The v03 target-following contact fix is present. At3300ms the body switches from spread-leg recoil to compact hover while the registered anchor is continuous. recovery-seam.png shows the abrupt head/leg/spear change. Six-pose art cannot be declared smoothly resolved from anchor continuity alone. No suitable recovery redraw was completed. Costume/face/volume continuity and secondary motion remain artistic concerns, not automatically removable stray pixels.

## Evidence and limitations

Rebuilt pose-only normal4400ms and half-speed8800ms GIFs from the current PNG, with source pose exposure durations. Every decoded exposure matches the source composite and duration. These intentionally omit stage translation/effects, so they are not staged-action playback proof. Existing source render.js remains authoritative. All six frame bounds fit8px padding, binary alpha,21opaque colours. Nearest-neighbor enlargement introduces no blur. No changed sequence and no manufactured before/after correction.

Live motion was not visually inspected this run. Native computer APIs are disabled; no successful alternate playback inspection was completed. Reference videos named in the prior brief were not replayed. Arc rhythm, contact in motion, follow-through, perceived stutter, terminal transition and engine scheduler remain unverified. This is a partial evidence update, not completion of the requested professional animation correction. Keep PR draft.

Repository tools/check.sh result is included. Existing Quick Song/Delay warnings are already tracked in implementation-status; unrelated creature advisories remain. No gameplay/import changes. Reuse this review branch/PR on retry, and rotate to another character on the next independent review.
