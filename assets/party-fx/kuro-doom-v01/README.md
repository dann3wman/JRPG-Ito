# Kuro Doom v01

One new 4.6-second activation sequence, incomplete visual-review draft.

- [Playable HTML](kuro-doom.v01.html), download and open locally.
- [MP4](kuro-doom.v01.mp4), [APNG](kuro-doom.v01.apng), [GIF](kuro-doom.v01.gif).
- [Brief and full prompt](../../../docs/sprite-requests/kuro-doom-action-2026-12-01.md).
- [Timeline/import JSON](timeline.v01.json), [validation](validation.v01.json), [4x review](review.v01.4x.png).

Eight new generated hourglass effects. Twelve casting poses reused unchanged from corrected PR72, preserving its sleeve repair; secondary target labeled PLACEHOLDER. New turning, fracture and countdown-seal choreography. Source PNGs, renderer/build code and genuine layered ORA included. No Aseprite source. No gameplay edits.

Reference available, specified, built and exported. Technical results in validation JSON. Live browser launch produced no window; normal/half-speed continuous review, live controls and engine integration unverified. Not artistically approved. Persistent seal stays at the end; replay resets it. No target turns or KO simulated.

Rebuild from this directory: python build.py; node test.cjs; node check-render.cjs; node export.cjs /tmp/doom-frames; python encode.py /tmp/doom-frames; python validate.py /tmp/doom-frames. Execute sequentially. Requires Pillow/NumPy, @napi-rs/canvas and FFmpeg. See brief for exact geometry, layers, timing and provenance.
