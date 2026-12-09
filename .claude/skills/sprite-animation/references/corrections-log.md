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

### 2026-12-09 · Tetsugi · Counter ward source contamination
- **Reported problem:** the first generated ward sheet embedded a complete robed figure in every cell, making it unusable as a standalone effect atlas.
- **Original generation:** a transparent 1536x1024, 4 by 2 effect request described the ward as surrounding a standing monk. The model treated that spatial description as a request to draw the monk.
- **Root cause:** unsuitable sheet art caused by prompt interpretation, not runtime draw order.
- **Solution implemented:** reject the contaminated sheet and run an image edit that removes every person, robe, face, weapon, shadow, and dark halo while rebuilding eight effect-only interiors. The corrected source is then alpha-thresholded at 200 and packed with one fixed transform and shared 16-colour palette.
- **ChatGPT revision:** “Remove every human figure, robe, face, hair, body, costume, weapon, shadow, dark halo, and background completely. Preserve only the eight centered ward-effect designs.” The returned sheet needed only deterministic alpha, palette, and size cleanup.
- **Rule for next time:** describe an effect's attachment volume without naming a visible actor, and inspect the raw generated source before building the atlas.

### 2026-12-06 · Hisui · Water planted boot contours
- **Reported problem:** HW03..HW07 boot contact edges and highlights flicker during the held casting phase; see v03 boot comparison.
- **Original generation:** PR48 v02 inherits per-key boot raster variation from PR46, despite fixed actor position and no foot-lift instruction.
- **Root cause:** inconsistent sheet art in local rows82..85, separate from entry/settling registration shifts.
- **Solution implemented:** copy HW02 rows82..85 into HW03..HW07 in PNG and matching ORA layers. Exactly203 pixels change; preserve all other pixels, v02 fringe repair, palette, pivots and exposure timing.
- **Verification:** all eight still frame pairs and lower-leg joins inspected; decoded GIF pixels/delays, bounds, alpha, palette, ORA,4x and repository checks pass. Live playback unavailable, entry/settling shifts and broader artistic continuity unresolved, engine untested. Draft remains required.
- **Rule for next time:** constrain canonical boot patches to a verified held phase and inspect the ankle join; do not flatten intended whole-body pose changes or call static evidence motion approval.

### 2026-12-06 · Natsu Cura · torso registration and alpha haze
- **Problem:** generated hands have translucent haze; inherited ground pivot would misplace torso contact.
- **Solution:** alpha220 threshold, shared16-colour palette, full-cell registration and pivot64,64 at world104,140. Preserve PR81 actor pixels.
- **Verification:** bounds/alpha/ORA/4x and decoder/control tests; static light/dark review only. Live review unverified.
- **Rule:** choose the attachment anchor for the new effect, not the previous spell; do not equate decode checks with artistic approval.

### 2026-12-05 · Natsu Arise · generated haze and baseline
- **Problem:** generated shroud/recovery art carried partial-alpha haze and inconsistent bottom placement.
- **Solution:** alpha220 threshold, sheet-wide24/16-colour palettes, recipient baseline87/effect root106 registration. Preserve Natsu PR81 pixels unchanged.
- **Checks:** native alpha/bounds, exact4x and ORA recomposition; still review only, no live approval.
- **Rule:** measure attachment points and retain source evidence; decoding does not certify motion quality.

### 2026-12-04 · Natsu · Cure planted boot pixels
- **Reported problem:** boot soles and highlight clusters vary during a planted cast; v03 already flags boot-volume drift. All eight keys and enlarged boot crops were inspected.
- **Original generation:** eight 96x96 study cells, baseline86; active-pose soles expand one pixel against identical idle/settle endpoints. Earlier registration and halo repairs did not address boot artwork.
- **Root cause:** inconsistent sheet art, not timing or a deliberate step. Original generation prompt unavailable; no prompt-based root cause is asserted.
- **Solution implemented:** copy idle half-open boxes(34,83,47,87) and(54,83,66,87) into frames1-6. 304 pixels changed, no other pixels or timing altered. See assets/player-sheets/natsu-cure-v04/build.py and README.md.
- **Verification:** final native sheet reopened; all eight static poses and patch boundaries inspected; exact palette/alpha/bounds/unchanged-region/GIF pixels and delays pass. tools/check.sh passes. Live playback, full artistic cleanup and engine compatibility incomplete; draft required.
- **Rule for next time:** for a genuinely planted cast, inspect sole width and highlight stability as well as baseline. Keep upper-leg weight shifts and intended particles outside the repair. Decoding a GIF is not live playback verification.

