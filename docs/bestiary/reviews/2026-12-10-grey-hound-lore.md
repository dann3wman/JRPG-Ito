# Grey Hound lore refinement: 2026-12-10

Source: `98dd195aeba2c73e7c2726251a20ee7966f413a1`, default `ccr-d8829a5a-ays4x1`. Newest queue: PR97 `36cb92fac1a3f0fb986b92b488709c09e74d042b` (25/53). PR94, PR91 and default contain older queues. All26 previous records are preserved; no Lamp implementation copied.

Branch: `bestiary/2026-12-10-grey-hound-lore`. Implementation commit: `056cd7b556141438c175af34fc58788e8aff682d`. Draft PR: https://github.com/dann3wman/JRPG-Ito/pull/100.

## Defect and fix

The entry showed “Each leg is two bones” and a hinged-jaw explanation to the reader, but did not identify Goku or the hound's betrayal. Replace technical exposition with established story and retain authoring information in a non-rendered comment.

New text: “The hound that saved the party on the bridge now turns on them at the Earth Crystal. A woman's face watches from above its rosary collar. Goku asks them to hold it back. She is still calling it home.”

Design Chapters4/12 establish rescue and reversal. The hound spec supplies Goku's request and call home. Existing sheet and prose supply face and collar. No new origin, victory outcome or explanation is added. The Grey Mother ending is withheld. The house principle of familiar comfort becoming threat guides the rewrite.

## Audit and reconciliation

[Fresh inventory](2026-12-10-inventory.json):45 enemies,37 encounters,22 rigs,88 clips,six battle mappings. All22 sheets decode. Reviewed current instructions, design, status, style, glossary, applicable boss/sprite guidance, hound spec, rig, clips, sheet and script. Across all five categories, existing visual/dependency blockers remain and prior delivered AI changes are not duplicated. B027 is the selected independent lore improvement; B005 rig integration remains blocked.

All open PR89-99 file lists were checked. PR97 has a separate Lamp lore change in the same viewer file; this branch changes only Grey Hound's lines. Other PRs are queue audits or party-animation work. Default source and unmerged task history are kept distinct.

## Validation

The real viewer loader returns the new prose; the existing renderer uses textContent. tools/check.sh passed with exit0:17 bestiary regressions, generated reference freshness,5368 sampled poses, authoring/parity checks and185 encounter smoke battles. Two existing Quick Song/Delay drift warnings and16 attachment notices remain. [Check output](2026-12-10-checks.txt). Final diff whitespace and prior-task equality checks pass. Generated reference is checked by its generator; balance is unchanged so no baseline rewrite is needed.

Local Chromium fails with `/usr/lib/chromium/chromium: not found`. No browser layout, normal/slow playback, art approval or battle integration claimed. Sheet identity was inspected, but no art or animation changed. Draft pending editorial/browser layout review. No merge or deployment.
