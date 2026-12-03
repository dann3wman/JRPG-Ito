# Bestiary refinement queue

Updated 2026-12-03. Generation19, revision41. The [tracker](refinement-queue.json) preserves all task and blocker history, including unmerged deliveries. Source: current default `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91`; newest incoming tracker: [PR77](https://github.com/dann3wman/JRPG-Ito/pull/77), generation17/revision39.

B025 corrects Archbishop Orlen's Lament description to match its existing target rule. [Review](reviews/2026-12-03-orlen-lament.md). Delivery: [draft PR](https://github.com/dann3wman/JRPG-Ito/pull/80), implementation `a38b2d1ca28445d997c1e158e5d52b1c5488bb05`.

**Actionable pending:0. Blocked:6.** Next: browser review of B025 when available, or a fresh bestiary audit on the next run. Do not reimplement delivered tasks.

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

## Current audit

[Source and metadata audit](reviews/2026-12-03-audit.json):45 enemy records,37 encounters,22 rigs,88 clips and6 battle mappings, freshly counted. All22 sheets decoded. Numeric checks passed; this is not full visual certification. Orlen's sheet, rig metadata and canon were inspected; no art changed.

The four visual/integration blockers remain pending live normal/slow playback. The current browser failure is a missing Chromium binary. B010 still needs the finale design conflict resolved; B011 needs encounter capabilities. Historical blockers remain preserved in the tracker.

Each run resolves the current default, reconciles all bestiary heads, checks overlapping work, and delivers at most one entry refinement on a dedicated branch. An empty actionable queue triggers a fresh audit, not invented work. Never merge or count an unmerged delivery as accepted. Earlier review files absent from default remain in their recorded delivery PRs.
