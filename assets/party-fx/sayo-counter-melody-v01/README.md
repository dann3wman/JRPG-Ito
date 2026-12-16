# Sayo Counter-Melody v01

One new battle action: Sayo listens for an incoming sound attack, braces her throat, strikes a tuning fork, sings the opposing note, seals the hostile waveform, and lets the ward fracture into residue before returning to ready. Counter-Melody is an established Sayo ability that cancels the next enemy sound attack. This standalone action visualizes the activation only and does not alter combat balance or implement the persistent counter state.

## Built art

- New: eight generated Sayo key drawings, cleaned to a shared 24-colour binary-alpha atlas with a fixed planted-foot pivot.
- New: eight generated waveform, counter-arc, fork-lattice, mouth-seal, fracture, ward, and residue drawings, cleaned to a shared 16-colour binary-alpha atlas.
- Reused art: none. The generated source sheets and complete prompt remain under `source/`.
- Runtime: deterministic integer placement and authored holds. The waveform uses one smoothstep translation before the drawn seal holds at the counter point. There are no random offsets, camera shake, or placeholder actors.

`build.py` performs source slicing, alpha cleanup, proportional fitting, registration, palette packing, ORA construction, review output, and timeline generation. The initial actor fit left only six to seven pixels above the tallest hair and choir silhouette. The common fit inset was increased from 8 to 10, every derivative was rebuilt, and all actor keys now meet the eight-pixel import margin.

## Geometry and playback

The native scene is 384 x 216 and the output is 1536 x 864. Coordinates use a top-left origin and a baseline at y=180. Sayo faces left with her feet at (280,180). The counter effect resolves around pivot (170,126).

The actor atlas is 384 x 192 with eight 96 x 96 cells. The effect atlas is 512 x 256 with eight 128 x 128 cells. Both use four columns, two rows, no gutter, and no outer margin. Actor pivot is (48,86); effect pivot is (64,64). `timeline.v01.json` contains every cell rectangle, occupied bound, label, drawn exposure, transform, cue, layer rule, and terminal state.

Gameplay playback is one-shot for 4600 ms and holds Sayo ready. The HTML preview does not auto-loop. Replay clears actor, effect, ward, and cue history. Seeking changes visuals only and does not emit gameplay events. Exactly one gameplay cue, `counter_armed`, occurs at 2250 ms. It signals the engine to cancel the next enemy sound attack on the party; this package does not implement that persistent combat rule.

Pixel layers are authored at 384 x 216, use binary alpha and source-over compositing, use nearest filtering, and are presented at exact 4x. `layer.pixel.activation.v01.png` exposes the pixel composite. The optional rear wake and activation light are authored at 768 x 432 with continuous alpha, linear filtering, and source-over or screen compositing. `layer.light.activation.v01.png` exposes the smooth light separately.

## View and reproduce

Open `sayo-counter-melody.v01.html` for Replay, Play/Pause, normal or half speed, seeking, and light/dark backgrounds. Downloadable derivatives are `sayo-counter-melody.v01.apng`, `.gif`, and `.mp4`.

```sh
python3 build.py
node test.cjs
node check-render.cjs
node export.cjs /path/to/empty-frames-dir
python3 encode.py /path/to/empty-frames-dir
python3 validate.py /path/to/empty-frames-dir
```

Status: reference available, specified, generated and built, exported, and technically checked. The complete decoded animation, eight sampled playback stages, terminal cleanup, and light/dark activation stills were inspected. Continuous live normal and half-speed playback, professional artistic approval, and battle-engine integration remain unverified, so this package remains a draft.
