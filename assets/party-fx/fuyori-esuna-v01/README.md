# Fuyori Esuna v01

One new battle action: Fuyori removes Silence, Paralyze, or Confuse from one ally by drawing three affliction masks into an alchemical ring, cutting the binding, and bottling the residue. It adds an established white spell that had no action package and gives Fuyori a support animation distinct from Mix and Acid.

## Built art

- New: eight generated Fuyori key drawings, cleaned to a shared 24-colour binary-alpha atlas and fixed planted-foot registration.
- New: eight generated mask, ring, activation, moth-fracture, and residue drawings, cleaned to a shared 16-colour binary-alpha atlas.
- Reused unchanged: `kuro-ally.reused.png` from Natsu Cura as labelled target context.
- Runtime: deterministic integer placement, authored holds, one target recoil and settle, plus a separate smooth activation light. No random shake or particle offsets.

The generated sources remain in `source/`. `build.py` records alpha cleanup, registration, palette packing, ORA layers, review output, and timeline metadata. The final prompt is `source/creation-prompt.txt`.

## Geometry and playback

Native scene 384×216, output 1536×864, top-left origin, baseline 180. Actor atlas 384×192 with eight 96×96 cells. Effect atlas 512×256 with eight 128×128 cells. Both use four columns, two rows, no gutter or margin. Actor pivot is (48,86); effect pivot is (64,64). Full rectangles, bounds, labels, exposure durations, compositing, cues, and transforms are in `timeline.v01.json`.

Gameplay playback is one-shot for 4400 ms and holds ready. The HTML preview does not auto-loop. Replay clears cue history and resets all state; seek is visual-only. Exactly one gameplay cue, `status_clear`, occurs at 2200 ms. It names Silence, Paralyze, and Confuse but does not implement or rebalance them.

Pixel layers are 384×216, binary alpha, source-over, nearest filtered, and shown at exact 4×. `layer.pixel.activation.v01.png` exposes the pixel composite. The optional activation light is a separate 768×432 continuous-alpha layer, linearly filtered and screen-composited; `layer.light.activation.v01.png` exposes it.

## View and reproduce

Open `fuyori-esuna.v01.html` for Replay, Play/Pause, normal or half speed, seek, and light/dark backgrounds. `fuyori-esuna.v01.apng`, `.gif`, and `.mp4` are rendered derivatives.

```sh
python3 build.py
node test.cjs
node check-render.cjs
node export.cjs /path/to/empty-frames-dir
python3 encode.py /path/to/empty-frames-dir
python3 validate.py /path/to/empty-frames-dir
```

Status: generated and built, exported, and technically checked. Eight decoded playback samples and the light/dark activation stills were inspected. Continuous live normal/half-speed playback, professional artistic approval, and battle-engine integration remain unverified, so this package is a draft.
