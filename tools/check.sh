#!/usr/bin/env bash
# Every fast check, in the order CI runs them. Run before committing a change to index.html,
# the rig viewer, the design doc or the tools.
#
#   tools/check.sh           data check, reference freshness, a short simulator smoke run
#   tools/check.sh --full    also a 100-run simulation of every encounter, compared to the baseline
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== data check"
node tools/data-check/check.js --quiet

echo "== bestiary behaviour"
node tools/bestiary-check/tongue-rescue.js
node tools/bestiary-check/tongue-grab-count.js
node tools/bestiary-check/widow-pacing.js
node tools/bestiary-check/tongue-swallow.js
node tools/bestiary-check/orlen-phase.js
node tools/bestiary-check/ruri-jealousy.js
node tools/bestiary-check/engine-phase.js
node tools/bestiary-check/congregation-split.js
node tools/bestiary-check/engine-cadence.js
node tools/bestiary-check/whisperer-cadence.js
node tools/bestiary-check/taste-phase-warning.js
node tools/bestiary-check/whisperer-hiding.js
node tools/bestiary-check/facethief-warning.js
node tools/bestiary-check/mirens-preview.js
node tools/bestiary-check/abbot-warning.js
node tools/bestiary-check/abbot-reopening.js
node tools/bestiary-check/pelt-release.js

echo "== game data reference"
node tools/data-export/export.js --check

echo "== animation continuity and viewer/battle parity"
node tools/animation-check/check.js
node tools/animation-check/authoring.js
node tools/animation-check/hellstar.js

echo "== battle simulator smoke run (every encounter, 5 battles each)"
node tools/battle-sim/sim.js -n 5 --strict > /dev/null
echo "every encounter ran to a result"

if [[ "${1:-}" == "--full" ]]; then
  echo "== balance against baseline"
  node tools/battle-sim/sim.js -n 100 --baseline
fi
