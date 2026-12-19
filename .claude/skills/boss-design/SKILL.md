---
name: boss-design
description: Design, implement, tune and review bosses, enemies and encounters for the Humming Crystal battle prototype (FOES, SCRIPTS, ENCOUNTERS and the Helper in index.html). Use when adding a boss or role test from the design doc, changing an enemy's script or stats, rebalancing a fight, or answering whether a fight is fair, too easy or too long. This skill is self-maintaining. Every lesson from a tuning round gets logged in it.
---

# Boss design

A boss in this project is a JRPG fight that teaches one mechanic *and* an Ito story that escalates and ends on a reveal. The full method is in [`docs/guides/boss-authoring.md`](../../../docs/guides/boss-authoring.md). This skill is the working checklist and the memory of what went wrong before.

These duties always apply:

1. **Before designing or changing a fight, read [Lessons](#lessons) below** and the [horror rules and fair-horror checks](../../../docs/style-guide.md).
2. **After a tuning round or a playtest note, log what you learned** in Lessons. A tuning change isn't finished until its lesson is written down.
3. **Before a review or a tuning round, check the concept triggers** if you can reach Dan's Notion second brain. Its Notebook holds Concept entries, each with a *Revisit when* trigger (for example, a telegraph that arrives after the player commits). When one matches the fight in front of you, cite it in one sentence with its link, and add a dated line under *Cited in work* on that concept. Skip this step if you can't reach Notion.

## Tools

| Tool | Use it to |
| --- | --- |
| `node tools/data-check/check.js` | Catch broken references (rule → skill, foe → script, duplicate rule labels) and design-doc drift. Run after every edit |
| `node tools/battle-sim/sim.js <key> -n 300 [--policy advisor\|no-role\|attack\|random]` | Measure how the fight plays: win rate, length, KOs, Stress Checks, flees, Lost Turns |
| `node tools/battle-sim/sim.js --baseline` | See what a change did to every fight, as deltas from `tools/battle-sim/baseline.json` |
| `tools/ctb-planner/index.html` | Lay out a tempo puzzle before scripting it; its link goes in the spec |
| `node tools/data-export/export.js` | Regenerate `docs/reference/game-data.md` after any data change |
| `docs/reference/game-data.md` | Read every existing script in plain form; copy the nearest one |

## Workflow

### New boss or role test

1. **Spec first.** Copy `docs/templates/boss-spec.md` to `docs/bosses/<key>.md`. Fill in the story beats, the lesson, the obvious answer that must fail, and the fairness checks. If the design doc's entry for the boss is vague or contradicts a system, raise it with the user before building. Don't invent a rule the doc doesn't support.
2. **Plan the tempo** in the CTB planner if the fight is about turn order. Check that the intended answer fits at the real Speeds.
3. **Build** `FOES`, `SCRIPTS`, `ENCOUNTERS` and `STORY`, following the field reference in the guide. Write `power` and `desc` to match `run` exactly, since the info panel is the Scan.
4. **Teach the Helper** (`advise`, `adviseFocus`) the intended answer. The simulator's `advisor` policy is the Helper; a Helper that can't solve the fight makes the numbers meaningless.
5. **Verify.** Run data-check, then sim with `advisor`, `attack` and `random` (and `no-role` for a role test). Compare against the target bands in the guide. Play it in the browser once with the Helper on.
6. **Record** the sim table in the spec and the boss's row in `docs/implementation-status.md`. Write a new baseline (`--write-baseline -n 200`), regenerate the reference, and update the design doc if a documented rule changed. Commit them together.

### Tuning an existing fight

1. Measure first: `sim.js <key> -n 300` for each policy. Save the numbers.
2. Name the problem in terms of the targets ("attack wins 40%: no puzzle", "85 commands: a slog", "0 Afflicted: Stress is decoration").
3. Change one lever at a time and re-run with `--baseline`. Prefer levers that keep the lesson intact: HP and length first, then the rule that should punish the obvious answer, then raw damage last.
4. Log the round in Lessons.

### Reviewing a fight (design question)

Answer as a designer: the verdict, the precedent behind it, and the trade-off. Back it with sim numbers where they apply, and run the six horror rules and the fair-horror checks.

## Standing rules

- Every rule label in a script is unique, and every phase ends in an unconditional rule (data-check enforces both).
- Enemy plans are rolled at plan time and shown in the turn order. Never re-roll at execution; use `react: true` so the change is visible.
- Counterplay changes the plan, not the outcome behind the player's back. Orlen holding his voice under Counter-Melody is shown as a new plan.
- A `Sound` tag always comes with `sound: true`, or Counter-Melody and Sayo's and Kugai's immunity silently stop working.
- Every number in a skill's `desc` and `power` matches its `run`.
- Story bosses never hard-lock a party that lacks the intended character. Role tests may require their role.

## Lessons

Newest first. Each entry: the fight, what the numbers or a playtest showed, the cause, what changed (exact values), and the rule it suggests.

### 2026-12-11 · Lake Hen lore

- **Seen:** viewer lore explains the neck rig instead of Chapter3's ranch spiral and silent Bell. **Changed:** visible prose now follows those canonical events; authoring details stay in a comment. No combat or art changes. **Rule:** distinguish a story companion from the ordinary enemy part; Bell's silence does not remove Wet Chick Hum. Live loader and repository checks validate code, not editorial or browser acceptance.

### 2026-12-12 · Hundred Listeners lore

The viewer described a jaw hinge but omitted the monastery and the monks' purpose. Restore Chapter15's setting and the already-dead listeners, preserving the coffin, listening hand and bell. Keep rig mechanics in a source comment. A lore correction does not approve the art or resolve B022/B023 validation.

### 2026-12-13 · Pelt lore

The viewer explained pendulum timing while omitting Chapter4's still-warm hide and temple setting. Restore that identity and the hound/Put On relationship, retaining timing as a comment. Do not imply only Goku can expose it: Put On is the documented fallback. Lore review does not accept B024's outstanding browser check.

### 2026-12-14 · Face Thief lore

The viewer described separate feature bones but omitted the Chapter 18 threat to Ostrel's sleepers and Kiri. Keep the stitched girl, blank head and borrowed features; move the bone detail to a source comment. Ground the lore in the empty houses without repeating the chapter's separate Kiri reveal. This follows the existing bestiary pattern of concrete sightings rather than explanations. No combat or visual data changed. Editorial and browser layout acceptance remain pending.

### 2026-12-15 · Congregation lore

The viewer described head bones but left the crowd's hostility to Natsu unnamed. Restore the Chapter 21 crowd, square and stare while retaining its banner and fused-body identity. Keep independent head movement in a source comment. Following Hellstar Remina's persecuting-crowd premise, the description names the threat without explaining the fusion. No battle or visual data changed; editorial and browser layout review remain outstanding.

### 2026-12-03 · Orlen Lament description

- **Seen:** Kiri95 receives Lament ahead of Natsu150 despite the description saying most Stress. **Cause:** the shared stress selector measures distance to100/200, not absolute Stress. **Changed:** description and generated reference now name the nearest Stress Check or flee among listeners. Six live-script scenarios and200 before/after battles per policy confirm unchanged mechanics. **Rule:** check target prose on both sides of the Stress Check threshold; the info panel must agree with the selector. Browser acceptance remains outstanding.

### 2026-12-01 · Pelt hound release

- **A replacement action still belongs to this turn.** With Thrash queued and Goku down, Put On occurred on 3/7 and was missed on 4/8 because execution had already incremented the counter. Pelt now replaces stale Thrash with an explicit current count and previews the replacement without RNG. Do not replan valid actions merely because the hold clears: that changes stored targets and random outcomes. Final 200-run advisor/attack/random summaries match baseline; 54 boundary states pass. Browser acceptance pending. Test invalidated plans around cadence boundaries as well as normal turns.

### 2026-11-30 · Abbot reopening counter

The pre-phase hook skipped the crossing action, delaying a sealed coffin revival from the second phase-two action to the third. Read the HP-derived phase for this counter only; preserve lifecycle order. Eighteen boundary/coffin cases pass. Helper wins 96.5% →91%, winning commands 46.49 →56.83. Baseline refreshed; balance and browser acceptance pending. Test counters on the crossing action as well as within an established phase.

### 2026-11-29 · Abbot phase-entry warning

At half health, stored Chant may become Prayer Staff during the phase gate. Disclose the pending choice without consuming its random roll, so Counter-Melody is an informed choice. Eighteen boundary/coffin cases and real Sound cancellation pass; 600 before/after battles have identical summaries. Also inspect pre-gate counters: the Abbot's separate reopening delay is queued, not changed here. Browser acceptance remains pending.

### 2026-11-28 · Mirens phase-entry preview

At two copies, the preview read the old phase and advertised Spear before execution forced Jump. Use the current phase predicate in both preview hooks; retain airborne Land precedence. Forty combinations pass, and 600 before/after simulated battles have identical summaries. For deterministic phase changes, preview current conditions without mutating the stored combat phase. Browser acceptance remains pending.

### 2026-11-27 · Face Thief target replacement

A phase gate can invalidate the target even when the skill name stays the same. At half health, Stare advertised Natsu but took Kiri's eyes. Preview the deterministic target rule without rolling a replacement; disclose random selection when Kiri is unavailable. Thirty boundary/availability cases pass; all600 seeded before/after outcomes match. Never consume RNG to improve a preview. Browser acceptance remains pending.

### 2026-11-26 · The Whisperer transition hiding count

At 950/1900 HP, the phase-entry action still stood behind one ally because `onTurn` ran before the stored phase changed. Select the one/two target count from `phaseOf(e)` at current HP; preserve the lifecycle, probabilities and Swap exposure. Twelve HP/availability cases and combined PR53 regressions pass. Advisor wins 95.5% → 99.5%; attack/random timeouts remain 93%/87% after the isolated fix. For hooks before a phase gate, test the crossing turn itself, not only already-entered phases. This follows FFX's readable state/counterplay principle: the half-health escalation must match the rule the player learned. Browser and balance acceptance remain pending.

### 2026-11-25 · Taste healing before phase entry

A pending phase can disappear when start-of-turn healing crosses half HP. Preview the state at the actual phase gate without consuming RNG or mutating battle data. Taste now discloses the replan after projecting Sleeper healing; execution and all seeded summaries remain unchanged (100 per policy). Browser rendering remains unverified because the Chromium executable is missing.

### 2026-11-24 · Whisperer cadence

Free phase entry used next-turn count after incrementing the current count, replacing turn-2 Whisper with Read Aloud. Whisperer now opts into current-turn phase planning. Since her rules are deterministic and phase-independent, fixing execution also restores the existing preview; no extra warning is needed. Test all modulo residues and actual Swap exposure. Helper wins rose 95.5% to 99.5% and Afflicted fell 0.565 to 0.140 in 200 seeded runs; retain these tuning limitations for review. Browser play remains outstanding.

### 2026-11-23 · Engine phase-entry cadence

A free phase transition replanned after `e.count++` using `count+1`, so turn 2 borrowed turn 3 Resonance. Engine now opts into current-turn phase planning; other scripts retain their existing behavior. Test transitions at every modulo residue, not just a fight's usual transition turn. Keep the PR44 phase-warning support so a stored Stomp does not promise a target before the new phase roll. In 200 seeded runs per policy, Helper wins remained 100%, Attack 1.5% → 2%; Helper end Stress rose 8.70 → 23.42 and Lost Turns 0.355 → 1.055. Correct cadence can change balance without changing stats. Browser play remains outstanding.

### 2026-11-22 · Congregation split previews

The free split can replace Verdict with Murmur. Spawned full-HP Faces start p2 but resolve p1 next turn, which also replans. Warn about both transitions without implying another split. Preview calls must not roll RNG or mutate the fight. Split/stare tests pass and 300 before/after simulations match. Browser layout remains pending.

### 2026-11-21 · Engine phase previews

A stored single-target Stomp can become party-wide Trample at the free half-HP phase entry. Warn of the replan rather than rolling early. Tests cover thresholds, current execution-time cadence, sleep and Delay/Break. No combat numbers changed; 300 before/after simulations match. Browser layout remains pending.

### 2026-11-20 · Ruri copy-loss previews

A stored Jealousy survived the crowd truce until execution replaced it with a party attack. Preview the remaining Charm/Slap alternatives without rolling early. Last-copy Spite can also replace an already party-directed plan. Threshold tests must cover both five/eight-copy truces and the two-to-one transition; preserve solo encounters. No probabilities or combat values changed.

### 2026-11-19 · Orlen's half-HP warning (B012)

- **Seen:** at 1775/3550 HP, stored Sermon showed Kiri as its target, then the free phase entry replanned into Crozier. **Changed:** the turn-order label and card now warn of the pending phase change, without rolling a replacement early. Custom preview hooks can return `null` to retain ordinary target text. No stats, probabilities, timing or phase effects changed. Live-script boundary/counterplay tests pass; 100 advisor, 100 attack and 100 random simulations match their before summaries. Browser layout remains unverified because Chromium cannot launch. **Rule:** when retaining an existing execution-time replan, disclose that uncertainty before the party acts; a preview must not consume RNG or mutate the fight.

### 2026-11-18 · Tongue swallow warning

- **Preview deterministic turn-start changes without rolling another plan.** The last captive expired before the holding rule was checked, so Savour could display while Grab executed. Project Swallow then Grab only when all held deadlines expire next turn. Keep the stored plan, RNG and late targets untouched; test staggered captives and rescue before the deadline. The new preview leaves 300 seeded battle results unchanged.

### 2026-11-17 · The Well-Rested lore

- **Check prose against the active reveal.** The viewer called the original tired and said a copy slept for him; chapter seven and `SCRIPTS.rested.onPartyAct` instead reveal an original that stays awake among sleeping copies. Describe the repeated rests, crowd and observable Lullaby reveal. Keep the two-body rig's lag timings in a source comment, and record its visual limitations separately. Correcting lore does not certify the art or animation.

### 2026-11-16 · Tide-Widow pacing draft

- **An HP cut can erase the lesson before it fixes the slog.** Fresh 300-run Helper results: 3200 HP gave 83.63 commands and 1.64 Afflicted; HP-only 2300 gave 59.17 and 0.16. Testing stronger phase-two Lullaby separately restored some pressure. The review candidate uses 2225 HP and +28 phase-two Stress (phase 1 remains +14): 59.76 commands, 0.62 Afflicted, 100% Helper wins. Attack-only is 27%, above the 25% target; browser play is blocked. Keep it a draft. Preserve those failed trials and the faster viable no-Natsu route in the review. Check multiple policies before accepting a shorter fight, and do not call near-target simulation numbers playtest approval.

### 2026-10-25 · Shared final-boss body

- **Seen:** three separately staged sprites made the final encounter read as a normal enemy group. One connected body with numbered regions gives it scale while preserving the tactical targets.
- **Changed:** presentation only: `ENCOUNTERS.final.body` selects a shared canvas and three target regions. Combatant IDs, HP, stats, skill scripts, turn order, statuses and parent/regrowth rules are unchanged. Browser checks exercised separate damage, status state, Tongue defeat, three parent turns of regrowth and parent collapse.
- **Rule:** a rendered body is not a combatant. Map regions to existing combatant IDs; keep intentions and status panels per target. The current Hellstar death rule collapses the Tongue but leaves a living Ainsel active, so keep his region selectable. Do not silently change this rule while changing the artwork.

### 2026-10-25 · Building the ten Disc 2 chapter bosses

- **"Same round" needs a wide round.** *Seen:* the Hundred Listeners at 25%: coffins reopened before a second ally could seal them. *Cause:* the Abbot's turn came about one party action after the knock. *Changed:* Abbot Speed 9 → 7 and Rank 4 actions, Listeners Speed 11 → 9. → 97%. The Tongue's three tastes had the same problem inside its 3-turn countdown: Speed 11 → 9, Rank 4 Lick and Savour, 65% → 89%. *Rule:* for any "in the same round" or "within N of its turns" mechanic, check that two to three party actions fit in the window at the real Speeds.
- **The Helper's generic rules misfire on new shapes.** Kuro's Darkga fired every turn because four 1-HP Sleepers counted as foes, and she paid HP for the MP (Taste 13%). The default focus picked 1-HP Sleepers and coffined Listeners as "the weakest". Ren's Delay Shot advice picked an untargetable foe and crashed. A Silenced ally was told to use a skill. *Changed:* `notFocus` for foes that aren't real targets, encounter advice for Kuro in the Taste, reachable-only targets for Ren, and `advise` falls back to Attack when Silenced. *Rule:* after adding a foe that isn't a normal body (turnless, untargetable, unkillable), read one Helper trace before trusting the numbers.
- **The intended answer must be the fastest route.** The Face Thief without Tetsugi (Hisui instead) won faster than with him (42 commands against 52), because a boss with no damage of her own is a pure race. *Changed:* HP 2300 → 2800. → Tetsugi route 88%; without him 45%. *Rule:* a boss whose threat is attrition (stat loss, theft) needs enough HP that the attrition happens.
- **Danger is a Stress dial.** *Seen:* the Taste of Ostrel at 13%, with 2364 Stress from Lost Turns across six traces. *Cause:* starting Danger 40 plus Lullabies and songs. *Changed:* Disc 2 fights start at Danger 20–25. *Rule:* start a fight under 30 Danger unless Lost Turns are its mechanic; the fight raises it on its own.
- **A per-hit cost can punish the intended answer.** The doc's "+10 Stress per villager woken" made Darkga, the answer, cost Kuro 40 Stress a cast. *Changed:* once per action. *Rule:* when a fight's answer is an area action, check what per-hit rules charge for it.

### 2026-10-25 · Building the eleven Disc 1 chapter bosses

- **Lake Hen.** *Seen:* 55% `advisor`, 212 commands. *Cause:* Miren's Jump (80 ticks) usually landed right before her next turn, so the window after the splash was empty. *Changed:* Speed 9 → 7, Peck and Come Up for Air Rank 3 → 4, which leaves about two party actions after a splash. → 100%, about 50 commands. *Rule:* a "window until its next turn" needs the boss slower than the action that opens it, or the window is luck. Lay it out in the CTB planner first.
- **Forty Years.** *Seen:* the fallback (break the Hull, 2600 HP) took 46 commands; the intended Ren route took 89. *Cause:* the Helper fired Delay Shot when the striker couldn't act before the Helmsman's next turn, wasting the window and paying the tilt's Stress. *Changed:* the Helper fires only when the striker still acts first after the tilt. Hull 2600 → 5000 HP and DEF 14 → 22, Helmsman 1500 → 800. *Rule:* measure the fallback route as well as the intended one; it must be slower.
- **Rewound Wolf.** *Seen:* `attack` won 63%. *Cause:* once the wolf falls, the dead slot is the only target, so mashing Attack pins it automatically. *Changed:* the dead slot's turn comes forward to within 1 slot when the wolf falls, so the pin has to be placed *before* the kill. Revive 50% → 75% HP, +15% → +20% ATK, wolf HP 800 → 950. → `attack` 20%. *Rule:* if the answer is "hit the only thing you can hit", it isn't a puzzle. Put the decision before the moment it's needed.
- **Lamp Hollow without Kuro: 7%.** *Cause:* Relight brought back every Wick at once, and the Helper killed the lowest Wick each time, feeding the relight loop. *Changed:* Relight brings back one Wick and halves the relighting Wick (a flame shared). The Helper without Kuro brings every Wick within one hit, then kills them in a burst. → 45%, 136 commands. *Rule:* a fallback that needs perfect sequencing is a hard-lock in practice; give the rule a cost that erodes over repeats.
- **The Well-Rested.** *Seen:* when resting stopped once the original was found, the no-Kiri route got faster than the Kiri route. *Changed:* every awake sleeper rests the original +1.5% per turn, always, so Lullaby's sleep is worth the turn. *Rule:* check that the intended answer stays the faster one after every fallback tweak.
- **The Grey Hound.** *Seen:* win rate swings from 100% to 69% as its Speed goes from 12 to 14, and Goku's starting Stress decides whether the fight even starts. *Changed:* Speed 13, starting Stress 60, Danger 20 (no early Lost Turns, which add Stress to the guest). A Defending target halves the Stress its bites give Goku: the doc's "hold it back" made literal, and the fallback without Natsu. *Rule:* a guest's Stress is a resource the party can't directly spend; tune its start and gain before anything else.
- **Afflicted.** *Seen:* the Helper Soothes so well that most of these fights average under 0.5 Afflicted. *Changed:* each fight's own horror beat now costs Stress: seeing the Hen surface +10, the Pelt's sleeve +8 and Put On +15, your own copied move +10, Snore +10. *Rule:* attach Stress to the image the fight is about, not to a generic hit.

### 2026-10-25 · Baseline survey of all 16 encounters

- **Seen:** under the `no-role` policy, seven of twelve role tests (Kiri, Natsu, Goku, Hisui, Kuro, Kugai, Shio) are still won at least 93% of the time. Only Sayo's test truly needs its role (1%); Tetsugi's, Ren's and Miren's are partway (56–67%). Kuro's test teaches only by speed: it takes 33 commands without Darkga instead of 12.
- **Cause:** the tests punish *slowness* rather than the absence of the role, and the rest of the default party (usually Natsu) covers the gap. The Helper also plays very well: it wins 89–100% of every fight, so the `advisor` column alone hides difficulty problems.
- **Rule:** when building a role test, check `no-role` against the target band (≤ 50%), and pick a default party that doesn't already contain an answer to the test's threat.
- **Not yet changed.** The tuning is listed as open work in `docs/implementation-status.md`.
