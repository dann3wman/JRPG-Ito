# Shio: Shell v01

2026-12-10 integration: canonical actor PNG/ORA/4x now contains the existing four-pixel v02 hair repair. The builder retains it, and scene exports were rebuilt. [Current review and limitations](../../../docs/animation-reviews/2026-12-10-shio-shell/README.md). Timing, import paths and membrane artwork are unchanged. The historical creation notes below describe the original 2026-11-28 session.

One new 4.2-second standalone self-cast battle action, built on 2026-11-28. Shio gathers her hands, opens her palm, receives a hollow watching membrane, then folds her arms back to ready. Shell is an established Shio spell, distinct from the existing Blink action. No status, damage, inventory or balance rules change.

**Playable draft, not artistically approved or engine-tested.** Generated and exported with technical checks. GIMP GIF playback sampled at normal and half speed; complete continuous motion judgment is not established. Native Chromium launch produced no browser window. Live HTML controls remain unverified. Hand/hood contour transitions and the small eyes on skin, palm and hood need artistic review. The generation captures the hooded identity more clearly than those tiny details. Source art is provisional.

- [Self-contained player](shio-shell.v01.html): download and open locally. Replay, pause, normal/half speed, seek and dark/light background controls. No automatic loop. Replay resets actors, effects and cue history; seeking emits no events.
- [Rendered MP4](shio-shell.v01.mp4), [lossless APNG](shio-shell.v01.apng), [GIF viewing derivative](shio-shell.v01.gif).
- [Timeline/import JSON](timeline.v01.json), [labeled 4x review](review.v01.4x.png), [actual validation](validation.v01.json).
- [Implementation brief and complete creation prompt](../../../docs/sprite-requests/shio-shell-action-2026-11-28.md).

## Contributions and source

New: eight generated Shio casting drawings and eight generated membrane drawings. Generated source sheets and complete prompts are under `source/`. No existing action artwork is reused. Utility code derives from Kugai Protect PR58 at b91a11056c8456316e39fe9d554c5650810db9e5; this action has its own gestures, membrane art, timing and placement. Background is neutral two-tone review context; there are no placeholder actors. Shio is both caster and recipient, so her receiving pose is the defensive response; no invented incoming attack is added.

Identity authority: current embedded Shio portrait and static sprite in the default branch b5d0e9f9ac45c21b2acf28784d75fd977d35eb91, extracted with party_art.py refs. Portrait was visually inspected before generation. The portrait's grey-blue hood, pale face and extra eyes take priority over the less specific static sprite. Shell is documented in docs/design-doc.md, White Magic, Shio ring2. A self-cast is a presentation choice, not a new balance rule.

Read review PR63's actual README and current rotation version26: Mix has no correction or pass; vial continuity remains unresolved. Preserved that work. Miren recovery and Natsu Halo Glance remain briefs, not proof of implementation. Repository Halo Glance v02 supersedes v01 source/masks. Existing Spiral Cut/Cure work is not repeated.

## Geometry and layers

Top-left origin, x right/y down, screen-left facing. Scene384x216, output1536x864. Pixel-safe scene rectangle inclusive(8,8)-(375,207). Ground baseline180; Shio pivot(48,86) at scene(224,180), cell origin(176,94); lowest occupied actor row85 maps to179. Target is the same position. Effect pivot(64,64) at(224,132), cell origin(160,68). All drawing bounds are in JSON.

| Asset | Grid | Native atlas | Cell | Safe inclusive cell bounds | Palette | 4x atlas |
| --- | --- | --- | --- | --- | --- | --- |
| shio-shellcast.v01.png | 4x2 | 384x192 | 96x96 | 8,8 to87,87 | 24 opaque RGB | 1536x768 |
| shell-membrane.v01.png | 4x2 | 512x256 | 128x128 | 8,8 to119,119 | 16 opaque RGB | 2048x1024 |

No atlas gutters or outer margins; transparent safety inset is inside cells. Row-major rectangles and labels SS01..08/SM01..08 are explicit in JSON. Clean atlases have no labels. Native labeled review552x552, exact4x2208x2208: actor origins(8+136c,24+112r), effect origins(8+136c,256+144r), border one pixel outside cell, monochrome bitmap labels at cell bottom+2. Source sheets1536x1024, four384x512 slots per row. Common actor resample72x76 is flipped left and placed with a measured baseline; effect resample84x112 is placed at(22,8) inside128cells. No independent per-pose zooming.

Composite order: opaque native background, smooth rear light, native actor then membrane, restrained screen light, review-only label. Actor and membrane source alpha0/255, normal source-over, nearest filtering, integer registration, exactly4x nearest previews. Actor dark contours stay crisp; membrane has ivory rims and slate/violet shading without a mandatory black contour. Exact colour lists in JSON. Dither is inherited cluster texture, no random per-frame noise or added smoothing. Pixel constraints here are local decisions, not universal limits on other effects.

