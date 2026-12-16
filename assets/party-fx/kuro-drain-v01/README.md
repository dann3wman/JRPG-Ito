# Kuro Drain v01

One new 4600 ms battle-action draft: prepare, open a target-centred aperture, extract at 1600ms, return a pearl to Kuro at 2700 ms, recover and clear by 3400 ms. No gameplay changes.

- [Playable self-contained HTML](kuro-drain.v01.html): download and open locally. Replay, pause, normal/half speed, seek, light/dark. No automatic loop.
- [MP4](kuro-drain.v01.mp4), [lossless APNG](kuro-drain.v01.apng), [GIF](kuro-drain.v01.gif).
- [Full implementation brief and complete prompt](../../../docs/sprite-requests/kuro-drain-action-2026-11-30.md).
- [Timeline/import metadata](timeline.v01.json), [actual validation](validation.v01.json), [labeled 4x review](review.v01.4x.png).

Twelve new Kuro drawings and eight new generated effect drawings. The 64 px secondary training target is reused and labelled PLACEHOLDER. New target reaction and deterministic return arc, with separate smooth light/echo compositing at 60 fps. No actor cutout sliding, camera shake or unrelated gameplay edits. Actor 384x288 and FX 512x256 atlases use 96 px and 128 px cells respectively, zero gutters, top-left origin. Details and pivots in JSON.

Status: references inspected; specified; generated/built; exported; technically checked. Artistic approval: no. Engine-tested: no. Standalone incomplete draft. GIMP playback started at 1x/0.5x with live samples, not full continuous-motion approval. Receiving art was reduced after the observed overlap. Revised continuous playback and live HTML controls remain unverified. Head/hand continuity and residue readability need review. Aseprite is unavailable; genuine layered ORA files are supplied and programmatically reopened. Layers are value-separated, not semantic limbs.

Original PNGs and prompts are in source/. Native atlases and exact 4x PNGs are clean imports. Review labels remain outside usable cells. All outputs are reproducible from the saved source raster images. Re-running image generation itself is nondeterministic.

## Rebuild

From this directory, with Python 3/Pillow/NumPy, Node plus @napi-rs/canvas, FFmpeg/ffprobe installed:

```sh
python build.py
node test.cjs
node check-render.cjs
node export.cjs /tmp/kuro-drain-frames
python encode.py /tmp/kuro-drain-frames
python validate.py /tmp/kuro-drain-frames
```

Wait for export to finish before encoding. Set NODE_PATH to your installed module directory if needed. The frame directory belongs outside the repository. build.py resets export/check statuses; validate.py promotes them only after actual checks. Run bash tools/check.sh from repository root before commit.

The HTML and gameplay choreography are one-shot. APNG plays once; GIF requests one repeat for convenient review; MP4 has no embedded loop. Replay resets actors/effects/cue history. Seek changes imagery only and never dispatches game events. No current game importer or battle integration was modified.

## Canonical delivery repair, 2026-12-13

The merged v02 actor cleanup from PR72 is now applied by build.py and used by this package's native PNG, layered ORA, review sheets, embedded HTML and regenerated APNG/GIF/MP4. KR04 local (35,67) is transparent. All other actor pixels and authored timing remain unchanged. See [review and validation](../../../docs/animation-reviews/2026-12-13-kuro-drain/README.md). The versioned v02 actor remains the matching art source. This closes a delivery gap; it does not grant artistic or engine approval.
