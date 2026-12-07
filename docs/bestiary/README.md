# Bestiary refinement queue

Updated 2026-12-07. Generation23, revision49. [Canonical tracker](refinement-queue.json).

No entry changed: a fresh audit of the integrated default found no new justified refinement. **Actionable pending: 0. Blocked: 6.** Next: outstanding visual checks when feasible, otherwise a fresh source audit.

[Review](reviews/2026-12-07-audit.md) · [Audit evidence](reviews/2026-12-07-audit.json) · [Checks](reviews/2026-12-07-checks.txt) · [Draft PR](https://github.com/dann3wman/JRPG-Ito/pull/91). Commit: `fa34f0b561e4f94067bcb361df981d4d5a9fc3b1`.

## Source reconciliation

Current default: `98dd195aeba2c73e7c2726251a20ee7966f413a1`. PR88 integrated PR29-87, including the generation22/revision47 tracker. No newer open bestiary head exists. PR89 (Goku Quake review) and PR90 (Fuyori Esuna) concern party animation. No unrelated unmerged implementation copied.

The table below preserves historical task records. For PR29-87, code delivery is now integrated through [PR88](https://github.com/dann3wman/JRPG-Ito/pull/88); this does not replace outstanding visual or balance acceptance. No new claim about PR22 merge state is made.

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

Fresh counts: 45 enemy records, 37 encounters, 22 rigs, 88 clips and six battle mappings. All22 sheet hashes match December5. Expected integrated metadata changes are Well-Rested lore, Tide-Widow phase Stress and Orlen Lament targeting. tools/check.sh passes on the combined default, including all17 bestiary regressions, 5368 sampled poses and185 encounter smoke battles. Two existing drift warnings and16 attachment notices remain.

B004/B005/B006/B008 still need normal/slow playback and visual validation; local Chromium fails to launch because its executable is missing. B010 retains its finale design conflict; B011 retains missing encounter capabilities. All25 task records and blocker history are preserved.

Each run reconciles default and bestiary heads and selects one justified independent task. An empty queue triggers a fresh audit. Do not reimplement delivered tasks, manufacture changes, merge, or count numerical tests as visual approval.