### 2026-12-04 · Natsu · Regen root registration
- **Problem/root cause:** new generated seed/lantern drawings have different heights; centre-aligned cells make growth appear to float above its root. Generated alpha haze also survives naive import.
- **Solution:** threshold effect alpha180 and use a shared16-colour palette without dithering. Register first7 drawings by measured lower alpha bound to last occupied row105, pivot(64,106), world(104,180). Eased growth transforms use that same pivot. Keep all corrected PR81 Natsu pixels unchanged.
- **Verification:** actual exported bounds, binary alpha, source equality, fixed boots, layered ORA reconstruction, exact4x,4600ms decoding and control logic pass. Light/dark stills inspected; live playback and engine testing unverified. This is pre-playback cleanup, not an artistic pass.
- **Rule:** measure the growing form's attachment point and transform around it; do not inherit a midair effect pivot for grounded growth.

### 2026-12-03 · Kuro Darkga · contact after downward reveal
- Problem: contact/recoil was2400ms, while the150ms pillar reveal starting2400 reached the ground2550.
- Cause: cue used emission start rather than visible contact.
- Fix: contact2550, recoil peak2660, settle3000, light accent2550; rebuilt movies and validation.
- Ground registration: DF06 occupied bottom is104; changed pillar pivot112 to104 so the impact base meets baseline180 instead of floating8px above it.
- Prevention: calculate contact from the reveal endpoint and inspect target response against it. Found by code/still review, not live playback.

### 2026-12-02 · Kuro Darkra · browser pixel scale

- Problem: inherited player CSS used `width:100%` inside a 1100px container, shrinking a 1536px render to a noninteger display scale.
- Cause: responsive layout overrode the authored exact 4x pixel presentation.
- Fix: the new Darkra player uses explicit 1536x864 CSS canvas dimensions and a scrollable container; pixel art remains 4x at browser 100% zoom. Native and 4x export equality is separately checked.
- Prevention: do not silently fit pixel previews to arbitrary container widths. Smooth light stays in its separate authored layer. This was a code-inspection correction, not a live-playback finding; browser review is blocked.

### 2026-12-02 · Kiri · Lullaby actor registration
- **Problem:** three stationary humming cels slide left against idle; bottom boot-span centres48.5,40,36.5,38.5px despite a fixed stage pivot and no step.
- **Original generation/root cause:** four reused96x96 cels in `assets/party-fx/kiri-lullaby-v01/actors.png` retained inconsistent source registration. The idle sword tip must be excluded from the foot measurement.
- **Solution:** versioned actor-only sheet in `assets/player-sheets/kiri-lullaby-v02/`; translate limit1(+8,0), limit2(+12,0), limit3(+10,0), leave idle unchanged. Result centres48.5,48,48.5,48.5px. All visible pixels, palette, geometry and3200ms timing retained. No generated redraw.
- **Verification:** all four before/after stills inspected; exact pixel/alpha/palette/bounds and rebuilt normal/slow APNG checks pass. Cloud browser local player refused connection; live playback not inspected. Source shading/volume, sword transition, effect-root reattachment and engine compatibility remain unresolved; draft, not approved.
- **Rule:** isolate actual boot contact from weapons/particles when measuring planted registration. Moving a cel also moves its mouth/hand attachments; provide offsets and reattach full-action effects before integration.

### 2026-12-01 · Kuro · Drain KR04 sleeve speck
- **Problem/root cause:** generated art left a disconnected dark sleeve pixel at local(35,67), absent from adjacent poses.
- **Solution:** atlas(323,67) RGBA(41,31,49,255) to transparent in PNG/ORA, assets/player-sheets/kuro-drain-v02. All other pixels/timing unchanged.
- **Verification:** static before/after, exact one-pixel diff, bounds/alpha, decoded preview timing and ORA merged parity. Live playback/engine approval incomplete; draft.
- **Rule:** preserve intentional drifting hair and particles; remove only visually confirmed stray components.

### 2026-12-01 · Kuro Doom · rotation buffer isolation
- **Problem:** repeated scene renders lost parts of the hourglass interior.
- **Cause:** reading and replacing image data on the same transient canvas caused renderer buffer reuse artifacts.
- **Solution:** inverse nearest rotation now reads a source canvas and writes a separate destination canvas. Rebuilt all exports. Generated alpha haze also thresholded at180 before 16-color packing.
- **Verification:** revised light/dark stills retain complete glass and sand; technical raster/timing/decoder checks recorded in package. No live playback pass: native browser launch produced no window.
- **Rule:** keep raster source and destination independent, and compare repeated renders on both backgrounds.

