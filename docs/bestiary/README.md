# Bestiary refinement queue

Updated 2026-12-04. Generation20, revision43. [Canonical tracker](refinement-queue.json).

No entry changed today: the refreshed audit found no new confirmed task. All25 prior task records and delivery states are preserved. **Actionable pending:0. Blocked:6.** Next: complete outstanding visual checks when feasible, otherwise reevaluate current sources on the next run.

[Audit](reviews/2026-12-04-audit.md) · [Inventory and source identities](reviews/2026-12-04-audit.json) · [Check output](reviews/2026-12-04-checks.txt) · [Draft PR](https://github.com/dann3wman/JRPG-Ito/pull/83). Commit: `5e5291200f486b33922b92ddbe585fc2edc761ac`.

## Queue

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

Current default remains `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91`. Incoming tracker is PR80 generation19/revision41. New PR81/82 change Natsu party art, not bestiary entries. Older review files absent from default remain in their recorded delivery PRs; no unrelated unmerged code is copied here.

Fresh counts:45 enemy records,37 encounters,22 rigs,88 clips and6 battle mappings. All22 sheet hashes and viewer metadata match the prior audit. tools/check.sh passed with two known drift warnings and16 attachment notices. This is a bounded source/metadata audit, not full visual certification.

B004/5/6/8 still need normal/slow playback and visual validation. Chromium's executable is missing. B010 still needs the finale design conflict resolved; B011 needs encounter capabilities. Their original blocker history remains in the tracker.

Each run resolves the current default, reconciles all bestiary heads, checks overlap, and selects one justified independent refinement. An empty queue triggers a fresh audit. Do not reimplement delivered work, manufacture tasks, merge or call draft work accepted.
