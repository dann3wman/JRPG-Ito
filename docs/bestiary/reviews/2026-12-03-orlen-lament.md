# B025: Archbishop Orlen Lament description

Date:2026-12-03. Source: `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91` on `ccr-d8829a5a-ays4x1`.
Branch: `bestiary/2026-12-03-orlen-lament-description`. Implementation: `a38b2d1ca28445d997c1e158e5d52b1c5488bb05`. PR: https://github.com/dann3wman/JRPG-Ito/pull/80 (draft, not merged).

## Defect and fix

The info panel said Lament attacks the ally with the most Stress. With Kiri at95 and Natsu at150, the live script instead previews and hits Kiri:5 points from a Stress Check beats50 from fleeing. Sound-immune Sayo and Kugai are excluded. The description now says the ally closest to a Stress Check or fleeing who can hear it. The generated reference was refreshed through its generator.

This follows the project's Scan precedent: explain the actual threat so the player can protect the right ally. Orlen's fiction, damage, Stress amount, targeting algorithm, Overdrive, art and animation are unchanged. No balance baseline rewrite is warranted. No standalone Orlen boss spec exists; chapter19, the implementation-status drift row, glossary and authoring guide remain authoritative. The existing Protect/Shell and Overdrive design differences are not changed here.

## Evidence and validation

- [Targeting probe](2026-12-03-orlen-lament-probe.js), run from repository root with Node, and [observed results](2026-12-03-orlen-lament-targeting.json): six scenarios passed. Both Stress thresholds, tie-break, sound immunity, Provoke, Earplugs and Counter-Melody exercised against the real game script. Before edit, the Kiri95/Natsu150 reproduction showed the false description and actual Kiri preview together.
- [Seeded simulations](2026-12-03-orlen-lament-simulations.json):200 advisor, attack and random battles on each side,1200 total. Every summary field is identical. Win rates: advisor99.5%, attack2.5%, random49%.
- [tools/check.sh output](2026-12-03-orlen-lament-checks.txt): data/reference, existing bestiary regressions, animation continuity/authoring/parity and all37 encounters at5 runs each passed. Two known drift warnings and16 art-review notices retained. Final diff whitespace check passed.
- Chromium launch retried: `/usr/lib/chromium/chromium: not found`. No browser layout, playback or art approval claimed. Draft until info-panel review.

## Queue reconciliation and limits

PR77 generation17/revision39 is newer than default1/5 and every other bestiary head. B001-B024 and blocker history preserved verbatim. Only tracker metadata imported. PR38's Orlen phase warning was inspected and is independent; no unmerged game code copied. New party-art PR78/79 does not overlap Orlen.

[Fresh five-category audit](2026-12-03-audit.json) found B025, generation18. Post-fix review exhausted actionable work; generation19 retains six blockers with no newly justified task. The audit is bounded source/metadata coverage, not exhaustive proof of correctness. Earlier review files remain in their linked PRs. No combined-open-PR integration test performed.
