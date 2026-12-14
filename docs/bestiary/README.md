# Bestiary refinement queue

Updated 2026-12-14. Generation 30, revision 63. [Canonical tracker](refinement-queue.json).

The Face Thief now connects its borrowed features to Ostrel's sleepers and the threat to Kiri. Bone-authoring detail is retained only in a source comment. **Actionable pending: 0. Blocked: 6.** Delivered for review, not merged or fully accepted.

[Review](reviews/2026-12-14-facethief-lore.md) · [Inventory](reviews/2026-12-14-inventory.json) · [Checks](reviews/2026-12-14-checks.txt) · Draft PR: https://github.com/dann3wman/JRPG-Ito/pull/111. Implementation commit: `e8428f481ce8588acf517c3a6f36651606ebf96b`.

| ID | Entry | Task | Status | Delivery |
| --- | --- | --- | --- | --- |
| B001 | The Tongue (licker / tongue2) | Reveal Grab immediately after a three-character rescue | Visual review outstanding; historical state in tracker | [PR](https://github.com/dann3wman/JRPG-Ito/pull/22) |
| B002 | The Tongue (licker / tongue2) | Show the phase-two Grab target count in its live telegraph | Visual review outstanding; historical state in tracker | [PR](https://github.com/dann3wman/JRPG-Ito/pull/26) |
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
| B026 | Lamp Hollow | Replace visible rig terminology with the canonical hair-wick premise | delivered_for_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/97) |
| B027 | The Grey Hound | Ground the viewer lore in Goku and the final call | delivered_for_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/100) |
| B028 | Lake Hen | Restore the ranch spiral and silent Bell to viewer lore | delivered_for_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/103) |
| B029 | The Hundred Listeners | Restore the sunken monastery and monks listening for the Ear | delivered_for_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/106) |
| B030 | Last Beastcaller's Pelt | Restore the still-warm hide and temple setting | delivered_for_review | [PR](https://github.com/dann3wman/JRPG-Ito/pull/109) |
| B031 | The Face Thief | Restore the Ostrel sleepers and personal threat to Kiri | delivered_for_review | https://github.com/dann3wman/JRPG-Ito/pull/111 |

## Audit and workflow

Current default: `98dd195aeba2c73e7c2726251a20ee7966f413a1`. Incoming tracker: PR109 generation 29/revision 61, superseding all older bestiary heads. All 30 prior task records and blocker reasons are retained. Historical evidence absent from default remains in its linked delivery PR. No unrelated unmerged code copied.

Fresh counts: 45 enemies, 37 encounters, 22 rigs, 88 clips and six battle mappings. All 22 sheets decode. The complete repository check passes with two existing drift warnings and 16 attachment review notices. Chromium cannot launch, so browser layout and visual acceptance remain outstanding.

B004/B005/B006/B008 retain their visual/integration blockers. B010 needs the finale decision; B011 needs encounter capabilities. Next: outstanding editorial/browser review when feasible, otherwise a new source audit. Empty queues trigger a fresh five-category audit and generation increment. Do not reimplement delivered tasks, manufacture changes, merge, or count draft work as accepted.