### 2026-11-30 · Kuro · Drain residue, hand anchor and receiving scale
- **Problem:** generated final residue disappeared under alpha 200; casting hand anchors differed from an early estimate. Live GIMP sample showed receiving loops covering too much hand/torso.
- **Cause:** faint intentional DF08 alpha, attachment measurement and oversized effect source fit.
- **Solution:** threshold 40 only for DF08; all other cells 200. Measure each cleaned palm and make return end (300,138), exactly KR10 palm. Keep first five effects 96x112; reduce DF06..08 to 72x84 centred in 128 cells. Actor boots use only central 36x6 mask, not full cape row.
- **Verification:** native sheets/stills inspected, full exports rebuilt, raster/timing/cues/4x/ORA checks. Playback sampled 1x/0.5x before receiving reduction; full revised continuous review and engine tests remain unverified. No separate review-task file changed.
- **Rule:** check every effect cell is nonempty after alpha cleanup; attach to measured native hands and judge receiving scale against the actor in scene.

### 2026-11-29 · Sayo · Haste raster registration and activation
- **Original generation:** actor request1536x1536 returned1254x1254. Both source sheets contain low-alpha haze. A copied fixed-cell slicer would miscut the12keys; antialiased rotation would soften the pendulum contour.
- **Root cause:** generated dimensions and runtime resampling assumptions, not intended actor travel.
- **Solution:** proportional4x3 source boundaries, common60x80 actor reduction, measured baseline86, narrow central boot mask(30,80,36,6); threshold200 and shared24/16colour palettes. Rotated effect parts use inverse nearest sampling at integer angles/positions. Crest timing changed from2200to2000ms, HP04hold500to300 andHP05hold500to700, retaining2500ms effect total and aligning the crest with activation.
- **Verification:** twelve poses visually inspected; no actor component smaller than5pixels. Actual binary alpha, boot equality, bounds, ORA,4x,4600ms and276render-slot checks pass. Playback sampled in GIMP at1x/0.5x; continuous artistic approval and engine tests remain incomplete. PR66's separate Shell contour repairs are preserved.
- **Rule:** measure generated canvas dimensions before slicing; preserve legitimate floating choir faces; keep smooth echoes on their own layer. A frame-count or component check is not motion approval.

### 2026-11-28 · Shio · Shell facing and registration
- **Reported problem:** generated actor faced right despite the left-facing prompt and source alpha included low-opacity haze. Whole-width foot-strip reuse can propagate cloth artifacts, as the inspected Protect PR60 records.
- **Root cause:** generated direction/alpha variation and overly broad registration masks, not intended actor travel.
- **Solution:** `assets/party-fx/shio-shell-v01/build.py` flips every actor source horizontally, removes alpha below200, applies one sheet scale and24/16-colour palettes, aligns measured boots, and propagates only local x30..65/y80..85. Effects remain separate and fixed at224,132. Recovery uses SS04/03/02 before SS08 to avoid one immediate arms-open-to-down jump.
- **Verification:** native bounds/alpha/palette/registration, exact4x, ORA recomposition, runtime cues and decoded outputs checked. GIMP1x/0.5x playback sampled; no full continuous or artistic/engine approval. Small skin/palm eyes and contour transitions remain review risks.
- **Rule:** check actual facing and alpha before slicing; isolate boots from trailing cloth; preserve new source files and record observed rather than assumed playback quality.

### 2026-11-28 · Shio · Shell hair strand continuity
- **Reported problem:** SS02/03/04/06 trailing hair tips detach from their strand. See shio-shellcast-v02/hair-breaks.before-after.png.
- **Original generation:** PR64, commit11ffd750e67021a75507326cd2fcb597d1855253, eight96px cells. Alpha gaps interrupt the existing contour; not an authored particle effect.
- **Root cause:** sheet-art contour gaps after generated-raster cleanup/resampling.
- **Solution implemented:** add one opaque outline pixel per gap: SS02(64,42), SS03(65,42), SS04(66,42), SS06(69,40), sampling each adjacent tip colour. Four pixels total, other pixels/timing unchanged. Patch original ORA ink layer too.
- **Verification:** all8static keys inspected; original/final playback sampled at1x/0.5x. Pixel/alpha/palette/bounds/ORA/4x/decoded-GIF checks pass. Artistic and engine review incomplete; draft, not a pass.
- **Rule for next time:** trace detached dark fragments through neighboring poses before deletion. When they are existing hair tips, reconnect the contour rather than removing intentional secondary motion. See assets/player-sheets/shio-shellcast-v02/build.py for exact edits.

### 2026-11-27 · Kugai · Protect KP06 cape fringe
- **Reported problem:** four opaque pixels detached below the lifted cape in KP06. See `assets/player-sheets/kugai-protect-v02/frames.before-after.2x.png`.
- **Original generation:** PR58 `build.py` copied the full KP01 local y80..85 strip into all poses to stabilise boots. The strip also contains cape p