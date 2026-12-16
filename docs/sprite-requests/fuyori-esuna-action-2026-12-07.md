# Fuyori Esuna battle action, December 7, 2026

## Decision

Build exactly one new action: Fuyori casts Esuna on one ally. Esuna is canonical at White Magic ring 2 and removes Silence, Paralyze, and Confuse. No Esuna package, branch, or open pull request existed at selection time. Fuyori already had usable Mix and Acid identity references, so this action fills a missing support role without repeating Spiral Cut, Cure, Cura, or another existing sequence.

Confirmed before work: current default `ccr-d8829a5a-ays4x1` at `98dd195aeba2c73e7c2726251a20ee7966f413a1`; one open draft PR, #89, changes only the separate Goku Quake review; the Miren recovery bridge remains a specification; repository Halo Glance v02 supersedes its v01 source guidance; the current character review records remain partial and are not production approval.

## Scope and dependencies

Preparation opens a vial. Buildup reveals three affliction masks and a ring over Kuro. Activation at 2200 ms cuts the binding and emits one `status_clear` cue. The target recoils and settles while masks crack into moth-like fragments. Residue spirals into the vial, then Fuyori corks it and recovers. Total 4400 ms, one-shot.

New raster art: eight Fuyori poses and eight Esuna effect drawings. Reused art: Kuro target context from Natsu Cura, unchanged and visibly labelled. Runtime choreography is standalone and does not change combat balance or status rules. Exact geometry, anchors, layer rules, frame rectangles, exposures, cues, and terminal cleanup are in the package timeline.

The five supplied clips were materialized and freshly sampled at their stated action windows. The two movement clips informed clear preparation and recovery; the apparition and convergence clips informed buildup before activation; the party light clip informed effect/target separation. This was frame-sample inspection, not continuous playback or measured reference timing. Reference footage is not committed.

## Copy-ready creation prompt

Create exactly one production battle-action asset for FINAL FANTASY: THE HUMMING CRYSTAL: Fuyori's Esuna v01.

Use the supplied Fuyori Mix and Acid art only as identity references. Preserve her short dark bob with heavy fringe, pale face, charcoal alchemist coat-dress, layered skirt, belts, small vials, dark boots, compact 16-bit proportions, and screen-left facing. Draw eight distinct full-body keys in a transparent 4-column by 2-row sheet: ready with corked vial low; brace and open vial; raise vial while the free hand guides a thread; widen the arms as the thread appears; firm activation toward an ally; held follow-through with hair and coat lag; cork the vial and lower the shoulders; return to ready. Use an identical scale, planted baseline, head registration, and body volume. Keep true alpha, crisp hand-placed pixels, one-native-pixel dark contours, controlled sepia-charcoal colour, and sparse internal dithering. No labels, backdrop, crop, blur, watermark, sliding, or duplicate pose.

Draw a second transparent 4-column by 2-row sheet of eight Esuna unbinding effects. The progression is: a pale thread curls around three dark affliction masks; stitched mouth, knotted limb and misaligned eye become legible; thread forms an alchemical ring; masks lift from the target; sharp ivory activation cuts through the ring; masks crack into moth-like fragments; fragments spiral into the vial thread; one clean residue ring and two falling motes. Use crisp pixel clusters with charcoal and wine outlines, ivory, ash blue, muted wine, and corpse-pale colour. Keep gothic medical-alchemical horror precise and restrained. No golden healing aura, cross, skull, generic explosion, random noise, text, actor, backdrop, blur, or watermark.

Assemble a 384×216 native one-shot scene at 60 fps for 4400 ms. Fuyori stands at native feet anchor (270,180); a clearly labelled reused Kuro target stands at (112,180). The unbinding effect pivots at target centre (112,132). Preparation leads to a ring and mask lift, a single status_clear gameplay cue fires at 2200 ms, the target recoils and then settles, the masks fracture and spiral away, the effect is fully hidden at 3400 ms, and Fuyori returns to ready by 4400 ms. Do not change HP, MP, damage, status duration, or balance. Replay must reset every actor, effect, and cue. Seeking must change visuals without firing gameplay events.

Keep pixel layers binary-alpha, source-over, nearest-filtered, and previewed at exact 4×. Author the optional activation light separately at 768×432 with continuous alpha, linear filtering, screen blend, and 2× placement into the 1536×864 output. Composite background, target, caster, Esuna pixel effect, then activation light. Export layered ORA sources, native and exact 4× atlases, labelled review, timeline/import JSON, self-contained HTML player, APNG, GIF, MP4, source and renderer code, validation, and README. Mark artistic approval and engine testing false unless they actually occur.

## Status

Reference available: yes. Specified: yes. Generated and built: yes. Exported: yes. Technically checked: yes. Artistically approved: no. Engine tested: no. Eight decoded timeline samples and both activation backgrounds were inspected, but continuous live playback was unavailable, so publication remains draft.
