# Sayo: Counter-Melody action v01

## Purpose and scope

Build exactly one new playable battle action for Sayo. Counter-Melody is canonical and central to her defensive sound-cancel role, but it had no implementation package. The sequence covers preparation, hostile-sound approach, activation, sealed response, residue, and recovery. It does not create another spell, change balance, or implement the persistent combat state.

Confirmed ability behavior from the current design document: Counter-Melody cancels the next enemy sound attack and adds 3 Danger. This visual package emits one `counter_armed` cue and leaves all rule handling to the engine.

## Sources and dependencies

- Current repository design document and Sayo cast identity.
- Existing Sayo Haste and Silence generated sources, inspected for silver hair, pale choir dress, tuning fork, two following choir faces, scale, and silhouette. No pixels were reused.
- Current open Character Animation Review work was inspected and preserved. This action does not modify Ren Delay Shot or the separate review log.
- Five supplied FFRK clips were freshly materialized and sampled. They informed the staged buildup, layered activation, expanding effect scale, purposeful hold, and clean recovery. No footage is committed.
- Engine integration remains a dependency for persistent counter state, Danger handling, and sound-attack cancellation.

## Confirmed implementation

- One action only: Sayo Counter-Melody.
- New generated raster art: eight full-body Sayo keys and eight substantial counter-effect drawings.
- Reused raster art: none.
- Runtime: fixed caster registration, authored drawn-frame holds, one deterministic waveform translation, separate smooth wake and light, one gameplay cue.
- No placeholder actor, random shake, damage, HP, MP, status-duration, or balance mutation.

## Art and geometry

Native scene: 384 x 216. Output: 1536 x 864. Origin: top-left. Scene safe bounds: x=8..375 and y=8..207. Baseline: y=180. Sayo faces left with feet at (280,180). The effect pivots at (170,126).

| Asset | Atlas | Grid | Cell | Pivot | Alpha | Palette |
| --- | --- | --- | --- | --- | --- | --- |
| Sayo cast | 384 x 192 | 4 x 2 | 96 x 96 | (48,86) | binary | 24 colours |
| Counter effect | 512 x 256 | 4 x 2 | 128 x 128 | (64,64) | binary | 16 colours |

Both atlases have zero gutters and zero outer margins. Actor occupied bounds remain inside local x=8..87 and y=8..87 after the common inset correction. Full per-cell rectangles, bounds, state names, and pivots are in `timeline.v01.json`.

## Drawn sequence and timing

Sayo drawings: ready 350 ms; listen 300 ms; compressed anticipation 350 ms; throat guard 450 ms; fork strike 500 ms; counter-note apex 550 ms; sustained ward 500 ms; recovery 400 ms; ready 1200 ms.

The effect appears at 750 ms. Its eight drawings hold for 300, 350, 400, 450, 500, 450, 350, and 300 ms, then hide at 3850 ms. The incoming waveform moves from x=40 to x=110 to x=170 using native integer positions and smoothstep easing, then the authored seal drawings remain fixed.

Cues: `listen` at 450 ms, `counter_armed` once at 2250 ms, `effect_clear` at 3850 ms, and `action_complete` at 4600 ms. Gameplay is one-shot. The preview does not auto-loop. Replay resets all state and cue history. Seek is visual-only.

## Layer rules

1. Opaque battlefield background: 384 x 216, source-over, nearest, exact 4x preview.
2. Counter seal and caster: 384 x 216, binary alpha, source-over, nearest, exact 4x preview.
3. Rear voice wake: 768 x 432, continuous alpha, source-over, linear, 2x presentation into the 1536 x 864 output.
4. Activation light: 768 x 432, continuous alpha, screen blend, linear, 2x presentation.

The pixel and smooth-light composites are exported separately. Smooth layers do not alter the native pixel atlases.

## Copy-ready creation prompt

```text
Use case: stylized-concept
Asset type: production 16-bit JRPG battle-animation source sheets
Primary request: Build exactly one Sayo Counter-Melody action with eight coherent full-body actor keys and eight substantial unbinding effect drawings. Preserve Sayo's silver hair, pale blue and ivory choir dress, charcoal boots, tuning fork, and exactly two following choir faces. The motion progresses from listening and guarded anticipation through a sharp tuning-fork strike, sung counter-note, sustained ward, and recovery. The effect progresses from an incoming black-violet waveform through widening ivory counter-arcs, a crossed tuning-fork lattice, a closed-mouth seal, fracture, hollow ward, and residue.
Composition: each source sheet is four columns by two rows, row-major, transparent, with equal isolated cells and generous clear margins. Actor feet and body centre stay registered. Effects share a consistent centre anchor.
Style: crisp hand-placed-looking 16-bit pixel art with controlled ivory, silver, slate-blue, pale-violet, charcoal, and near-black colours. Dark one-native-pixel-style contours, deliberate clusters, clean negative space, restrained dithering only inside broad effect forms.
Constraints: no background, shadow, labels, dividers, musical-note symbols, generic magic circles, explosion, blur, antialiased haze, random particle cloud, character redesign, added faces, or missing tuning fork. Smooth light is rendered separately at runtime.

Actor source sequence: ready; listening with hand near ear; compressed anticipation with fork across chest; crossed-arm throat guard; tuning-fork strike; counter-note apex with fork upright and palm extended; sustained ward with choir mouths open; controlled recovery.

Effect source sequence: incoming dark waveform; waveform folding around two ivory arcs; twin arcs around a voice slit; crossed tuning-fork lattice; closed-mouth seal with three staff bars; trapped waveform fracture; hollow ward ring; three ivory residues and a dark curl.
```

## Delivered files and checks

The package contains original generated sources, prompt, reproducible build and renderer code, native and exact 4x PNG atlases, genuine layered ORA files, labeled review sheets, machine-readable timeline, self-contained HTML player, APNG, GIF, MP4, separated pixel/light stills, validation JSON, and repository check output.

Technical checks pass for dimensions, frame order and rectangles, pivots, eight-pixel safety bounds, binary atlas alpha, palettes, fixed actor registration, exact 4x replication, ORA recomposition, 4600 ms timing, 276 render slots, one gameplay cue, cleanup, replay reset, visual-only seeking, APNG/GIF/MP4 decoding, and rendered pixel equality. The actor fit was revised from inset 8 to 10 after the first check exposed six to seven pixels of top clearance.

Status: generated and built; exported; technically checked. Eight playback samples plus light and dark stills were visually inspected. Continuous live playback at normal and half speed, professional artistic approval, and engine integration remain unverified. This is a standalone draft, not production approval.
