# Bestiary Rig Viewer

Previews the 22 bestiary creatures as bone rigs on their sprite sheets, with arena backdrops, animation clips, a skeleton overlay and the rig authoring panel.

## Opening it

Open [`index.html`](index.html) in a browser, or pick it from the [developer tool launcher](../index.html). There is no build step and no server is needed.

## Assets

The `<creature>.webp` sprite sheets and `bg_*.webp` arena backdrops in this folder are the game's master creature art. The battle prototype ([`../../index.html`](../../index.html)) loads the same files from here, so there is one copy of each sheet. The viewer loads them by relative path, so keep them in this folder.

The rig definitions (`RIGS`) live in this file and, for the creatures that fight in the prototype, again in the game's `index.html`. `tools/check.sh` compares the two for animation parity; when you change a battle creature's rest pose here, change it in the game too.

## Version history

Each creature has a numbered, dated version history in the `HISTORY` table near the top of the script, shown in the viewer's **Version history** card with the current version beside its title. Version 1 is the creature as first committed on 25 October 2026; later entries were rebuilt from the repo's commits and the rig log below.

When you change a creature's bones, clips or lore, add an entry to its list with the next version number, the date (`YYYY-MM-DD`) and one line on what changed. `tools/check.sh` fails if a creature has no history, a version number is skipped or a date runs backwards.

## Rig log

The `RIG LOG` comment just before `</body>` records past rig fixes and the current `RIG AUDIT`: one line per creature saying whether its art and rig match the assembled reference and whether it is rig-ready. Add a line there for each rig change.

## History

The viewer was first kept as a claude.ai artifact, "Bestiary Rig Viewer", which a scheduled polish pass edited between 16 and 18 December 2026. Those edits (the rig audit, rest-pose fixes and four Hit clips) were merged into this copy. The artifact is the earlier live copy; this folder is the one to change from now on.
