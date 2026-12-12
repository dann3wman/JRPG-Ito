# Goku: Howl v01

New 4.2-second standalone battle action. **Built, exported, technically checked and played in the published browser player at normal and half speed. Draft pending artistic approval and engine integration.**

[Playable offline player](goku-howl.v01.html) | [MP4](goku-howl.v01.mp4) | [APNG](goku-howl.v01.apng) | [GIF](goku-howl.v01.gif) | [4x review sheet](review.v01.4x.png) | [Actual validation](validation.v01.json)

Goku draws breath, opens her claw and chest, and releases a spectral beast jaw across all enemies. The jaw expands, crosses the group, closes into a weakening collar, fractures, and clears while the targets recoil and settle. The preview reports one `attack_down` cue at 1900 ms. It does not change stats or duration rules. This is exactly one new action.

Howl is useful now because Goku had an established all-enemy Attack Down ability but no playable action package, while several recent open PRs already cover other characters and Goku's Quake is an unrelated existing action. It adds a readable non-damage debuff sequence without revisiting Spiral Cut, Cure, or the separate character-sheet review work.

## Status and provenance

| Stage | Result |
| --- | --- |
| Reference available | Yes. Current cast, embedded Goku art, design docs, continuity specs, review rotation, open PRs, and all five supplied timing clips were inspected. |
| Specified | Yes. The action brief, timeline, layer rules and complete creation prompt are included. |
| Generated and built | Yes. Eight new Goku drawings and eight new apparition drawings were cleaned, registered and assembled. |
| Exported | Yes. Native PNG, ORA, exact 4x, review sheet, HTML, APNG, GIF and MP4 are present. |
| Technically checked | Yes. Asset, renderer, control, decoder and published browser playback checks pass. |
| Artistically approved | No. One live visual review pass was completed, but project art approval is not claimed. |
| Engine-tested | No. This is a standalone scene and cue contract, not battle-engine integration. |

Default branch was `ccr-d8829a5a-ays4x1` at `98dd195aeba2c73e7c2726251a20ee7966f413a1` when work started. Current open action and review PRs were checked. PR #104's Sayo Haste foot-contour correction was inspected and preserved without reuse or modification.

Continuity files `miren_recovery_bridge_v01_spec.txt`, `natsu_halo_glance_v01_spec.txt`, and the current review rotation were read as references, not implementation proof. Halo Glance v02 remains the later repository source record. Five supplied FFRK clips were freshly sampled at their stated action windows. Their buildup, layered target coverage and cleanup informed pacing; no footage or copied effect art is committed.

## New and reused material

| Material | Contribution |
| --- | --- |
| `source/goku-howl.generated.png` | New generated 4x2 Goku action study, retained unchanged as source evidence. |
| `source/howl-apparition.generated.png` | New generated 4x2 spectral-jaw and pressure-band study, retained unchanged. |
| `goku-howlcast.v01.png` | Eight new cleaned 96x96 actor drawings with stable soles and one common scale. |
| `howl-apparition.v01.png` | Eight new cleaned 128x128 effect drawings with preserved small-to-large-to-small progression. |
| `target-context.png` | Reused from Goku Quake v01, displayed three times only as visibly labelled secondary placeholders. |

No previous action choreography, effect raster, review correction or portrait was renamed into this package. Runtime motion supports the 16 new drawings with deterministic translation and group response.

## Geometry and compositing

Origin is top-left, +x right, +y down. Native scene is 384x216 and rendered at 1536x864. Safe bounds are x8..375 and y8..207, baseline y180. Goku faces left with feet at (280,180). Target placeholder feet are (88,180), (120,164), and (152,180). The moving effect pivot begins near (250,138) and settles at (120,142).

Actor atlas is 384x192, four columns by two rows, 96x96 cells, no gutters or margins, pivot (48,86). Effect atlas is 512x256, four columns by two rows, 128x128 cells, no gutters or margins, pivot (64,64). Full frame rectangles, measured occupied bounds, palettes and anchors are in `timeline.v01.json`.

