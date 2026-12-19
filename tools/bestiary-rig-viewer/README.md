# Bestiary Rig Viewer

Previews the 22 bestiary creatures as bone rigs on their sprite sheets, with arena backdrops, animation clips, a skeleton overlay and the rig authoring panel.

## Opening it

Open [`index.html`](index.html) in a browser, or pick it from the [developer tool launcher](../index.html). There is no build step and no server is needed.

## Assets

The `<creature>.webp` sprite sheets and `bg_*.webp` arena backdrops in this folder are the game's master creature art. The battle prototype ([`../../index.html`](../../index.html)) loads the same files from here, so there is one copy of each sheet. The viewer loads them by relative path, so keep them in this folder.

The rig definitions (`RIGS`) live in this file and, for the creatures that fight in the prototype, again in the game's `index.html`. `tools/check.sh` compares the two for animation parity; when you change a battle creature's rest pose here, change it in the game too.

## Version history

Each creature has a numbered, dated version history in the `HISTORY` table near the top of the script, shown in the viewer's **Version history** card with the current version beside its title. Version 1 is each creature as first committed on 25 October 2026; later entries were rebuilt from the repo's commits and the rig log below.

Press a version number in the card to put that version on the stage, with its bones and clips as they were then. A banner shows which version is on the stage, with a button to go back to the current one. Editing is off while an older version is shown. Open `index.html?boss=whisperer&v=3` to link straight to one.

The rig for each version is kept in [`history/`](history/), one file per creature, loaded only when you ask for an older version. The Whisperer's v4 was never kept on its own, so it is listed but can't be shown.

When you change a creature's bones, clips or lore:

1. Add an entry to its `HISTORY` list with the next version number, the date (`YYYY-MM-DD`) and one line on what changed.
2. Run `node tools/rig-data/history.js <creature>` to keep a copy of the rig at that version.

`tools/check.sh` fails if a creature has no history, a version number is skipped, a date runs backwards, a kept version no longer builds and plays, or the rig has changed since its latest version was kept.

## Trimming a slice

A bone can carry `trim: { keep: [[x, y], ...], ink: [[[x1, y1], [x2, y2]], ...] }`, in the sprite's own pixels. The sprite is cut to the `keep` polygon, and an outline in the sheet's ink colour is redrawn along each `ink` segment. Use it to hide a slice's own cut edge at a joint, like the Whisperer's wrist and sleeve cuff. It is drawn by the viewer only.

## Rig log

The `RIG LOG` comment just before `</body>` records past rig fixes and the current `RIG AUDIT`: one line per creature saying whether its art and rig match the assembled reference and whether it is rig-ready. Add a line there for each rig change.

## History

The viewer was first kept as a claude.ai artifact, "Bestiary Rig Viewer", which a scheduled polish pass edited between 16 and 18 December 2026. Those edits (the rig audit, rest-pose fixes and four Hit clips) were merged into this copy. The artifact is the earlier live copy; this folder is the one to change from now on.
