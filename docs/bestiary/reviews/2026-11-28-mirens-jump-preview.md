# The Mirens: phase-entry Jump preview

2026-11-28 · B021. Default `ccr-d8829a5a-ays4x1`, source `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91`.
Branch: `bestiary/2026-11-28-mirens-jump-preview`. Implementation commit: `8a71f87abf882a644947d37a3d9020bc383ea02c`. [Draft PR65](https://github.com/dann3wman/JRPG-Ito/pull/65), not merged.

With two grounded copies and `leap=false`, the original preview said Spear, then the phase gate entered phase two and executed Jump. The three-copy control correctly used Spear. The initial regression failed on this mismatch.

Only the Mirens' two preview hooks change: use `phaseOf(e)` from surviving copies instead of stored phase. Land still takes precedence for an airborne copy, with its selected target. No shared preview machinery, combat logic, probabilities, assets or lore change. This follows FFX's readable CTB principle: impending untargetability must be visible before choosing an attack.

Validation: 40 copy-count/phase/leap/air combinations, real execution, copy loss, landing precedence/target text, rotation, sleep, and the real Miren response hook. Preview state and RNG purity verified. [Simulation evidence](2026-11-28-mirens-jump-preview-simulations.json): 100 advisor, 100 attack, 100 random before and after, seed1. All summary fields identical. Advisor100% wins,35.91 commands; attack0%; random89%; no timeouts or stalls. Baseline unchanged. Reference regenerated and unchanged.

Repository checks: tools/check.sh passed, including data/reference, live regressions, animation continuity/parity and authoring, and five simulations per encounter. Two existing documented drift warnings and16 attachment notices remain. git diff --check passed.

Draft required: fresh Chromium launch fails because `/usr/lib/chromium/chromium` is missing. No browser or playback approval claimed. Mirens use procedural battle drawings, inspected in source, with no viewer rig, atlas or clip set. No raster asset deliverable is required for this AI preview correction.

Current instructions, canon, style and status files were checked against the previously read versions at the unchanged default SHA; no differences. Mirens spec and actual script reviewed. PR62 generation11/revision29 is newest, ahead of PR59 and all earlier queue heads. Preserve every delivery and blocker. PR29-64 reviewed, including new Fuyori Mix review and Shio Shell art; no overlap. Import tracker metadata only.

Generation12 [audit](2026-11-28-audit.json) covers all five categories at source/metadata level. B022 records the Abbot's half-health replan: preview Chant but execution Prayer Staff; above-half control remains Chant. That task is queued, not implemented here. One actionable task and six blockers remain.
