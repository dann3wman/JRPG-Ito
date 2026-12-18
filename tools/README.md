# Dev tools

Tools for building and checking game content. None needs a build step or a package install.

## Browser tools

Open the [developer tool launcher](index.html) to choose a tool, launch the battle prototype or browse the development reference. Each tool has a **Developer tools** link back to the launcher. You can also open any tool's `index.html` directly; no server is required.

| Tool | What it does |
| --- | --- |
| [`bestiary-rig-viewer/`](bestiary-rig-viewer/) | Previews the 22 bestiary creatures as bone rigs on their sprite sheets, with arena backdrops, animation clips, a skeleton overlay, and each creature's numbered, dated version history. |
| [`party-sprite-viewer/`](party-sprite-viewer/) | Plays and edits the party's sprite animations: a frame-by-frame timeline, frame library, timing, onion skin, guides, undo, and per-skill choreographies (Kiri's Spiral Cut, Natsu's Cure): movement, afterimages, effect layers that can stay on stage, damage and heal cues and a stage dim, played against a training dummy or an ally. It also shows the derived Stone, Vanish, Mini and hit-flash looks and the 12 state portraits. Export the edits and apply them with `party_art.py anims`. Open with `?who=<id>`. |
| [`ctb-planner/`](ctb-planner/) | Plans a fight's tempo: combatants with Speeds and cycles of Delays, pushes and pulls, Danger and Lost Turns, predicted with the battle's own turn-order rules. The URL holds the plan, so it can be linked from a boss spec. |

Each tool loads its assets by relative path, so keep the tool's files together in its folder.

## Command-line tools

Node 18 or later. They load `index.html` headlessly through [`lib/load-game.js`](lib/load-game.js), which runs the page's own scripts in a Node `vm` with a stub DOM, so they always test the real game code and never a copy of it.

| Tool | What it does |
| --- | --- |
| [`check.sh`](check.sh) | Runs the three checks below in CI order. `--full` adds a 100-run balance comparison. |
| [`data-check/check.js`](data-check/check.js) | **Integrity** (errors): every reference between ROSTER, SKILLS, FOES, SCRIPTS, ENCOUNTERS, the rigs and the CTB planner resolves; rule labels are unique; every phase has a fallback rule; every relative link in the repo's Markdown resolves. **Drift** (warnings): pinned numbers in the design doc against the code (Stress values, thresholds, skill Delays, roles, Limit Break names). |
| [`battle-sim/sim.js`](battle-sim/sim.js) | Plays the real battle loop hundreds of times per encounter under a policy (`advisor` = the in-game Helper, `no-role`, `attack`, `random`) and reports win rate, length, KOs, Stress Checks, flees and Lost Turns. `--baseline` shows each encounter's change from [`battle-sim/baseline.json`](battle-sim/baseline.json). |
| [`rig-data/history.js`](rig-data/history.js) | Keeps a copy of a creature's rig at its latest version in `bestiary-rig-viewer/history/`, so the viewer can show it later. Run it after adding a `HISTORY` entry: `node tools/rig-data/history.js <creature>`. |
| [`data-export/export.js`](data-export/export.js) | Generates [`docs/reference/game-data.md`](../docs/reference/game-data.md) from the code and the baseline. `--check` fails if it is stale. |
| [`animation-check/check.js`](animation-check/check.js) | Samples all rigs for loop/action continuity, valid pivots/transforms, timing and viewer/battle parity, and checks each creature's version history is numbered, dated in order and kept up to date, and that every kept version still builds and plays. Included in `check.sh`. |
| [`animation-check/browser.js`](animation-check/browser.js) | Chromium playback, reduced-motion, load-failure and throttled rendering checks. Requires Playwright; writes ignored review artifacts under `output/playwright/`. |
| [`animation-check/party-editor-browser.js`](animation-check/party-editor-browser.js) | Chromium check of the party animation editor: frame stepping, Spiral Cut's beats, layers and cues, step and cue edits, undo, export and delete rules. Requires Playwright. |

```sh
node tools/battle-sim/sim.js orlen -n 300                   # one encounter, the Helper playing
node tools/battle-sim/sim.js t_goku --policy no-role        # does Goku's test need Goku?
node tools/battle-sim/sim.js widow --party kiri,tetsugi,kugai
node tools/battle-sim/sim.js --baseline                     # what did my change do to every fight?
node tools/battle-sim/sim.js -n 200 --write-baseline        # accept the new numbers
```

## Skills

Creature animations and player/creature sprite sheets use the shared `sprite-animation` skill in [`.claude/skills/sprite-animation/`](../.claude/skills/sprite-animation/SKILL.md). It renders images directly in ChatGPT/OpenAI Codex and supplies copy-paste prompts in Claude. It holds the rig and clip reference, corrections log, image specification template, and scripts to slice and pack creature sheets (`sheet.py`) and snapshot clips (`snap.js`). New player source sheets live under `assets/player-sheets/` until separately packed and fitted.

Party sprite sheets and portraits follow a fixed standard set by the `party-art` Claude skill in [`.claude/skills/party-art/`](../.claude/skills/party-art/SKILL.md). Its `party_art.py` writes the ChatGPT requests and slices, installs and embeds the results. `party-sprite-viewer/manifest.js` is generated by it from `references/anims.json` and `references/skills.json`; don't edit it by hand.

Bosses and encounters are designed, built and tuned with the `boss-design` skill in [`.claude/skills/boss-design/`](../.claude/skills/boss-design/SKILL.md), which drives the [boss authoring guide](../docs/guides/boss-authoring.md) and these command-line tools.
