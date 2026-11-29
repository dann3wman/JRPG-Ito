# The Abbot: phase-entry action warning

2026-11-29 · B022. Default `ccr-d8829a5a-ays4x1`, source `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91`.
Branch: `bestiary/2026-11-29-abbot-phase-warning`. Implementation commit: `29d446ab6ab143592d4441d9f366c2d967772bff`. [Draft PR68](https://github.com/dann3wman/JRPG-Ito/pull/68), not merged.

At1000/2000HP, the original preview advertised Chant but the free phase gate rerolled Prayer Staff with RNG0.99. At1001HP it executed stored Chant. The initial regression failed on this stale preview.

The card now warns: Phase change → Chant or Prayer Staff chosen when it acts. The turn-order title says Phase change. Normal plans and sleep retain precedence. Preview does not roll or mutate state. No combat, asset, probability or lore changes. This follows FFX's readable CTB principle: a player choosing Counter-Melody must know the apparent Sound attack may be replaced.

Validation:18 HP/phase/coffin combinations, real transition execution with sealed/open/standing Listener, above-half control, healing across threshold, sleep, empty plan, preview state/RNG purity, Counter-Melody cancelling Chant, and existing phase-two coffin reopening. [Simulations](2026-11-29-abbot-phase-warning-simulations.json):100 per advisor/attack/random before and after, seed1. Every summary identical: advisor97% wins and46.98 commands in wins, attack/random0%, no timeouts/stalls. Baseline untouched; generated reference refreshed and unchanged.

Repository checks: tools/check.sh passed, including data/reference, live regressions, animation continuity/parity and authoring, and five simulations per encounter. Two existing documented drift warnings and16 attachment notices remain. git diff --check passed.

Draft required: fresh Chromium launch fails because `/usr/lib/chromium/chromium` is missing. Browser layout and playback remain unverified. Related Listeners sheet, nine-bone rig, four clips, atlas and lore inspected; Abbot procedural battle drawing inspected in source. No art approval claimed.

Current default is unchanged from the previously read instructions/design/status/style/glossary and boss/sprite workflow files. Relevant Listeners spec and actual code read again. PR65 generation12/revision31 is newest; compare every earlier queue head back to default revision5. Preserve all history and import tracker metadata only. PR29-67 checked, including Shio Shell and Sayo Haste art. Preserve PR35 previewPlan support when combining overlapping shared preview functions.

Generation13 [audit](2026-11-29-audit.json) covers all five categories. New B023 is a separate Abbot counter bug: transition action is omitted from phase-two reopening count, delaying the first sealed coffin revival until action3 rather than2. Already-p2 control revives on2. This is queued, not implemented. One actionable item and six blockers remain.
