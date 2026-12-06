# Sprite animation corrections log

Every correction made to a generated sprite animation or sprite sheet, newest first. Read this before generating or changing any animation. Each entry is a worked example of what went wrong the first time and what fixed it.

Rules that apply beyond one creature also go, in short form, under **Standing rules** in `../SKILL.md`.

## Entry template

Copy this block to the top of the Log section and fill in every field.

```markdown
### YYYY-MM-DD · <creature> · <clip, bone or sheet part>
- **Reported problem:** what looked wrong, as the user described it or as you saw it (attach or name the snap.js contact sheet if one was made).
- **Original generation:** what was generated and why it produced the problem (the exact values or code: pivot, rest rotation, keyframes, part art, prompt wording).
- **Root cause:** the actual mistake. One of: rig fit (pv / at / r / s), clip motion (timing, curve, amplitude, loop seam), draw order (z), missing or unsuitable sheet art, tooling.
- **Solution implemented:** what changed, with before → after values or a short diff. Name the commit if there is one.
- **ChatGPT revision:** (only if the sheet had to be regenerated) the revision text sent, and whether the returned sheet needed further fixes.
- **Rule for next time:** the check or habit that would have prevented it. Promote it to Standing rules in SKILL.md if it is general.
```

## Log

### 2026-12-06 · Hisui · Water planted boot contours
- **Reported problem:** HW03..HW07 boot contact edges and highlights flicker during the held casting phase; see v03 boot comparison.
- **Original generation:** PR48 v02 inherits per-key boot raster variation from PR46, despite fixed actor position and no foot-lift instruction.
- **Root cause:** inconsistent sheet art in local rows82..85, separate from entry/settling registration shifts.
- **Solution implemented:** copy HW02 rows82..85 into HW03..HW07 in PNG and matching ORA layers. Exactly203 pixels change; preserve all other pixels, v02 fringe repair, palette, pivots and exposure timing.
- **Verification:** all eight still frame pairs and lower-leg joins inspected; decoded GIF pixels/delays, bounds, alpha, palette, ORA,4x and repository checks pass. Live playback unavailable, entry/settling shifts and broader artistic continuity unresolved, engine untested. Draft remains required.
- **Rule for next time:** constrain canonical boot patches to a verified held phase and inspect the ankle join; do not flatten intended whole-body pose changes or call static evidence motion approval.

### 2026-11-22 · Hisui · Water HW08 fringe
- **Reported problem:** a detached dark pixel appears beside the upper torso in the350ms settling pose; see the before/after frame sheet.
- **Original generation:** PR46 commit `b6ebeee6f0bf0d2cf8eb08490c5c53b444587649`, HW08 local(37,49), RGBA(36,27,30,255).
- **Root cause:** isolated sheet art without a matching body connection or authored particle path.
- **Solution implemented:** clear atlas(325,145) in versioned PNG and existing ORA layers. Exactly one pixel changed; all other art, geometry, palette, timing and pivots remain exact. See `assets/player-sheets/hisui-water-v02/`.
- **Verification:** all eight frame pairs viewed and before/after1x/0.5x live playback sampled. Pixel, bounds, alpha, palette, ORA, GIF and4x checks pass. Repository checks exit0. Continuous motion review, broader contour cleanup and engine integration remain incomplete; draft required.
- **Rule for next time:** compare isolated pixels to adjacent poses and particle intent before removing them. Do not equate a successful local cleanup with complete animation approval.

