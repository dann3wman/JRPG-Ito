# Kuro: Darkga action v01, 2026-12-03

# Kuro: Darkga v01

New 4600 ms all-enemy battle-action study. **Incomplete visual-review draft**, not artistic or engine approval. [Playable offline HTML](../../assets/party-fx/kuro-darkga-v01/kuro-darkga.v01.html), [MP4](../../assets/party-fx/kuro-darkga-v01/kuro-darkga.v01.mp4), [APNG](../../assets/party-fx/kuro-darkga-v01/kuro-darkga.v01.apng), [GIF](../../assets/party-fx/kuro-darkga-v01/kuro-darkga.v01.gif).

Darkga is Kuro's established all-enemy spell (design-doc.md, Black Magic table), useful for the Lamp Hollow's three Wicks. A fresh all-state PR search found no Darkga animation package. This run creates one overhead hollow apparition and three synchronized target-centered pillars, with buildup, suspension, contact, target recoil, overlapping residue and cleanup. No combat rules, damage values or status logic change.

Eight NEW generated drawings: wisp, unfolding ribs, forming veil, open veil, pillar, flared impact, peeling ribbons and scraps. The source PNG and complete prompt are in source/. Twelve corrected Kuro casting drawings are reused unchanged from review PR72, via PR76 commit650fef368d36072976abf4b445cbd9534bba34d2. Actor SHA2563751321928133f775b73d5aa8974dbc4710bbce0cc198355345c3c137eba17b2. Renderer/export utilities derive from PR76; no Darkra flower art is reused. Three instances of the reused training target are secondary context, labelled outside usable art. Kuro is not a placeholder.


Full geometry, chronology, dependencies and checks: [package](../../assets/party-fx/kuro-darkga-v01/README.md).

## Complete creation prompt

```text
Create one transparent 4-column 2-row regular sprite sheet, exactly eight equal square cells, no text or borders. New DARKGA gothic horror spell VFX, crisp 16-bit pixel treatment, limited palette black ink, indigo, bruised blue, pale desaturated cyan and bone ivory. Substantial sculpted spectral forms, stepped pixel edges, no smooth glow. Row1 is one overhead hollow bell apparition forming: cell1 small descending ragged blue wisp; cell2 arched ribs unfolding sideways; cell3 large spectral bell with stretched draped membrane and three hollow cavities underneath, no eyes, no face, no architecture; cell4 same bell fully open with dripping sharp downward teeth and deep empty interior. Row2 is one vertical target-centered pillar through its life: cell5 tall narrow solid blue-black spectral pillar with an ivory central slit, tapering at top, torn veils along sides; cell6 pillar opening violently into tall overlapping jagged veils and a broad ragged ground flare; cell7 broken pillar peeling apart into three curling spectral ribbons; cell8 low scattered curling scraps and fading shards. Keep exact common center per cell, at least 12 percent transparent margin all sides, biggest forms occupy75 percent cell. Row1 width dominant, row2 height dominant. Real alpha transparency; no people, no background, no runes, no flower, no hourglass, no letters. This is one cohesive action-specific effect sheet, not a painted scene.
```