Smooth layer is separately rendered at768x432, scaled2x linearly to1536x864. Radial light centre(224,132), radius55native, continuous alpha, max0.22 core opacity. Smoothstep ramp980..1800, hold1800..2400, fade2400..3200. Rear pass source-over; front screen pass scales the same light by0.18 times the envelope. Pixel-only previews omit light and label. No procedural lines or particles stand in for the generated membrane. No runtime actor translation, camera shake, silhouette interpolation or rotation.

Editable sources are real `.ora` files for each atlas, with disjoint Highlights/Midtones/Ink layers that recompose exactly. They are value-separated paint layers, not an anatomical rig or an Aseprite timeline. Original generated PNGs plus builder preserve regeneration inputs. Aseprite format is not supplied; ORA is the editable alternative.

## Timing and events

Eight unique actor drawings, twelve exposures, not twelve new drawings:

| Start..end ms | Cell | Gesture |
| --- | --- | --- |
| 0..350 | SS01 | Ready |
| 350..600 | SS02 | Gather breath |
| 600..850 | SS03 | Open palm |
| 850..1150 | SS04 | Cradle |
| 1150..1500 | SS05 | Unfold wrists |
| 1500..2200 | SS06 | Receive protection |
| 2200..2500 | SS07 | Fold elbows, sleeve follow-through |
| 2500..2700 | SS04 | Return through cradle |
| 2700..2900 | SS03 | Lower palm through reused key |
| 2900..3050 | SS02 | Gather hands |
| 3050..3300 | SS08 | Settle cloth |
| 3300..4200 | SS01 | Ready hold |

Eight unique membrane drawings, one exposure each: SM01 800..980 seed; SM02 980..1200 lower lobes; SM03 1200..1450 rising lobes; SM04 1450..1800 closed membrane; SM05 1800..2400 watching rim; SM06 2400..2700 peel; SM07 2700..2950 ribbons; SM08 2950..3200 fragments. Total effect2400ms. Hidden before800 and at/after3200. Drawn shapes grow and part, not runtime-scaled cutouts. The largest active rim is about60x90native against Shio's64px height. The deliberate600ms watching hold is the unsettling beat.

Exactly four visual cues: cast800, shell_activate1800, effect_clear3200, action_complete4200. Exactly one activation. No damage or recoil; defensive response is SS06 receiving/holding, followed by relaxing. Spell protection duration belongs to the game and is not simulated by the preview's clearing light. One-shot stops4200 retaining SS01. MP4 has252frames at60fps. APNG stores rational delays and merges identical exposures, one play. GIF is a quantised768x432 viewing derivative, total4200ms,10ms clock with20/10/20 pattern; its loop extension requests one repeat. GIMP may repeat independently for review. GIF is not the native pixel authority. HTML and intended gameplay animation never auto-loop.

## Reproduce and validate

Python3 with Pillow/NumPy, Node with @napi-rs/canvas, FFmpeg/ffprobe. These were available in the execution environment. No runtime network fetches in the player.

```sh
python3 build.py
node test.cjs
node check-render.cjs
node export.cjs /tmp/shio-shell-frames
python3 encode.py /tmp/shio-shell-frames
python3 validate.py /tmp/shio-shell-frames
```

Run repository `bash tools/check.sh` before final validation if storing its log here, so hashes cover the finished log. `build.py` rebuilds native images and metadata; `export.cjs` rebuilds embedded HTML and scene samples. `validate.py` marks only technical status after passing.

Actual checks: geometry, row-major frame order, native alpha/palette/safe bounds/pivots; exact central boot mask; exact4x asset/review/scene replication; ORA layer and merged-image recomposition;4201runtime states;421rendered states; each cue once; pause/replay/seek/half-speed logic; terminal hidden effect and final image equality; all252 expanded APNG slots equal the full-resolution renderer; GIF4200ms; MP4 fully decoded252frames60fps4200ms. These are technical evidence, not visual approval. Light/dark stills and all16keys inspected. Final normal/half-speed GIF played in GIMP with live samples; full continuous review, reference-window playback comparison, live HTML interaction, Aseprite reopening and target engine testing remain unverified.

Corrections before playback: removed alpha below200, mirrored all actor keys to correct generated right-facing direction, registered boots with a narrow central mask instead of copying cape edges, chose return exposures through existing intermediate keys. No artistic repair was inferred from sparse playback samples. Main remaining risks: coarse gesture spacing, hood/hand silhouette continuity, small anatomical-eye readability and membrane edge correspondence during closure. Publish as draft until these are reviewed.