### 2026-11-16 · Tetsugi · Chakra registration and grounded pivot
- **Problem:** new generated keys carried alpha haze and slightly varying shoes. A reused actor pivot(48,88) left a one-pixel gap above the ground despite the native shoe edge ending at row86.
- **Cause:** generated raster variation and an inherited anchor that did not match the newly measured source, not an intended levitation.
- **Solution:** `assets/party-fx/tetsugi-chakra-v01/build.py` uses alpha threshold200 and sheet-wide24/16-colour palettes; all actor keys share TC01's y81..88 shoe strip. Actor pivot changed from(48,88) to(48,87), placing last shoe row179 directly above scene baseline180. Renderer and import metadata use the same pivot. No other actor/action asset changed.
- **Verification:** actual bounds, shoe equality,4x replication,ORA recomposition,3600ms output and cue/cleanup tests. GIMP playback sampled at1x/0.5x before the final anchor correction; rebuilt outputs checked afterwards. Full continuous review, artistic approval and engine testing remain incomplete.
- **Rule:** derive foot pivots from the last occupied row of the new asset; never inherit a prior character's pivot without measuring. Preserve source sheets and distinguish generated keys from a finished action.

### 2026-11-16 · Kuro · Dark casting KD03 fringe
- **Reported problem:** an isolated dark pixel appears below trailing hair in the 140 ms raised-palm exposure.
- **Original generation:** PR25 actor atlas at commit `0910e540074d0127b1afc0a0ef5a53c3d6bd4b23`, KD03 local (64,64), RGBA (22,18,25,255).
- **Root cause:** stray sheet art, visually disconnected from hair and without a matching particle path.
- **Solution implemented:** set only atlas (256,64) to transparent in versioned PNG and existing ORA layers. Other seven cells, remaining pixels, palette and timing unchanged. See `assets/player-sheets/kuro-casting-v02/`.
- **Verification:** all eight poses viewed; normal/half-speed live playback sampled and changed exposure paused. Exact pixel, palette, bounds, padding, contact-row, ORA and decoded GIF checks pass. Broader artistic cleanup, continuous motion judgment and engine compatibility remain incomplete; draft required.
- **Rule for next time:** inspect isolated components against adjacent poses and intended effects before removal. Detached pixels can be deliberate particles; never delete every disconnected component automatically.

### 2026-11-15 · Kuro · new Dark action source registration
- **Reported problem:** generated transparent sheets contained low-alpha backdrop fringe and slight planted-boot variation; the first review canvas clipped its final labels. A seek-back test could re-arm damage.
- **Original generation:** eight casting keys and eight fold keys at1536x1024; alpha maxima254/253 and nonzero background haze. Actor cells share the same generated foot row but not identical boot pixels.
- **Root cause:** generated raster cleanup/registration and preview event-state ownership, not a change to the combat system.
- **Solution implemented:** `assets/party-fx/kuro-dark-v01/build.py` thresholds alpha at200, uses one sheet scale and palette, and copies KD01 local y85..88 into all planted poses. Review canvas536 to552px high. Target glow radius70 to64 preserves scene margins. `render.js` seek disarms passed cues without re-arming history. Preview target labels stay outside imports. At1830ms the target emerges above closing folds, exposing recoil previously obscured by the opaque cavity.
- **Verification:** actual atlas/palette/alpha/4x/ORA and rendered timing checks, 3401 state samples, 341 rendered bounds samples and replay/seek tests. GIMP reopened the casting ORA and sampled GIF playback at1x/0.5x; full continuous review and engine testing remain incomplete. See the package validation, not a production approval.
- **Rule for next time:** validate generated alpha numerically, inspect planted feet as a shared strip, and test backward seek after a hit. Do not confuse live samples with complete continuous animation review.

### 2026-11-14 · Natsu · eight-pose Cure halo rims
- **Reported problem:** halo face rims change silhouette and shading between casting poses; see natsu-cure-v03 labeled sheet and before/after GIFs.
- **Original generation:** v02 eight-pose study, 96x96 cells, contains inconsistent face outlines; its prior foot registration fix is retained.
- **Root cause:** inconsistent sheet art, distinct from intended face turning in cast.json.
- **Solution implemented:** reuse idle rim pixels at head-relative integer offsets in frames 1-6, protecting original inner facial features. Exactly 636 pixels changed; all other pixels, palette, geometry and timing retained. See assets/player-sheets/natsu-cure-v03/build.py and README.md.
- **Verification:** all eight poses inspected; original and final exports played at 1x/0.5x in GIMP. Exact decoded GIF/palette/alpha/bounds/unchanged-region checks pass. Head/hair/boot variation and engine integration remain unresolved; draft, not a production pass.
- **Rule for next time:** separate rigid equipment rims from intentionally turning or expressive internal features before propagating a canonical patch. Reimport the final rebuilt export before playback inspection.

