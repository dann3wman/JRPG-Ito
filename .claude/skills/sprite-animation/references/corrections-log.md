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

### 2026-12-19 · The Whisperer · raised arm (upperArmR, forearmR, cupHand)
- **Reported problem:** Dan: "The rigging on the arm is all wrong." On his phone (Leaning in, 2.72 s) the sleeve cuff, a thin forearm and the cupped hand read as separate pieces with no elbow. After the first fix, two flaws remained: a dark line across the wrist and the sleeve's cuff rim showing above the elbow fold.
- **Original generation:** the arm bones used `upperArmR` (a near-horizontal sleeve whose open cuff faces the viewer) fitted `[214,200,14,1.13,false]`, and `forearmR` (a forearm slice with its own second open cuff) fitted `[280,221.5,-3,0.63,false]` behind the sleeve. The sheet's `upperArmL` (hanging sleeve) and `forearmL` (forearm rising from a closed elbow fold) were unused, though they match the assembled reference.
- **Root cause:** unsuitable sheet art chosen for the bones, then slice cut edges left visible at the joints: the cupped hand's sprite ends in an outlined cut that lies across the forearm, and the hanging sleeve's cuff band is about twice as wide as the elbow fold, so no fit can tuck it under the fold.
- **Solution implemented:** the bones keep their ids but now draw `upperArmL` (`pv [35,50]`, fit `[195.9,206.5,-23.5,0.99,false]`, z 2.2) and `forearmL` (`pv [38,95]`, fit `[279.6,222.2,-1.2,0.78,false]`, z 2.3, drawn over the sleeve's end). Fits were registered against the assembled reference with link constraints (shoulder over the bodice armhole, sleeve end under the fold, forearm top under the hand). New viewer-only bone field `trim: { keep, ink }` cuts a sprite to a polygon and redraws an outline along the cut: `cupHand` keeps `y < 128`, so its wrist outline is gone and the forearm runs on under the hand; `upperArmR` drops the cuff band beyond the line `(148,94)-(108,94)-(90,160)-(60,188)` and inks that line, so the sleeve meets the fold with one clean edge. Whisperer v6 and v7.
- **Verification:** rest pose and all four clips (Leaning in, Whisper, Silence, Exposed) rendered headless against the reference, sprites on and bones on; `tools/check.sh` passes.
- **Rule for next time:** before fitting a joint, check whether the sheet already has a slice drawn for that joint (an elbow fold, a bent knee) and whether the audit lists it as unused. When a slice's own cut edge shows at a joint, trim it under the covering part instead of stacking parts until the line hides.

### 2026-12-15 · Shio · Foresee generated-grid registration
- **Reported problem:** the generated 4x2 sheets were 1774x887, so an importer that assumed evenly divisible source dimensions failed before any atlas could be built. The eight actor keys also had small planted-boot variation.
- **Original generation:** eight new Shio palm-eye poses and eight broken-turn omen keys were generated on visually regular 4x2 transparent sheets. The first builder inherited a fixed 384x512 source-slot assumption and a copied boot-strip repair from an older action.
- **Root cause:** tooling assumptions and generated raster registration, not authored motion.
- **Solution implemented:** derive rounded cell boundaries from the actual sheet width and height, resample every complete slot with one shared transform, and align only the measured lower-foot centroid. Do not copy another action's boot pixels. The resulting eight foot centroids span less than two native pixels and preserve each pose's robe and hand art.
- **Verification:** source segmentation, binary alpha, 24/16-colour atlases, pivots, safe bounds, exact 4x previews, ORA recomposition, 252-frame renders and decoded outputs pass. Continuous browser playback review is recorded in the package validation.
- **Rule for next time:** derive generated-grid boundaries from measured sheet dimensions, because a visually regular grid is not guaranteed to divide evenly. Register planted feet by a narrow measured feature and preserve action-specific pixels.

### 2026-12-15 · Sayo · Quick Song context alpha and terminal hold
- **Reported problem:** automated layer validation found partial alpha in the crisp pixel layer, and the first decode rule incorrectly required the terminal scene to match the opening frame.
- **Original generation:** the supporting ally was composited at global alpha 0.72 and its reused PNG retained soft alpha. The validation script inherited an initial-pixel parity assertion from a self-target spell even though Quick Song intentionally holds the advanced turn token.
- **Root cause:** unsuitable compositing rule and an action-inappropriate terminal assertion.
- **Solution implemented:** threshold the supporting ally at alpha 128 and draw it fully opaque; move all translucency to the separate 768x432 light layer. Replace terminal pixel parity with an explicit three-slot token hold and replay-reset check.
- **Rule for next time:** pixel-layer validation must include supporting context art. Choose terminal checks from the action's documented cleanup or hold policy instead of inheriting initial-pixel parity.

### 2026-12-15 · Miren · Jump recovery
- **Reported problem:** MJ06 spread-leg recoil holds until an abrupt MJ01 switch at3300ms; prior December1 review left this unresolved.
- **Original generation:** six64×64 poses; return2550–3300ms always used pose5 despite the decelerating arc.
- **Root cause:** clip motion, missing recovery pose selection within the return phase.
- **Solution implemented:** reuse compact MJ04 at3000–3180ms, then MJ01 from3180ms. Preserve all coordinates, contact/cues,4400ms duration and PNG bytes. Artifact commit6a65d181d07545eac77fd60ae19e9950d8183017; draft PR112.
- **ChatGPT revision:** no raster regeneration. Source identity and all six cells preserved.
- **Verification:** 4401 integer-ms states checked, only300 pose states changed; native bounds/alpha/palette/4x and GIF duration checks pass. All six poses and recovery stills inspected, live playback sampled at1x/0.5x. Continuous artistic review, engine testing and complete current-head repository checks remain outstanding.
- **Rule for next time:** inspect pose selection through the deceleration phase, not only anchor continuity. Reuse an existing suitable silhouette before adding indiscriminate frames, and keep partial playback evidence distinct from motion approval.

### 2026-12-14 · Hisui · Double Cut terminal hold
- **Reported problem:** continuous normal and half-speed browser playback showed a 1400 ms ready hold after Hisui had already returned home, padding the cleanup.
- **Original generation:** the final DC01 exposure was 2140 ms in a 4200 ms action; return motion ended at 2800 ms, leaving 1400 ms of static ready pose.
- **Root cause:** clip motion timing. The terminal verification hold was longer than the visual recovery needed.
- **Solution implemented:** shorten the final DC01 exposure 2140 to 1540 ms and total duration 4200 to 3600 ms. Preserve both contacts, damage cues, all effect timings, target recoil, travel keys through return, and the 800 ms post-return verification hold.
- **ChatGPT revision:** none. No source raster or pose changed.
- **Rule for next time:** inspect the time between return completion and action completion during continuous playback; retain enough terminal hold to verify cleanup without padding the move.

### 2026-12-14 · Hisui · Double Cut afterimage layer
- **Reported problem:** the first render validation found partial alpha in the native pixel layer at 540 ms.
- **Original generation:** runtime dash afterimages were drawn into the 384x216 actor/effect canvas at alpha 0.18, 0.30, and 0.16.
- **Root cause:** draw order and layer ownership. Fractional-opacity ghosts belong to the separately authored smooth trail layer, not the binary-alpha import layer.
- **Solution implemented:** remove all translucent ghost draws from the pixel canvas and redraw the identical actor frames and offsets on the 768x432 smooth-light canvas. Actor/effect atlas pixels, poses, timing, contacts, and motion keys are unchanged.
- **ChatGPT revision:** none. The generated raster source was suitable after deterministic cleanup; this defect was runtime compositing.
- **Rule for next time:** validate composited native alpha before encoding. Any fractional trail or ghost must be assigned to an explicitly smooth/light layer, leaving the crisp import layer binary.

## 2026-12-13: Kuro Drain canonical delivery

Merged actor review72 left the canonical action builder and player on the pre-review raster. Apply the exact KR04 sleeve-pixel repair in the builder, regenerate all delivery formats, and compare the embedded image and decoded previews with the versioned corrected sheet. Do not treat a separate reviewed atlas as integrated until the actual consumer is verified. Full continuous artistic review and engine compatibility remain incomplete.

### 2026-12-13 · Kugai Cover · generated source cleanup and contact readability
- **Reported problem:** direct source slicing retained partial-alpha haze and uneven occupied heights, the first rendered target contact read as a translucent rectangle rather than a shield impact, and published-browser playback advanced too slowly when requestAnimationFrame was throttled.
- **Original generation:** two four-by-two generated source sheets supplied eight Kugai poses and eight ward keys. The source sheets used anti-aliased transparency and differently sized drawings; the first renderer added a rectangular 72-alpha contact wash around the target.
- **Root cause:** generated sheet art needed import cleanup and common registration. The contact defect was renderer tooling, not missing art. The player capped each requestAnimationFrame delta at 50 ms, turning browser throttling into slow motion.
- **Solution implemented:** threshold actor alpha at 180 and ward alpha at 90, use one fitted scale per sheet, quantize actors to 24 colours and wards to 16, register actor baseline 86 and ward pivot (64,56), and derive the partial-alpha glow as a separately filtered screen layer. Replace the rectangular wash with a deterministic ivory-and-crimson starburst anchored to the ward contact edge. Advance the player from actual elapsed wall time; pause and replay reset the timestamp, so this does not create a resume jump. Set the stopped terminal control label to Play after the 3,800 ms one-shot completes, and restore Pause when Replay starts a new run.
- **ChatGPT revision:** no regeneration was needed after cleanup; the two generated sheets were retained as source evidence.
- **Rule for next time:** review the contact silhouette in the composed scene, not only the effect cell. Separate smooth light from crisp import art and use one measured registration policy for a generated sheet.

### 2026-12-12 · Sayo · Haste fork prongs
- **Reported problem:** SH07 closes the fork tips, SH09 loses the left prong highlight/tip, and SH10 reads as a closed ring during recovery.
- **Original generation:** twelve independently drawn keys in Haste v01. The upright fork changes topology and contrast while the hand follows its authored arc.
- **Root cause:** inconsistent equipment raster, separate from intended wrist motion and held singing poses.
- **Solution implemented:** 16 pixel edits in SH07/09/10, using cap and highlight colours sampled from SH04. Exact coordinates and old/new RGBA values are in assets/player-sheets/sayo-haste-v02/timeline.v02.json; build.py reproduces PNG and matching editable ORA layers. All other pixels and timing are unchanged.
- **Verification:** all twelve before/after static poses and fork crops inspected. Native bounds, palette, binary alpha, original feet, unchanged regions, ORA recomposition, exact4x and decoded GIF pixels/durations pass. Live normal/slow source samples inspected; revised playback and final checks are recorded in the review. Full artistic continuity and engine compatibility are not approved.
- **Rule for next time:** compare rigid equipment topology across drawn keys, especially when dark shading hides a prong. Repair the instrument without flattening hand arcs or held poses.

### 2026-12-12 · Goku · Howl apparition scale and status alpha
- **Reported problem:** the first cleaned pass independently normalized every effect cell, so the small breath knot displayed almost as large as the apparition apex. Fading pixel-layer status chevrons also introduced partial alpha into a crisp import layer.
- **Original generation:** the source effect sheet used one common 384x512 cell scale and a clear small-to-large-to-small progression. The initial cleanup fitted every occupied box separately into a 112x112 destination area, and the renderer applied opacity directly to pixel status marks.
- **Root cause:** tooling and compositing, not unsuitable generated drawings. Per-cell fitting erased authored scale progression; pixel-layer opacity violated binary-alpha rules.
- **Solution implemented:** every effect cell now uses one shared 112x149 nearest-neighbor source transform anchored to pivot (64,64). Pixel chevrons remain binary and disappear on their authored hold; only the separate 768x432 smooth-light layer fades.
- **Verification:** cleaned atlas bounds, binary alpha, common pivots, exact 4x output and ORA recomposition pass. Light/dark scenes and preparation, apex, contact, residue and recovery samples were inspected. The published player completed at normal and half speed in Chromium; pause, non-event seek, replay reset and both backgrounds were exercised. Artistic approval and engine integration remain open.
- **Rule for next time:** preserve effect size progression with one sheet-wide transform unless per-frame scaling is explicitly authored. Never fade the crisp pixel import layer; put opacity animation on a separate smooth/light layer.

### 2026-12-10 · Shio · Shell canonical hair-contour integration
- **Reported problem:** the canonical action still loaded four broken hair contours although the merged v02 review and saved PNG contained their repair.
- **Original generation:** v01 SS02(64,42), SS03(65,42), SS04(66,42), SS06(69,40) had transparent gaps. The v02 review repaired them but did not update the canonical package or its builder.
- **Root cause:** incomplete integration of a sheet-art correction, not an authored pose or timing problem.
- **Solution implemented:** install the byte-identical v02 PNG/ORA/4x in canonical v01 paths; apply the same four adjacent-strand colour copies after palette mapping in build.py; rebuild canonical review, scene exports and player. Original pixels remain in v02/source and Git history.
- **Verification:** fresh Library PNG equals repository v02 by bytes and SHA256. All eight original/final still poses inspected; normal/half-speed actor GIF playback sampled in browser. Rebuilt GIFs equal existing review evidence exactly. No timing, layout or effect-art changes. Full continuous artistic review, live player controls and engine compatibility remain incomplete; draft required.
- **Rule for next time:** check the canonical player's actual image inputs and builder against a merged correction, not only a review directory. Rebuild dependent exports and preserve independent unmerged review records.

### 2026-12-10 · Miren · Quick Hit contact registration and draw order
- **Reported problem:** the first assembled contact still hid the placeholder target behind FX05, and Miren's spear tip did not follow the target's recoil during the held contact.
- **Original generation:** the effect was composited after the target, while actor x remained 150 through the 1100 to 1180 ms target recoil.
- **Root cause:** draw order and choreography attachment, not generated source art.
- **Solution implemented:** composite the contact effect behind the target; add actor x keys 1100:150, 1180:138, 1200:138 so the fused spear follows the 12-pixel target recoil and releases without a pose pop. Rebuild all exports and validation evidence.
- **Rule for next time:** inspect target silhouette and weapon-tip contact together at recoil extrema. A target-centered wound does not by itself keep the attacking limb connected.

### 2026-12-09 · Fuyori · Mix recovery registration
- **Reported problem:** FM08 lower-vial body sits one pixel left of the preceding fixed head axis; the copied boots stay in place, then the body snaps back on FM01.
- **Original generation/root cause:** the source builder aligns each pose to a boot edge and then copies a fixed boot strip. FM08 retains a one-pixel upper-body offset. Registration and the boot patch disagree.
- **Solution implemented:** assets/player-sheets/fuyori-mix-v02/correct.py translates FM08 local rows0..79 by(+1,0), preserving rows80..95 and all other cells.1423 positions change, with the entire visible RGBA multiset unchanged. Apply the same operation to the existing ORA tone layers. Timing and layout unchanged.
- **Verification:** all eight before/after stills and final ankle joins inspected; exact unchanged-region/pixel-count/palette/alpha/bounds/ORA/4x and decoded normal/slow GIF checks pass. Public GitHub before/after GIFs sampled live at1x/0.5x. GitHub Actions run48475933756 passes tools/check.sh. Full continuous judgment, vial/hand continuity and engine integration remain incomplete. Draft, not approved.
- **Rule for next time:** after a fixed-foot patch, compare upper-body registration through recovery and inspect the ankle join. Do not hide body drift behind identical boot pixels.

### 2026-12-08 · Sayo · Counter-Melody source scale
- **Reported problem:** the initial cleaned actor keys reached local rows 6 and 7, inside the required eight-pixel safety margin.
- **Original generation:** proportional 4 x 2 source slices were fitted into 96-pixel cells with inset 8 and fixed bottom y=86.
- **Root cause:** the generated hair and choir silhouette height plus the fixed baseline left only six to seven pixels of top clearance.
- **Solution implemented:** increase the common actor fit inset from 8 to 10 while preserving bottom y=86, the planted-boot patch, proportions, pivots, and timing; rebuild every derivative.
- **ChatGPT revision:** none; the original generated raster was retained.
- **Rule for next time:** validate every cell's actual occupied bounds after registration, not only the requested fit box.

### 2026-12-08 · Ren · Delay Shot canonical player integration
- **Reported problem:** the merged v02 review fixed muzzle attachment, but the canonical v01 player and exports still used the old renderer.
- **Original generation:** canonical flash drifted from (246,139) toward the target during1500..1600ms instead of staying on recoil muzzle (250,135) during its50ms exposure.
- **Root cause:** tooling; correction remained in a review-only package after merge.
- **Solution implemented:** adopt the existing v02 renderer in the canonical package; synchronize timeline and builder metadata; regenerate HTML, APNG, GIF and MP4. Actor PNG/ORA, pose holds and1600ms impact unchanged.
- **Verification:** 3601 integer-time states match v02; explicit muzzle hold/contact assertions, builder metadata parity, decoded exports and repository checks pass. All eight actor cells and rebuilt discharge samples inspected as stills. Live playback and engine inspection incomplete; draft, no artistic pass.
- **Rule for next time:** verify the active player and baked exports contain the correction, not only a review package. Keep a renderer-parity regression check when integrating an existing fix.

### 2026-12-08 · Kugai · Protect canonical cape repair
- Problem/root cause: merged v02 four-pixel repair remained separate from canonical player; builder recopied stray cape pixels with the boot strip.
- Fix: adopt v02 PNG/ORA/4x, clear KP06 local(76,80),(77,80),(76,81),(76,82) after palette mapping; rebuild canonical previews.
- Checks: exact four-pixel delta, palette/alpha/bounds/ORA/4x and decoded exports pass. Live playback, full repository checks and engine approval incomplete; draft.
- Prevention: integrate review corrections into active player exports and constrain boot tests to boots, not detached cape remnants.

### 2026-12-06 · Natsu Cura · torso registration and alpha haze
- **Problem:** generated hands have translucent haze; inherited ground pivot would misplace torso contact.
- **Solution:** alpha220 threshold, shared16-colour palette, full-cell registration and pivot64,64 at world104,140. Preserve PR81 actor pixels.
- **Verification:** bounds/alpha/ORA/4x and decoder/control tests; static light/dark review only. Live review unverified.
- **Rule:** choose the attachment anchor for the new effect, not the previous spell; do not equate decode checks with artistic approval.

### 2026-12-06 · Hisui · Water planted boot contours
- **Reported problem:** HW03..HW07 boot contact edges and highlights flicker during the held casting phase; see v03 boot comparison.
- **Original generation:** PR48 v02 inherits per-key boot raster variation from PR46, despite fixed actor position and no foot-lift instruction.
- **Root cause:** inconsistent sheet art in local rows82..85, separate from entry/settling registration shifts.
- **Solution implemented:** copy HW02 rows82..85 into HW03..HW07 in PNG and matching ORA layers. Exactly203 pixels change; preserve all other pixels, v02 fringe repair, palette, pivots and exposure timing.
- **Verification:** all eight still frame pairs and lower-leg joins inspected; decoded GIF pixels/delays, bounds, alpha, palette, ORA,4x and repository checks pass. Live playback unavailable, entry/settling shifts and broader artistic continuity unresolved, engine untested. Draft remains required.
- **Rule for next time:** constrain canonical boot patches to a verified held phase and inspect the ankle join; do not flatten intended whole-body pose changes or call static evidence motion approval.

### 2026-12-05 · Natsu Arise · generated haze and baseline
- **Problem:** generated shroud/recovery art carried partial-alpha haze and inconsistent bottom placement.
- **Solution:** alpha220 threshold, sheet-wide24/16-colour palettes, recipient baseline87/effect root106 registration. Preserve Natsu PR81 pixels unchanged.
- **Checks:** native alpha/bounds, exact4x and ORA recomposition; still review only, no live approval.
- **Rule:** measure attachment points and retain source evidence; decoding does not certify motion quality.

### 2026-12-04 · Natsu · Regen root registration
- **Problem/root cause:** new generated seed/lantern drawings have different heights; centre-aligned cells make growth appear to float above its root. Generated alpha haze also survives naive import.
- **Solution:** threshold effect alpha180 and use a shared16-colour palette without dithering. Register first7 drawings by measured lower alpha bound to last occupied row105, pivot(64,106), world(104,180). Eased growth transforms use that same pivot. Keep all corrected PR81 Natsu pixels unchanged.
- **Verification:** actual exported bounds, binary alpha, source equality, fixed boots, layered ORA reconstruction, exact4x,4600ms decoding and control logic pass. Light/dark stills inspected; live playback and engine testing unverified. This is pre-playback cleanup, not an artistic pass.
- **Rule:** measure the growing form's attachment point and transform around it; do not inherit a midair effect pivot for grounded growth.

### 2026-12-04 · Natsu · Cure planted boot pixels
- **Reported problem:** boot soles and highlight clusters vary during a planted cast; v03 already flags boot-volume drift. All eight keys and enlarged boot crops were inspected.
- **Original generation:** eight 96x96 study cells, baseline86; active-pose soles expand one pixel against identical idle/settle endpoints. Earlier registration and halo repairs did not address boot artwork.
- **Root cause:** inconsistent sheet art, not timing or a deliberate step. Original generation prompt unavailable; no prompt-based root cause is asserted.
- **Solution implemented:** copy idle half-open boxes(34,83,47,87) and(54,83,66,87) into frames1-6. 304 pixels changed, no other pixels or timing altered. See assets/player-sheets/natsu-cure-v04/build.py and README.md.
- **Verification:** final native sheet reopened; all eight static poses and patch boundaries inspected; exact palette/alpha/bounds/unchanged-region/GIF pixels and delays pass. tools/check.sh passes. Live playback, full artistic cleanup and engine compatibility incomplete; draft required.
- **Rule for next time:** for a genuinely planted cast, inspect sole width and highlight stability as well as baseline. Keep upper-leg weight shifts and intended particles outside the repair. Decoding a GIF is not live playback verification.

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

### 2026-11-28 · Shio · Shell hair strand continuity
- **Reported problem:** SS02/03/04/06 trailing hair tips detach from their strand. See shio-shellcast-v02/hair-breaks.before-after.png.
- **Original generation:** PR64, commit11ffd750e67021a75507326cd2fcb597d1855253, eight96px cells. Alpha gaps interrupt the existing contour; not an authored particle effect.
- **Root cause:** sheet-art contour gaps after generated-raster cleanup/resampling.
- **Solution implemented:** add one opaque outline pixel per gap: SS02(64,42), SS03(65,42), SS04(66,42), SS06(69,40), sampling each adjacent tip colour. Four pixels total, other pixels/timing unchanged. Patch original ORA ink layer too.
- **Verification:** all8static keys inspected; original/final playback sampled at1x/0.5x. Pixel/alpha/palette/bounds/ORA/4x/decoded-GIF checks pass. Artistic and engine review incomplete; draft, not a pass.
- **Rule for next time:** trace detached dark fragments through neighboring poses before deletion. When they are existing hair tips, reconnect the contour rather than removing intentional secondary motion. See assets/player-sheets/shio-shellcast-v02/build.py for exact edits.

### 2026-11-28 · Shio · Shell facing and registration
- **Reported problem:** generated actor faced right despite the left-facing prompt and source alpha included low-opacity haze. Whole-width foot-strip reuse can propagate cloth artifacts, as the inspected Protect PR60 records.
- **Root cause:** generated direction/alpha variation and overly broad registration masks, not intended actor travel.
- **Solution:** `assets/party-fx/shio-shell-v01/build.py` flips every actor source horizontally, removes alpha below200, applies one sheet scale and24/16-colour palettes, aligns measured boots, and propagates only local x30..65/y80..85. Effects remain separate and fixed at224,132. Recovery uses SS04/03/02 before SS08 to avoid one immediate arms-open-to-down jump.
- **Verification:** native bounds/alpha/palette/registration, exact4x, ORA recomposition, runtime cues and decoded outputs checked. GIMP1x/0.5x playback sampled; no full continuous or artistic/engine approval. Small skin/palm eyes and contour transitions remain review risks.
- **Rule:** check actual facing and alpha before slicing; isolate boots from trailing cloth; preserve new source files and record observed rather than assumed playback quality.

### 2026-11-27 · Kugai · Protect KP06 cape fringe
- **Reported problem:** four opaque pixels detached below the lifted cape in KP06. See `assets/player-sheets/kugai-protect-v02/frames.before-after.2x.png`.
- **Original generation:** PR58 `build.py` copied the full KP01 local y80..85 strip into all poses to stabilise boots. The strip also contains cape pixels.
- **Root cause:** registration tooling copied unrelated clothing along with the feet; a lifted cape exposes the residual fragment.
- **Solution implemented:** clear KP06 local (76,80), (77,80), (76,81), (76,82), atlas (172,176), (173,176), (172,177), (172,178), to RGBA0 in versioned PNG and existing ORA layers. Other pixels/frames and timing unchanged.
- **Verification:** all eight before/after poses inspected; 1x/0.5x live playback screenshot samples inspected. Exact four-pixel delta, palette, binary alpha, padding, ORA, enlargement and GIF checks pass. Full continuous motion, shield/helmet artistic cleanup, ward context and engine compatibility remain incomplete.
- **Rule for next time:** a copied foot strip can include a cape or weapon. Mask only the measured feet, then inspect adjacent poses before deleting detached fragments. No prompt change: this defect came from post-processing. Add component-aware foot registration checks in future tooling rather than blanket removal of small components.

### 2026-11-27 · Fuyori · Mix alpha and effect separation
- Problem: alpha200 cutoff made dark clothing holes on pale stage; FM07 included baked smoke.
- Root cause: inherited cleanup assumptions and generated effect on actor.
- Fix: alpha128, no RGB key; clear FM07 local20,18..34,38; separate vapour root moved12px up to raised vial. Central boot patch only30..65,80..85 avoids copied cape fringe caught in PR60.
- Checks: native/4x/ORA/decoded animation and runtime tests; GIMP1x/0.5x live samples, not continuous approval.
- Rule: test pale backdrops and scope fixed-foot masks to feet, never whole bottom strips. Original prompt/source preserved; no regeneration claimed.

### 2026-11-26 · Ren · Delay Shot muzzle attachment
- **Reported problem:** the flash floated left/down of the recoil barrel and travelled before the projectile pose. See `assets/player-sheets/ren-delay-shot-v02/discharge-comparison.2x.png`.
- **Original generation:** PR55 at cdac700d3ab33e464abe08e51ab089312cfcc61b used world (246,139) and travel1500..1600ms for both discharge frames.
- **Root cause:** attachment and clip motion. RD05 muzzle is local (18,41), world (250,135); SI01 is a stationary muzzle drawing, not a projectile.
- **Solution implemented:** anchor at (250,135), hold to1550ms, travel only with SI02 during1550..1600ms. Glow follows aim/recoil anchors. Impact stays1600ms. Actor drawings, holds and target motion unchanged.
- **ChatGPT revision:** none; no raster edit or regeneration.
- **Rule for next time:** derive emission from the active pose and distinguish muzzle and projectile exposure windows.
- **Validation:** 3601 state comparisons; exact APNG pixels/timing, GIF quantized decode parity, source hash/padding/palette/ORA/4x checks. GIMP before/after playback sampled at1x/0.5x. Artistic approval, full continuous inspection and engine integration remain open. Draft review.

### 2026-11-26 · Kugai · Protect matte cleanup and planted feet
- **Reported problem:** newly generated actor and ward sheets contained a white matte despite requested transparency; planted boot contours varied between keys.
- **Original generation:** two1536x1024 sheets, four columns by two rows, actor shield gesture and hollow ward. Original rasters retained under `assets/party-fx/kugai-protect-v01/source/`.
- **Root cause:** unsuitable generated alpha/matte and registration variation, not intentional motion.
- **Solution implemented:** thresholdalpha200; remove pixels with allRGBchannels above220 for actor or240 forward; zero transparentRGB. Nearest-resample, align measured rightboot edge, share actorrows80..85 fromKP01 across allkeys, pivot48,86. Quantize common24/16color palettes. Never remove black voids by dark color keying.
- **Verification:** atlasbounds/palettes/alpha, bootstrip equality, ORArecomposition andexact4x checks pass. GIFreopened andplayed inGIMPat1x/0.5x with live samples; fullcontinuousreview, artisticapproval andenginevalidation remain incomplete. These corrections preceded playback, not inferred from static samples afterwards.
- **ChatGPT revision:** no regenerated revision required; reproducible cleanup and original generation prompts are saved.
- **Rule for next time:** inspect actual corneralpha and matte before packing; derive planted pivots from occupied pixels, preserve the original raster, and distinguish programmatic checks from continuous visual review.

### 2026-11-25 · Ren Delay Shot registration
- Generated soft alpha and variable boot placements were unsuitable for a planted shot. Thresholded source alpha at200, registered boot bottoms at85, and shared the stationary strip80..85. Originals retained.
- Projectile follows muzzle to target1500..1600ms, then follows recoil; no detached impact during target motion. Distinguish this assembly correction from continuous playback approval, which remains unverified.

### 2026-11-24 · Sayo · Silence hand return
- **Problem:** direct extended-hand SS04 to lips SS05 jump.
- **Cause:** missing inward return exposure in actor timing.
- **Revision:** SS04 350 to250ms;reuse SS03 for100ms before SS05. Raster and later cues unchanged.
- **Verification:** frames inspected;revised1x/0.5x playback sampled and transition paused. Exact GIF/geometry checks pass. Full before/after motion and engine verification incomplete;draft.
- **Rule:** test reusable poses for a specific missing gesture beat without retiming unrelated cues. Never call sampled review full approval.

### 2026-11-24 · Goku · Quake ground registration
- **Problem/root cause:** new generated source carries alpha haze and varying planted shoes; inherited effect pivot64 would float ground art above its intended contact.
- **Solution:** threshold alpha200, sheet-wide24/16-color palettes, common GQ01 boot strip y80..85. Set stone pivot(64,106), world(104,180); retain original source cells. Draw target above stones so its one-time rise/landing remains visible. No Sayo review work changed.
- **Verification:** actual bounds, fixed boots, palette/alpha, ORA,4x,3600ms decoding and cue/cleanup checks. GIMP path entry failed; continuous review and engine tests unverified.
- **Rule:** measure ground contact from the new source instead of inheriting a midair effect pivot; never use technical checks as artistic approval.

### 2026-11-23 · Sayo · Silence stationary feet and alpha cleanup
- **Reported problem:** generated source carried low-alpha haze and unintended planted-boot variation, measured as0/66/49/65/52/61/48/65 differing native pixels versus SS01 in rows80..85.
- **Original generation:** eight1536x1024 source-sheet poses, requesting identical soles; native96x96 packing registered bottoms to row85 but did not guarantee shared shoe pixels.
- **Root cause:** generated raster variation in a stationary action, not an intentional step.
- **Solution implemented:** `assets/party-fx/sayo-silence-v01/build.py` thresholds alpha at200, aligns the right shoe boundary, then uses SS01's complete rows80..85 in every pose before shared24-color mapping. Pivot48,86 places final opaque row179 above scene baseline180. Original generation is retained. New effect uses its own16-color palette.
- **Verification:** pixel/alpha/bounds/ORA/4x and decoded3600ms outputs checked. Normal/half continuous playback blocked by native file-dialog focus routing; no artistic or engine approval. No post-playback correction claimed.
- **Rule for next time:** measure and stabilize truly stationary contact regions, preserving all intentional moving features and original source art; do not infer motion approval from the shared strip.

### 2026-11-22 · Hisui · Water response visibility
- **Problem:** the opaque tide crest obscured target recoil.
- **Cause:** target always rendered behind the effect.
- **Solution:** redraw target above the collapsing tide at 1460..2100 ms, after the impact crest. Keep water at world (104,145), independent of target recoil.
- **Verification:** output bounds, timing and stills checked; live browser file access blocked, so complete motion review remains unverified.
- **Rule:** inspect target response through opaque effect layers; use an intentional layer crossover when the effect collapses.

### 2026-11-22 · Hisui · Water HW08 fringe
- **Reported problem:** a detached dark pixel appears beside the upper torso in the350ms settling pose; see the before/after frame sheet.
- **Original generation:** PR46 commit `b6ebeee6f0bf0d2cf8eb08490c5c53b444587649`, HW08 local(37,49), RGBA(36,27,30,255).
- **Root cause:** isolated sheet art without a matching body connection or authored particle path.
- **Solution implemented:** clear atlas(325,145) in versioned PNG and existing ORA layers. Exactly one pixel changed; all other art, geometry, palette, timing and pivots remain exact. See `assets/player-sheets/hisui-water-v02/`.
- **Verification:** all eight frame pairs viewed and before/after1x/0.5x live playback sampled. Pixel, bounds, alpha, palette, ORA, GIF and4x checks pass. Repository checks exit0. Continuous motion review, broader contour cleanup and engine integration remain incomplete; draft required.
- **Rule for next time:** compare isolated pixels to adjacent poses and particle intent before removing them. Do not equate a successful local cleanup with complete animation approval.

## 2026-11-21: Shio Blink build registration

New generated actor and ward sources retain their originals in `assets/party-fx/shio-blink-v01/source/`. The build removes alpha haze at threshold 200, registers each actor bottom to row 85 and aligns the right boot edge to the first pose. Do not independently center pose bounding boxes, which moves planted feet as sleeves extend. This is build cleanup, not an artistic approval or a correction to another task. GIMP playback was sampled at 1x and 0.5x, but complete continuous motion review and engine testing remain unverified.

### 2026-11-21 · Shio · Blink planted boot soles
- **Reported problem:** boot-contact contours and highlights change across stationary casting keys, making planted feet crawl.
- **Original generation:** PR43 source shio-casting.v01.png at b0fffb3e56143d9cf337c652790280662cc57af5. Registration aligns only the right boot edge and lowest row; it does not preserve both soles.
- **Root cause:** sheet-art variation in stationary contact patches, not intentional step motion.
- **Solution implemented:** copy SB01 local exclusive boxes(24,81,43,86) and(56,81,70,86) into SB02-SB08,including the matching existing ORA value layers.556 changed pixels;all other pixels and timing unchanged. See assets/player-sheets/shio-blink-v02/build.py.
- **Verification:** all source/final keys and boot crops viewed;normal/half-speed playback sampled before/after. Exact delta,unchanged-region,palette,alpha,bounds,ORA,nearest4x and decoded GIF timing/pixels pass. Full continuous review,palm-eye/hood/robe cleanup and engine checks remain incomplete;draft required.
- **Rule for next time:** when feet are authored as planted,measure both contact shapes,not only the farthest edge or baseline. Keep cloth and upper ankle motion outside a narrowly bounded sole repair. Never propagate foot patches into a stepping action.

### 2026-11-20 · Fuyori · Acid follow-through ground fragments
- **Reported problem:** disconnected horizontal ground marks appear in FA05-FA07 despite the actor-only no-shadow specification.
- **Root cause:** unsuitable generated sheet art retained in the lowest registration row; exact generation cause is unknown.
- **Solution implemented:** remove 19 pixels: FA05 x41..54, FA06 x43..45, FA07 x52..53, all local y85. Clear matching ORA layer pixels. Other pixels, boots, cell layout and timing unchanged. See assets/player-sheets/fuyori-acid-v02/.
- **Verification:** exact 19-pixel delta, unchanged bounds, ORA recomposition and decoded before/after GIF pixels/timing passed. All eight before/after poses inspected; corrected playback sampled at 1x/0.5x. Full perceptual review and engine integration incomplete.
- **Rule for next time:** inspect detached ground components against the no-shadow drawing contract and neighboring frames; never erase attached boot edges or authored particles indiscriminately.

### 2026-11-20 · Fuyori Acid · projectile registration and export ordering
- **Problem:** initial flying vial was too large and launched above the hand; generated boot edges shifted. The first encoding overlapped unfinished frame export and failed decoded APNG equality.
- **Cause:** applying the impact-cell scale to the small projectile, inherited launch height, generated registration variance and asynchronous export/encoding sequencing.
- **Correction:** projectile source resize84x112 to34x45 before centering actual bounds; launch(250,112) to(250,143), parabolic arc height40. Align each actor right boot edge to FA01 after row85 registration. Alpha threshold200 removes haze. Re-encode all formats only after export finishes; decoded outputs now match final rendered frames.
- **Verification:** native review and light/dark stills, preliminary GIMP playback samples at1x/0.5x, actual frame/palette/alpha/4x/ORA/timing/cue tests. Final re-encoded outputs not replayed live; continuous visual quality and engine approval remain incomplete. No other actor changed.
- **Rule:** compare projectile dimensions and launch anchor to the visible hand; await dependent exports before encoding. Decoder equality is a necessary check, not a motion-quality pass.

### 2026-11-19 · Ren Fire · facing and timing
- **Problem:** generated captain faced right despite left-facing prompt; effect timing assertion found a100ms mismatch.
- **Cause:** generation direction drift and manual duration arithmetic.
- **Correction:** flip whole source cells, nearest-scale and register last opaque row85; keep each pose intact. Effect track sums1500ms from500, so cleanup/cue corrected2100 to2000. Remove generated alpha haze using documented threshold. No other actor edited.
- **Verification:** build/test/decoded exports and exact4x checks; native review sheet inspected. Chromium local-file preview blocked by organization policy; continuous motion/weapon handedness still unapproved.
- **Rule:** measure generated facing/foot row and compute duration totals before export. Mirroring can alter handedness, so retain that artistic review requirement.

### 2026-11-18 · Kugai · Provoke boot fringe
- **Reported problem:** a two-pixel fragment appears beside the left boot in KP05, shrinks to one pixel in KP06 and vanishes. See `assets/player-sheets/kugai-provoke-v02/foot-detail.png`.
- **Original generation:** PR31 at `f5908e1639759fb94df71d8dafda710afc2f0c4f`; `build.py` copies the registered boot rectangle [34,81,64,89), leaving original pixels at local x33 just outside the patch.
- **Root cause:** incomplete cleanup around a registration patch. The fragments are disconnected from the boot, not a specified dust or impact effect.
- **Solution implemented:** set KP05 local (33,84)/(33,85) and KP06 (33,85) to transparent in the versioned PNG and existing ORA layers. Exactly three pixels change; all other pixels, palette, cell geometry, ordering and timing are retained.
- **Verification:** all eight source/final poses inspected, GIMP playback sampled at 1x/0.5x, corrected contact/rebound paused. Pixel-delta, decoded-GIF timing/pixels, bounds, alpha, palette, boot strip, 4x scale and ORA checks pass. Full continuous artistic review and engine compatibility remain incomplete; draft required.
- **Rule for next time:** inspect a one-pixel neighborhood outside registration patch boundaries. Detect disconnected candidates, then distinguish residual anatomy from intended particles before removing them. No regeneration prompt was used; this is a precise atlas cleanup.

### 2026-11-18 · Hisui Blood Strike source cleanup
- **Observed problem:** generated action sheets included faint neutral background haze and soft edge alpha unsuitable for the crisp native pixel layers.
- **Correction:** explicitly removed near-neutral bright background pixels and thresholded alpha, then registered full source cells and reduced the actor/effect palettes to 24/16 colours. Kept each pose's own feet instead of copying a boot strip across changing stances. Added target-following effect registration during recoil.
- **Evidence:** eight actor and eight effect keys exported; binary alpha, local eight-pixel safety, exact 4x replication and layered ORA recomposition pass. Light/dark contact stills inspected. GIMP normal/half-speed playback sampled, but full continuous assessment remains unverified. No artistic or engine approval.
- **Scope:** new standalone Blood Strike package only; no edits to the separate Kugai review correction.

### 2026-11-17 · Kugai · Provoke registration and attention marker
- **Reported problem:** copying a full-width boot strip carried a sword-tip fragment into other poses; rendered attention marker failed binary-alpha validation.
- **Original generation:** eight shield-strike keys and eight pressure keys. A wide lower-row copy included the lowered sword. Canvas triangle edges introduced partial alpha.
- **Root cause:** tooling and registration mask scope, not intended secondary motion.
- **Solution implemented:** restrict copied boot region to [34,81,64,89); replace the triangle path with integer scanline rectangles. Actual atlases and exports rebuilt. No edits to existing action or review-task assets.
- **Verification:** atlas/ORA/4x/decoded output and runtime checks pass; 301 rendered samples have binary pixel alpha and safe bounds. GIMP normal/half-speed playback sampled, full continuous review incomplete. Artist and engine approval unverified.
- **Rule for next time:** limit registration masks to the intended attachment and validate alpha on the composited pixel layer, including runtime markers.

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

### 2026-10-25 · Listener's Eye · unstable pulsation and squirming
- **Reported problem:** phase three should pulsate and squirm wildly as though unstable.
- **Original generation:** a restrained 12-second single-cycle idle with small iris rotations and anchor sway; the final form moved less than the earlier forms.
- **Root cause:** clip motion contradicted the requested escalation.
- **Solution implemented:** phase-three-only changes: root X scale ±12% and Y scale ∓9.5%, 10 pulses per 12-second loop, plus opposing lid/iris movement and independently staggered anchor, face and hair cycles (7–17 per loop). Broadened selected third-form influences for continuous skin. Renamed its default clip `Unstable / Convulsions`; attacks inherit this motion. Collapse/transition scales now fade to transparency at a minimum 0.3 instead of 0.04: the native sampler adds continuous idle scale offsets, so the old near-zero scale could invert at a different idle-clock phase.
- **Verification:** 2,178 source samples and 3,294 native mesh samples passed with positive triangle winding; shared continuity checks passed for 25 rigs / 106 clips. Inspected local-file idle extremes, attacks, collapse and mobile framing; no page exceptions, clocks advance, reduced motion remains paused. First and second form definitions compare exactly with the pre-change snapshot. Browser evidence is under `output/playwright/hellstar-unstable/`.
- **Rule for next time:** combine different local frequencies for instability instead of uniformly accelerating the whole sprite. When adding scale pulsation, test collapse clips at independent idle-clock offsets; transparent final frames still need valid transforms.

### 2026-10-25 · Hellstar · integrate with the existing bestiary
- **Reported problem:** a separate page for one boss was unnecessary, and animation/rigging was not apparent.
- **Original generation:** three mesh rigs lived in an isolated viewer with temporary bone rotation controls. Body idle offsets were only a few bind-space pixels, with smaller weighted displacement on screen. Numerical motion checks passed without establishing that the movement read clearly in the intended workflow.
- **Root cause:** tooling integration and motion readability. The new skinning method was treated as a reason to build another application instead of extending the existing one.
- **Solution implemented:** removed the extra page and launcher card. `hellstar.js` registers Hellstar I–III as native RIGS entries with parent-relative bones; the existing solver drives the mesh through inverse bind matrices. Playback, skeleton selection, joint dragging, Setup edits, undo/redo, patch round trips and clip tracks use the existing controls. Regional idle offsets increased 2.4x, attack rotation/translation 1.8x and influence radii 1.18x; source images are unchanged. The first amplitude-only test exposed a folded Devour triangle; widening influence radii resolved the fold rather than bypassing validation. The weighted-skin reference tray uses its own wrapping layout to prevent image/text overlap.
- **Verification:** local-file Chromium playback produced different rendered sprite pixels and advancing clocks for all three forms. Exercised all 18 clips, actual joint dragging, Setup deformation, undo/redo, patch import/export, transforms, 320/390/768px layouts, reduced motion, missing art and 18 transparent PNG exports. No page exceptions. Native mesh checks sampled 3,294 poses at three idle-clock offsets with no inverted triangles; 2,178 source samples also passed. Existing editor browser checks passed, including rendered interruption continuity.
- **Rule for next time:** integrate first, then prove visible motion and editable skin using the real launch path. Bone counts and numerical transforms alone do not establish a satisfactory animation experience.

### 2026-10-25 · Ren · sprite effects and Sleep
- **Reported problem:** The slicer warned on cast1, special2 and special3; Ren also slept kneeling despite his character-specific upright Sleep.
- **Original generation:** A 6-by-9 green-key sheet requested compact effects and appended the upright twist to the generic sitting/kneeling Sleep description.
- **Root cause:** Unsuitable sheet art: muzzle flashes reached adjacent cuts, and the generic pose dominated the character override.
- **Solution implemented:** Image generation shortened gun reach and flashes and redrew both Sleep frames standing. The revision has real alpha, sliced with `--key=` without warnings. Ren's cast data now explicitly says standing on both feet, never sitting or kneeling. The shared sheet prompt counts flashes and shells as weapon reach.
- **ChatGPT revision:** Exact revision text is retained in `docs/sprite-requests/ren-generation-2026-10-25.md`. No further slicing fixes were needed.
- **Rule for next time:** Check effect pixels as well as limbs at cell cuts; inspect character-specific pose overrides rather than trusting the generic frame label. Circular pupil motion remains too subtle to verify in the packed Ren idle frames.

### 2026-10-25 · Hisui and Kuro · sprite grounding and portrait crops
- **Reported problem:** Hisui's first three attack frames touched cell edges, her portrait square crops clipped an eye, and ordinary sprite rows floated above the baseline.
- **Original generation:** long blades exceeded horizontal gaps; the portrait reference's side-heavy composition carried into the sheet. The slicer treated any source-relative bottom offset over 6 px as an airborne pose.
- **Root cause:** generated framing and an inferred-jump placement rule.
- **Solution implemented:** image edits shortened Hisui's attack blades and reduced/recentred her portrait heads. `cmd_sheet` now uses `BASE` unless the frame is explicitly in `airborneFrames`; Miren declares the four jump/dive frames. Re-sliced only Hisui and Kuro, preserving prior installed artwork.
- **ChatGPT revision:** retained prompts and images are recorded in `docs/sprite-requests/hisui-generation-2026-10-25.md` and `kuro-generation-2026-10-25.md`.
- **Verification:** no slicing warnings; 54 occupied sprite cells per character, each ending at row 88. Chromium exercised 26 animation controls, 12 portraits, all derived looks, flipping, whole-sheet view, existing cast selection and mobile layout without page errors. Battle embedding was unchanged.
- **Rule for next time:** declare intentional airborne frames; row drift is not evidence of a jump. Inspect portrait square crops as well as the full source page.

### 2026-10-25 · Hellstar · three-form weighted sprite rigs
- **Reported problem:** the three approved still images needed animation and rigging. The earlier combined battle sprite only had whole-body idle motion.
- **Original generation:** three complete transparent images, with interwoven ribbons, ribs and skin; no articulated bone or clip data.
- **Root cause:** missing animation assets. Cutting the approved continuous anatomy into rigid parts would require overlap art that the stills do not contain.
- **Solution implemented:** preserve the source PNGs and bind each to a 32-by-32 weighted grid. Authored 17/20/16 bones and six clips per form in `assets/bosses/hellstar-rigs.js`; added sampler, WebGL/Canvas renderer and dedicated preview. Same-form clip selection preserves the idle clock. Export reuses one renderer to avoid accumulating GPU contexts. Transitions contract and crossfade rather than claiming a newly painted anatomical morph.
- **Verification:** 2,178 numerical samples cover weights, rest placement, loop pose/velocity, action boundaries, frame bounds and positive triangle winding. Chromium rendered 72 samples across 18 clips; exercised live playback, all-form sequence, bone controls, rest/wire overlays, 320/390/768px layouts, reduced motion, missing art and direct-file Canvas fallback. Inspected three contact sheets and bone placement. All 18 exported sheets are 1536-square RGBA with true alpha; three JSON exports retain mesh weights. No page exceptions. Existing bestiary authoring/parity checks pass; their 16 attachment review notes remain separate.
- **Rule for next time:** choose the rig method from the actual art. A continuous mesh preserves joins but cannot reveal hidden surfaces. Keep animation assets, sampled sheets and combat integration distinct; inspect rendered extrema as well as numerical transforms.

### 2026-10-25 · Miren and Goku · party source sheets
- **Reported problem:** spear tips and hound effects crossed cells; Goku's last portrait column clipped faces. Miren's transparent output produced false occupied gaps.
- **Original generation:** effects exceeded margins; intermediate Miren revisions omitted a Limit frame or reversed field-facing directions. Background alpha 1–127 counted as art during cell detection although final output discarded it.
- **Root cause:** source composition and alpha preprocessing order.
- **Solution implemented:** regenerated compact effects and wider spacing, corrected Miren's down-facing frames and regenerated Goku's equal-width portraits. Applied the existing alpha >= 128 cutoff before cell detection in `party_art.py`. Miren's preview uses `--scale 0.52`; Goku uses default sizing.
- **ChatGPT revision:** full prompts, sources and limitations are recorded in `docs/sprite-requests/miren-generation-2026-10-25.md` and `goku-generation-2026-10-25.md`.
- **Verification:** both retained sprite previews and portrait grids slice without warnings; each sprite atlas contains 54 nonempty cells. No runtime integration. Miren's smaller preview, spear continuity, heel lift, portrait framing and animation grounding remain review items.
- **Rule for next time:** count all cells, specify field facing, bound effects with the body and apply final opacity rules before finding empty gaps. Clean slices are not runtime approval.

### 2026-10-25 · Three Hellstar stills · final Eye framing
- **Reported problem:** the new final Eye sprite placed outer ribs too close to the left and right boundaries despite a requested transparent margin.
- **Original generation:** 1254 × 1254 RGBA; visible-art bounds at alpha > 127 were `[10,132,1246,1127]`. The first two stages were retained, with distinct connected silhouettes and recognisable Ainsel features.
- **Root cause:** generated framing did not follow the requested percentage safety margin.
- **Solution implemented:** a built-in image edit requested the complete creature within the central 78% of the image, preserving the spinal iris, three anchors and tiny face. Retained final-form bounds are `[56,184,1206,1097]`; output is `assets/bosses/hellstar-stage-3-listeners-eye.png`. The margin improved but did not match the requested 11% exactly. No code-based raster edits were made.
- **ChatGPT revision:** prompts, retained asset links and measurements are in [the three-stage generation record](../../../../docs/sprite-requests/hellstar-three-stages-2026-10-25.md).
- **Verification:** all three outputs are 1254-square RGBA with true transparent pixels. Inspected browser rendering against both light and dark backgrounds; visible anatomy is complete and the three forms read distinctly. Very faint alpha reaches some source edges, so these are source stills rather than trimmed atlas-ready parts. No battle integration or animation claim.
- **Rule for next time:** inspect actual alpha and rendered contours separately; do not assume an image-generation margin instruction was obeyed. Retain full anatomical source images and apply any deliberate viewport crop only during integration.

### 2026-10-25 · Tetsugi · party sheet generation
- **Reported problem:** Limit Break effects crossed a cell boundary; chant poses disagreed on facing.
- **Original generation:** the generic clear-space instruction allowed trails near neighbouring cells, and the generic chant descriptions did not repeat the left-facing requirement.
- **Root cause:** unsuitable sheet art and underspecified pose margins.
- **Solution implemented:** regenerated with wider internal margins, shorter effects and explicit left-facing chants. Updated `party_art.py` prompt wording. The final source is `docs/sprite-requests/tetsugi-sheet-2026-10-25.source.png`; all 54 frames slice without warnings.
- **ChatGPT revision:** two edits returned RGBA images with residual slicing warnings. A fresh generation from the original portrait produced the retained sheet. All 12 portraits sliced cleanly on the first attempt.
- **Rule for next time:** inspect actual alpha, require internal margins around effects, and distinguish clean slicing from runtime proof. Grounding offsets and the sprite KO eye detail remain review items; no battle assets were replaced.

### 2026-10-25 · Hellstar combined battle sprite
- **Reported problem:** the final boss lacked scale and appeared as three separate sprites.
- **Original generation:** arena formation placed Ainsel, the Hellstar and its Tongue in three equal rows, each with its own image or rig.
- **Root cause:** presentation assumed one sprite per combatant; the Tongue reference also included a fragment of the Hellstar's mouth.
- **Solution implemented:** generated one connected transparent sprite with Ainsel fused into the left surface and a continuous tongue. The final encounter renders one canvas, with three independent numbered buttons mapped to existing enemy IDs. Region masks dim defeated parts; regrowth redraws living art. One subtle eight-second idle breath respects reduced motion. Existing individual rigs remain unchanged.
- **ChatGPT revision:** built-in generation used all three embedded portraits as identity/style references. Prompt and output are recorded in [the generation record](../../../../docs/sprite-requests/hellstar-combined-2026-10-25.md). Output is 1254 × 1254 RGBA with 544,348 fully transparent pixels, rather than the requested 1536 square. It is assembled artwork, not a packed atlas or a new bone rig.
- **Verification:** browser inspection at 1440, 768, 390 and 320px across three formations; one canvas, three unobstructed 44px-minimum targets, separate damage/status state, defeat/regrowth and reduced motion. Party details remain outside the artwork.
- **Rule for next time:** separate shared artwork from combat state. Mirror hit regions with the image and test each region after death and regrowth; never infer shared HP from a shared sprite.

### 2026-10-25 · Rig authoring, validation and coordinate migration
- **Reported problem:** implement six improvements: strict rig validation, setup editing, clip timing choices, optional limb targets, sheet metadata and rendered regression checks.
- **Original generation:** unresolved parent chains were discarded by sorting; a pose Proxy created unknown bone names silently. Dragging only changed temporary rotation. All clips shared 120/220 ms edge envelopes and a 160 ms interruption blend, with outgoing FX discarded. Sheet trimming printed coordinate warnings without preserving metadata.
- **Root cause:** tooling allowed invalid definitions to look successful and left setup coordinates and visual continuity difficult to inspect.
- **Solution implemented:** validate before sorting and throw named pose errors; setup pivot/attachment/rotation editing with child/world preservation, per-creature undo/redo and patch round trips; optional timing, marker, held-track and discrete-swap metadata; deterministic two-bone targets with adjustable influence and bend direction. Interruption captures now retain outgoing FX and fade them using the incoming clip's policy. Sheet packing writes source/scale/trim metadata and migrate emits a review-only coordinate proposal.
- **Additional correction:** a revised-parts test found that lossless WebP encoding alone could change RGB under zero alpha. Added `exact=True`; retained parts now compare byte-for-byte in decoded RGBA. No existing sprite sheet was rewritten.
- **Verification:** numerical authoring tests run in viewer and battle; Chromium editor checks cover pivot/target dragging, undo/redo, export/import, held clips, invalid-input recovery and pixel-identical interruption starts. Six extreme-pose references were rendered and inspected. All-clip overflow scanning includes FX and warp bounds. Existing 16 attachment and 10 FX-framing warnings remain review findings.
- **Rule for next time:** fail malformed definitions before deriving rigs; preserve child placement when moving pivots; keep visibility swaps discrete; test outgoing FX as rendered pixels. Coordinate migration requires art correspondence, and visual references require inspection before acceptance.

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

### 2026-10-25 · Platform routing and Kiri source sheet
- **Reported problem:** ChatGPT sessions were producing image handoff prompts instead of rendering player-character sheets.
- **Original generation:** the skill said "Sprite sheet art is generated in ChatGPT, not here" and always asked the user to copy a prompt elsewhere.
- **Root cause:** workflow assumed Claude from the skill's directory rather than identifying the running platform; player-sheet guidance was missing.
- **Solution implemented:** AGENTS.md and the shared skill now route ChatGPT/OpenAI Codex to direct image generation and Claude to one copy-paste prompt. CLAUDE.md already imports AGENTS.md. Added player references/output conventions and an explicit unavailable-tool fallback. Preserved the creature integration workflow and existing animation corrections.
- **ChatGPT revision:** generated Kiri from the embedded portrait/sprite, then removed fused torso sleeves and corrected the arm and leg segmentation. A broad arm correction inadvertently produced complete legs and a stray hand in the leg row; a second prompt named that exact row and required two thighs plus two lower legs. Full prompts and review are in [the generation record](../../../../docs/sprite-requests/kiri-2026-10-25.md).
- **Verification:** inspected the rendered sheet and measured 1536 × 1024 RGBA with 943,598 fully transparent pixels. Maximum alpha is 254; source art still needs edge, scale and joint-fit checks when integrated. No atlas, animation or runtime claim.
- **Rule for next time:** determine platform from session identity/tools; render on ChatGPT. Name each limb segment by its two joints and inspect all parts after a correction, because edits can change unrelated anatomy.
