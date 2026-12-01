# Last Beastcaller's Pelt: hound-release cadence

Date: 2026-12-01. Task B024. Branch `bestiary/2026-12-01-pelt-release-cadence`.

Implementation commit: `2f2c1b46db20b6175be8d900c477367e4c31fe2c`. PR: [#74](https://github.com/dann3wman/JRPG-Ito/pull/74). Delivery is draft, not merged or visually accepted.

## Source and selection

Current default `ccr-d8829a5a-ays4x1` at `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91`. Latest tracker is PR #71 head `98ea7ee8a88949b211aadc80fbe317c7e887c7c8`, generation 14 revision 35. Compared default and every bestiary head, preserving every earlier task verbatim. Only tracker metadata imported. PRs #72/#73 add Kuro art and do not overlap Pelt. No unrelated unmerged code copied.

No pending task existed. The [fresh audit](2026-12-01-audit.json) covers all current enemy/encounter records, sheet metadata, rig/clip inventory, viewer lore and open PR identities. Pelt's new reproduced execution defect became B024 in generation 15. After implementation, generation 16 retains six blockers and zero new actionable items. This is a bounded audit, not exhaustive certification.

## Defect and fix

With the hound holding and Thrash queued, KO Goku before the Pelt's third action: preview says Thrash at Goku, but Put On executes early. On action4 it executes Empty Sleeve instead. The same inversion repeats on7/8. `execScripted` increments `count` before `onTurn`; its fallback planner then defaults to `count+1`.

Pelt now replaces only a stale Thrash with `planNext(e, e.count)` when releasing the hold. All ordinary calls still default to the upcoming action. A valid plan, including its stored target after a sleeping turn or a prior lethal Thrash, is preserved. Pure preview hooks show Put On on every fourth upcoming action and Empty Sleeve otherwise, with an explicit targeting rule and the fact that the replacement target is selected when it acts. Sleep takes preview precedence. Reviving Goku before execution restores the held Thrash display.

This preserves the FFX CTB precedent: the player can read when a vulnerability window will open. No stats, hold duration, attacks, damage, canon or art changed. The procedural battle art, nine-bone viewer rig, four clip definitions, atlas and sheet were inspected. The viewer rig is not battle-integrated, and no asset integration is claimed.

## Validation

- RED: the new regression against the default script fails because it displays Thrash instead of Empty Sleeve; independent execution reproductions show turns 3/7 wear and 4/8 sleeve.
- GREEN: 54 count/hold/availability cases; actual lethal `hitParty`, pure repeated previews, target retention, sleep, revival, two-turn hold, Provoke bypass and Blink gating. The test loads the real game script.
- Seed 1, 200 runs per policy before and after, 1200 final comparison runs total. Every summary field is identical. Advisor100% win,33.46 winning commands; attack0%; random82.5%,105.824 winning commands. One existing random timeout (0.5%) remains on both sides, zero stalls. These runs do not prove the rare release path is absent; the targeted regression exercises it directly.
- An intermediate implementation unnecessarily replanned valid actions, changing random results. It was narrowed to stale Thrash only; the final comparisons above are from the corrected implementation. [Raw final comparisons](2026-12-01-pelt-release-cadence-simulations.json).
- Pelt baseline regenerated with `--write-baseline -n200`, preserving all other entries. It is byte-identical to the existing baseline. Reference regenerated through `node tools/data-export/export.js`, also unchanged.
- Final `tools/check.sh`: passed data integrity, both existing Tongue regressions, Pelt regression, reference freshness, animation continuity/authoring/parity and all 37 encounter smoke runs (5 each). Two known design drift warnings and 16 attachment notices remain. `git diff --check` and final diff inspection passed.
- Browser attempt: `/usr/bin/chromium --headless --no-sandbox --dump-dom about:blank` fails because `/usr/lib/chromium/chromium` is missing. No live browser rendering, playback or visual approval claimed.

## Integration and limits

Explicit `planNext` action argument is compatible in shape with PR50/53; nullable custom-preview fallbacks overlap existing warning PRs. Preserve PR35's `previewPlan` fallback when combining. No other entry hook was imported or changed. Full combined-open-PR integration remains untested. Browser acceptance is still required, so this remains a draft.