### 2026-11-12 · Miren · Jump contact during target recoil
- **Reported problem:** the spear tip stays at x=120 while the target/wound moves to x=115 during the 2140-2220 ms contact hold.
- **Original generation:** v02 already attached the incision to targetX but held the attacker anchor at x=138. Tip local(14,51), pivot(32,56), gives tip x=anchorX-18.
- **Root cause:** choreography attachment error. Target recoil and the attacker contact hold used different reference positions.
- **Solution implemented:** during contact, anchorX=138+(targetX-120); begin recovery at x=133 rather than 138. No sheet pixels, cell geometry, timing, y motion or cues changed. Source, before/after renderers and previews are in `assets/player-sheets/miren-jump-v03/`.
- **Verification:** all six poses and contact-boundary stills inspected; 4401 state samples confirm zero contact error and continuous release. Normal/slow videos rebuilt and decoded. Live playback blocked by Chromium socket permissions; engine and artistic review incomplete, draft required.
- **Rule for next time:** when the recipient recoils during a held contact pose, inspect both the attached wound and attacking limb/weapon at the same timestamps. Preserve the release position when the attacker detaches. Do not confuse effect registration with complete contact registration.

### 2026-11-11 · Natsu · idle registration
- **Reported problem:** idle2/idle3 shift left during stationary breathing.
- **Root cause:** imported pose registration; upstream cause unresolved.
- **Original generation:** idle specification calls for breathing, not a sideways step. Lower-foot mask mismatch against idle1 drops from139/146 pixels to35/32 after registration.
- **Solution implemented:** translate idle2 and idle3 (+6,0). No drawing changes; other52 cells and all timings unchanged. See assets/player-sheets/natsu-idle-v02/build.py.
- **Verification:** all54 poses inspected as stills; pixel/alpha/palette/padding and lossless preview checks pass. Chromium socket permission blocks live playback. Draft, not production-approved.
- **Rule for next time:** anchor stationary breathing to planted feet; preserve legitimate bobbing and hair motion. Inspect runtime atlas independently of raw-source repairs.

### 2026-11-10 · Kiri · imported idle3 weapon and registration
- **Reported problem:** the lowered sword vanishes in idle3 and the body shifts left against idle2.
- **Original generation:** the source omits idle3's sword although idle frames require the weapon lowered; the 96 px imported cell also has a measured 5 px left offset.
- **Root cause:** missing sheet art; registration error visible in the imported frame. The importer uses a common idle1 anchor, so the exact upstream cause of the offset is unresolved.
- **Solution implemented:** translate idle3 (+5, 0), copy 126 existing opaque sword/grip pixels from idle2 using the polygon in `assets/player-sheets/kiri-idle-v02/build.py`. Preserve the other 53 cells, 96 px geometry, 240 ms idle slots and all other animation metadata. Update the installed lossless WebP and supply native PNG plus previews.
- **Verification:** all 54 poses inspected as stills; unchanged-cell, palette, alpha, padding, PNG/WebP parity and decoded APNG checks pass. Live playback blocked by browser launch/socket and local-URL policies. Not production-approved; draft PR required. Full source reconciliation and limitations are in `assets/player-sheets/kiri-idle-v02/README.md`.
- **Rule for next time:** compare weapon continuity and planted-foot registration through every idle slot; distinguish the imported atlas from an already repaired raw source. Do not infer visible damage from RGB in fully transparent pixels or claim frame pacing from stills.

