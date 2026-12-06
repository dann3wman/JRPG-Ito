# December 6 pending PR integration

Combines all 59 open PRs, #29 through #87, into the current default branch `ccr-d8829a5a-ays4x1`. User explicitly requested the merges, including draft work. [Original head manifest and preservation audit](2026-12-06-pending-prs.json).

## Conflict resolutions

- Retain all 34 animation review records, all 25 bestiary task records and every added action package. The newest bestiary snapshot is generation 22/revision 47; its historical publication fields describe the original audit. Current merge state is available on GitHub. Visual acceptance statuses remain unchanged.
- Combine nullable custom plan labels with the Tongue's projected-plan prefix. Keep all boss-specific phase-warning helpers and current-turn cadence hooks.
- Retain all 17 bestiary regression commands. Update the older Engine warning test to expect PR50's corrected three-turn Resonance cadence, preserving its other assertions.
- Combine Whisperer cadence and hiding-count fixes. Run 200 battles each with advisor, attack and random policies, seed 1; refresh only the Whisperer baseline and regenerate the reference. [Results](../bestiary/reviews/2026-12-06-whisperer-combined.json). Historical isolated measurements remain labelled in its spec.
- Combine additive logs and indexes, restore newest-first dated lessons, and preserve independent Engine and Listeners baseline changes.

## Validation

All 59 original PR heads had passing GitHub checks and no submitted reviews. Every source head is an ancestor of the integration history. Preservation audit: 1,052 independently owned files match their originating PR bytes exactly, including generated art and previews; only the documented Engine test differs. No missing review records, duplicate review IDs or unexpected file changes.

Repository checks ran on combined gameplay changes during integration. [Final combined check output](2026-12-06-checks.txt) covers data integrity, generated reference freshness, all 17 bestiary regression scripts, 22 rigs/88 clips/5,368 poses, authoring checks and every encounter's simulator smoke run. Existing Quick Song/Delay drift warnings and 16 attachment review notices remain. Git diff whitespace and conflict-marker scans pass.

## Remaining limitations

Draft art, incomplete playback reviews, browser layout checks and engine integration gaps retain their original status. No production or artistic approval is implied. The Whisperer and Tide-Widow balance limitations remain documented. Original PR histories and branches are preserved; no force push, branch deletion, reviewer requests or separate messages.
