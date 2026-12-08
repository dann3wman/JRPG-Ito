# Bestiary refinement queue

Updated 2026-12-08. Generation24, revision51. [Tracker](refinement-queue.json).

No entry changed: no new confirmed, feasible refinement emerged. **Actionable pending: 0. Blocked: 6.** Next: outstanding visual checks when feasible, otherwise a fresh source audit.

[Review](reviews/2026-12-08-audit.md) · [Evidence](reviews/2026-12-08-audit.json) · [Checks](reviews/2026-12-08-checks.txt) · [Draft PR](https://github.com/dann3wman/JRPG-Ito/pull/94). Audit commit: `3843c911ac4559e8cd62c204fbfae091d89ebc3e`.

Default remains `98dd195aeba2c73e7c2726251a20ee7966f413a1`. PR91 generation23/revision49 is the newest queue. All25 historical task records are preserved; these statuses are not a new assertion of merge or visual acceptance. PR88 integration context remains documented in the previous audit. PR89/90/92/93 have no bestiary overlap.

| ID | Entry | Task | Status | Delivery |
| --- | --- | --- | --- | --- |
| B001 | The Tongue (licker / tongue2) | Reveal Grab immediately after a three-character rescue | merged_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/22) |
| B002 | The Tongue (licker / tongue2) | Show the phase-two Grab target count in its live telegraph | merged_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/26) |
| B003 | Tide-Widow | Shorten the overlong chapter-five fight while preserving its Stress lesson | implemented_pending_balance_and_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/29) |
| B004 | Lamp Hollow | Connect the existing Lamp Hollow rig to its battle entry | blocked | See tracker history |
| B005 | The Grey Hound | Connect the existing Grey Hound rig to its battle entry | blocked | See tracker history |
| B006 | Lake Hen | Connect Lake Hen surfacing and diving to the battle state | blocked | See tracker history |
| B007 | The Well-Rested | Align its viewer lore with the original and copy reveal | delivered_for_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/32) |
| B008 | Archbishop Orlen | Review and, if confirmed, close ancestor-chain joint gaps | blocked | See tracker history |
| B009 | The Tongue (licker / tongue2) | Make the swallow-turn action change legible before execution | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/35) |
| B010 | The Hellstar finale | Resolve the sequential-versus-simultaneous finale design before implementation | blocked | See tracker history |
| B011 | The Puppeteers | Implement its fight after required encounter capabilities are ready | blocked | See tracker history |
| B012 | Archbishop Orlen | Make the half-HP action replan visible before execution | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/38) |
| B013 | Ruri | Reveal when copy losses invalidate the displayed Jealousy | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/41) |
| B014 | Resonance Engine Mk. IV | Warn when overclocking invalidates the stored Stomp preview | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/44) |
| B015 | The Congregation | Reveal the pending split action replan | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/47) |
| B016 | Resonance Engine Mk. IV | Keep Resonance on its documented turn during the phase-entry replan | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/50) |
| B017 | The Whisperer | Keep Read Aloud on its documented turn through phase entry | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/53) |
| B018 | Taste of Ostrel | Reveal the pending phase-entry action replacement | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/56) |
| B019 | The Whisperer | Apply the two-ally hiding rule on the half-health transition turn | implemented_pending_balance_and_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/59) |
| B020 | The Face Thief | Reveal the half-health Stare target replacement | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/62) |
| B021 | The Mirens | Show Jump when copy losses trigger phase two | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/65) |
| B022 | The Abbot | Disclose the half-health action replacement | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/68) |
| B023 | The Abbot | Count the phase-entry turn toward sealed-coffin reopening | implemented_pending_balance_and_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/71) |
| B024 | Last Beastcaller's Pelt | Keep Put On on cadence when the hound releases Goku | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/74) |
| B025 | Archbishop Orlen | Describe the actual Lament target rule | implemented_pending_visual_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/80) |

## Audit and workflow

Fresh counts:45 enemies,37 encounters,22 rigs,88 clips and6 battle mappings. All22 sheets decode and match December7 hashes. Repository checks pass, including17 bestiary regressions,5368 sampled poses and185 encounter smoke battles. Two existing drift warnings and16 attachment notices remain.

Local Chromium is missing its executable. B004/B005/B006/B008 still need visual validation; B010 its finale decision; B011 encounter capabilities. No new tasks manufactured, no prior implementation repeated. Each run reconciles queue sources and reevaluates all five categories when no actionable tasks remain.