### 2026-10-25 · Platform routing and Kiri source sheet
- **Reported problem:** ChatGPT sessions were producing image handoff prompts instead of rendering player-character sheets.
- **Original generation:** the skill said "Sprite sheet art is generated in ChatGPT, not here" and always asked the user to copy a prompt elsewhere.
- **Root cause:** workflow assumed Claude from the skill's directory rather than identifying the running platform; player-sheet guidance was missing.
- **Solution implemented:** AGENTS.md and the shared skill now route ChatGPT/OpenAI Codex to direct image generation and Claude to one copy-paste prompt. CLAUDE.md already imports AGENTS.md. Added player references/output conventions and an explicit unavailable-tool fallback. Preserved the creature integration workflow and existing animation corrections.
- **ChatGPT revision:** generated Kiri from the embedded portrait/sprite, then removed fused torso sleeves and corrected the arm and leg segmentation. A broad arm correction inadvertently produced complete legs and a stray hand in the leg row; a second prompt named that exact row and required two thighs plus two lower legs. Full prompts and review are in [the generation record](../../../../docs/sprite-requests/kiri-2026-10-25.md).
- **Verification:** inspected the rendered sheet and measured 1536 × 1024 RGBA with 943,598 fully transparent pixels. Maximum alpha is 254; source art still needs edge, scale and joint-fit checks when integrated. No atlas, animation or runtime claim.
- **Rule for next time:** determine platform from session identity/tools; render on ChatGPT. Name each limb segment by its two joints and inspect all parts after a correction, because edits can change unrelated anatomy.

### 2026-10-25 · Shared playback and creature fitting
- **Reported problem:** improve animation quality and reliable fluid playback across the viewer and battle.
- **Original generation:** actions and idle both restarted at zero; clip time discarded visible frame time above 50 ms while hit reactions used wall time. Ghosts wrapped backwards into a future action frame. Framing sampled idle only. Battle smoothing switched at `k * dpr = 1.5` and the viewer defaulted to Crisp.
- **Root cause:** clip transitions, loop seams, inconsistent clocks, idle-only framing and expensive per-strip drawing. Ostrel smoke used a modulo sawtooth and jumped every two seconds. Puppeteers bodyB had pivot `[90,150]` outside its 192×146 sprite. The Whisperer's independently fitted sleeves left the elbow visibly disconnected.
- **Solution implemented:** shared continuous-idle/action sampling, 160 ms interruption blend, 120/220 ms action edge envelopes, cached position/velocity seam correction and whole-cycle warps. Visible frames up to 250 ms retain elapsed time; suspension pauses visual clocks. Ghost history is clamped to the action's past. Bounds sample all body clips. Smoothing is consistent and isolated part canvases have two-pixel padding. Sheets are decoded and parts prewarmed before battle; low detail reduces decorative cost without changing bone poses or duration. bodyB now uses pivot `[90,140]` and attachment `[140,269]`, preserving its rest placement. Whisperer upper-arm fit changed from `[212,212,32,0.66,false]` to `[224,199,16,0.86,false]`; forearm fit from `[286,190,-55,0.62,false]` to `[282,205,0,0.86,false]`, with elbow pivot `[36,108]` replacing `[90,120]`. Ostrel smoke uses a two-second sine drift. Undertow overshoots to 1.12 with a 90 ms tail/fin lag; hair and ancestors settle after impact; Offbeat retains a brief 60 ms snap.
- **Verification:** Node checks sample all 22 rigs / 88 clips, including six shared battle rigs, loop derivatives, action boundaries and interrupted transitions. Chromium checks render all clips and exercise controls, missing-sheet fallback, reduced motion, suspension and a six-rig CPU-throttled profile. `snap.js` supports seam, extrema and continuous-idle sequence captures. Attachment-box warnings remain visual review prompts; they do not establish a missing painted joint. Performance results are machine-specific.
- **Rule for next time:** keep preview and battle sampling in parity, compare seam velocity as well as pose, and test transitions at a nonzero idle phase. Do not use still samples as proof of frame pacing. Preserve intentional discontinuities inside horror clips; correct accidental wrap and transition discontinuities.
