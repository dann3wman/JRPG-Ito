# Kuro: Darkra action v01, 2026-12-02

Purpose: implement one previously unbuilt canon heavy single-target spell for Kuro. Scope is one 4600 ms standalone action: preparation, black-glass flower, compressed hold, contact, target recoil, fragments and recovery. No combat rules or separate review task changes.

[Package, import contract, source/dependency provenance and validation](../../assets/party-fx/kuro-darkra-v01/README.md). [Playable offline HTML](../../assets/party-fx/kuro-darkra-v01/kuro-darkra.v01.html). [Timeline](../../assets/party-fx/kuro-darkra-v01/timeline.v01.json).

Confirmed: canon Darkra; default branch/commit and open PR inspection; corrected actor available from PR #72; five reference clips available; current continuity specs and review log v30 inspected. Proposed: black-glass flower interpretation. Built: eight new effect drawings and new choreography with twelve reused casting poses. Exported and technically checked; continuous visual review blocked, artistic and engine approval pending. Placeholder is only the training target.

New art source is retained in the package. Generation used the built-in image tool. Deterministic alpha/palette cleanup and native registration are implemented in build.py. Real value-separated OpenRaster layers substitute for Aseprite. The package README specifies all dimensions, anchors, layer modes and timings and distinguishes generated drawings from runtime transforms.

## Complete creation prompt

```text
Use case: stylized-concept. Create ONE transparent game VFX sprite sheet for Kuro's DARKRA, a dark gothic horror single-target spell. Exactly eight drawings in a perfectly regular 4-column 2-row grid, equal cells, no text, no borders, no background. Crisp 16-bit pixel art, deliberate pixel clusters and stepped contours, restrained 16-color palette of near-black plum, bruised violet, tarnished silver and sharp ivory. This is a magical BLACK GLASS FLOWER, angular hooked petals with hollow interior, never a conventional colorful flower. Same central anchor and physical scale across cells; generous transparent margins. Reading left to right: 1 tiny diamond seed and two short curling glass spines, 2 four unfolding hooked petals with tiny shards, 3 broad open six-petal black-glass corolla surrounding an empty center, 4 petals curving inward like a predatory cage almost closing, 5 all petals compressed into a small sharp luminous ivory diamond with dense black shell, 6 violent radial glass fracture with sharp ivory core and six thick hooked flying fragments, 7 the same fragments spreading and breaking into smaller angular chips, 8 sparse dying dark-violet glass chips and ash, center now empty. Draw substantial sculpted glass surfaces, multiple tonal facets and serrated edges. Do not add circles, runes, skulls, clocks, hourglasses, people, scenery, smooth glows or letters. Largest flower and burst occupy about 70 percent of their cell width and height. Small seed and final ash stay small within same cell. Actual alpha transparency, hard pixel edges. Wide sheet 2:1 aspect ratio.
```

## References

- [Miren recovery bridge v01](https://chatgpt.com/library?file_id=libfile_6bfe860bb62c8191afed0871b6e0e0c2&account_id=personal), specification only.
- [Natsu Halo Glance v01](https://chatgpt.com/library?file_id=libfile_ba10f229c3608191af2cf0b314dc8e73&account_id=personal), superseded source/masks by [repository v02](natsu-halo-glance-v02-2026-11-14.md).
- [Current animation review log](https://chatgpt.com/library?file_id=libfile_e3bd1f9d5db0819185bc1c703e5bf682&account_id=personal), v30, Dec 1 entry; [actual review PR #75](https://github.com/dann3wman/JRPG-Ito/pull/75).
- [Launch/sweep footage](https://chatgpt.com/library?file_id=libfile_3d08908cd9608191bfd139d2d53d011c&account_id=personal), 8-14 s.
- [Movement/contact footage](https://chatgpt.com/library?file_id=libfile_bde1fc1da2408191baeb0cf4de9e3547&account_id=personal), 8-14 s.
- [Apparition/pillars footage](https://chatgpt.com/library?file_id=libfile_5ea2416c3fc08191afb807b6f13ec63b&account_id=personal), 12-17 s.
- [Convergence footage](https://chatgpt.com/library?file_id=libfile_585af039e0708191996443e0c5c5bfc0&account_id=personal), 8-11 s.
- [Party column footage](https://chatgpt.com/library?file_id=libfile_643cd8293c4c81918fee2fa51a3decf4&account_id=personal), 13-15.5 s.

Footage sampled as stills in this run, not freshly reviewed continuously. No footage is committed.