| Order | Layer | Alpha and blend | Filtering and scale |
| --- | --- | --- | --- |
| 0 | Opaque battlefield background | Opaque, source-over | 384x216 nearest, exact 4x |
| 1 | Rear howl light | Continuous alpha, screen | 768x432 linear, 2x output |
| 2 | Targets, actor, apparition, status marks | Binary alpha, source-over | 384x216 nearest, exact 4x |
| 3 | Foreground breath light | Continuous alpha, screen | 768x432 linear, 2x output |

Pixel art is never blurred, crossfaded or rotated. Smooth light is explicitly separate. The target response uses smoothstep motion rounded to native integer pixels, with no random shake. Pixel status chevrons remain binary and hide on their authored hold.

## Drawings and timeline

| Cell | Actor state | Actor start / hold | Effect state | Effect start / hold |
| --- | --- | --- | --- | --- |
| R1C1 | GH01 ready | 0 / 400 ms | HF01 breath knot | 900 / 180 ms |
| R1C2 | GH02 draw breath | 400 / 300 ms | HF02 small jaw | 1080 / 200 ms |
| R1C3 | GH03 open chest | 700 / 300 ms | HF03 opening jaw | 1280 / 250 ms |
| R1C4 | GH04 release howl | 1000 / 280 ms | HF04 apparition apex | 1530 / 350 ms |
| R2C1 | GH05 howl apex | 1280 / 600 ms | HF05 crossing bands | 1880 / 400 ms |
| R2C2 | GH06 sustain | 1880 / 300 ms | HF06 weakening collar | 2280 / 420 ms |
| R2C3 | GH07 exhale recoil | 2180 / 320 ms | HF07 broken collar | 2700 / 320 ms |
| R2C4 | GH08 settle | 2500 / 300 ms | HF08 residue | 3020 / 280 ms |

GH01 returns from 2800 through 4200 ms. Cues are breath 700, howl 900, attack_down 1900, effect_clear 3300, action_complete 4200. The effect hides at 3300 ms. Terminal state is Goku ready, targets settled, lights and apparition hidden.

The HTML player is self-contained and has replay, pause, normal/half speed, light/dark backgrounds and a non-event seek slider. It does not auto-loop. Replay clears cue history and resets actors, effects and target response. APNG and GIF request one repeat for review convenience; MP4 is a single 4.2-second pass. Gameplay policy remains one-shot.

## Deliverables and reproduction

`source/creation-prompts.txt` contains the complete submitted art requests and assembly contract. The generated originals remain editable evidence. Each cleaned atlas also has a real layered OpenRaster file with value partitions that recomposes exactly; semantic costume-part layers and Aseprite files are not claimed. `review.v01.png` keeps bitmap labels and cell borders outside import cells, and `review.v01.4x.png` is an exact nearest-neighbor enlargement.

Dependencies are Python 3, Pillow, NumPy, Node.js, `@napi-rs/canvas`, Playwright, Chromium, ffmpeg and ffprobe. From this directory:

```sh
python build.py
node test.cjs
node check-render.cjs
node export.cjs /absolute/scratch/howl-frames
python encode.py /absolute/scratch/howl-frames
node browser-test.cjs /absolute/scratch/browser-captures
python validate.py /absolute/scratch/howl-frames
```

## Verification and limitations

Actual checks cover dimensions, row-major frame rectangles, palettes, binary pixel alpha, shared registration, anchors, safe bounds, exact 4x replication, ORA recomposition, all 4201 integer millisecond states, cue counts, terminal cleanup, replay reset, pause, half speed and seek behavior. All 252 decoded APNG render slots match the lossless renderer; GIF totals 4200 ms; MP4 decodes 252 frames at 60 fps and 4.2 seconds. First and terminal scene pixels match.

Preparation, apex, contact, residue and recovery frames plus dark/light scene stills were inspected. The first cleaned effect pass had flattened the size progression; it was rebuilt with one sheet-wide transform. Partial-alpha status marks were moved out of the crisp pixel fade path. The published self-contained player then ran to terminal state at normal and half speed in Chromium. Live pause held at 594 ms, seeking to 2500 ms emitted no cues, replay cleared history, and both backgrounds rendered.

Remaining limits: target actors are labelled placeholders, no sound is supplied, project artistic approval is still open, and the battle engine has not consumed the cue or assets. Treat this as a technically validated draft with one completed live playback pass, not production approval.
