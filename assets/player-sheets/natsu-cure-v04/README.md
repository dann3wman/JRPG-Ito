# Natsu Cure v04: planted boot cleanup

Review date: 2026-12-04, America/New_York. Partial correction, draft, not a production pass.

## Source and rotation
Exactly one existing character animation sheet was reviewed: `../natsu-cure-v03/natsu.cure.v03.png`. The current default branch `ccr-d8829a5a-ays4x1` at `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91` already contains this eight-pose study. Its SHA-256 is `969be514f6825a6e36a927843f6fc9dc93f7ee9715acc4dd871afe4b0e26ca6b`. A fresh download of Library file `libfile_fde3_f-b1660d077ef48191a29a3a09dc9d0fcf_5857d73f1cec8191b4bdff001e4a3037` matches byte for byte. There is no source-authority conflict for this sheet.

The persistent rotation log version 31 contains 31 prior records. Natsu was last reviewed November 14, before Tetsugi November 16 and the more recent character reviews. Known boot-volume variation was explicitly left in v03. Current open PRs were checked through #80, including pending Miren #75, Kiri #78 and Kuro #72/#79. No open Natsu review duplicates this repair. Pending corrections were not copied over or overwritten. The older unnamed test study is not a named cast member and was not selected ahead of this known character defect.

Read current AGENTS.md, party-art and sprite-animation instructions, correction history, Natsu's cast specification, current source metadata and prior review. Natsu is the pale-haired healer in cream robes with human faces trapped in a spiked halo. Cure presses her hands together, then opens them toward the target while halo faces turn. The eight-pose study expands that cue; it is distinct from both the installed 54-frame atlas and separate 4.1-second choreography.

## Geometry, sequence and timing
384x192 RGBA, 4 columns by 2 rows, 96x96 cells, row-major order. Pivot (48,87), last sole row y=86. One Cure sequence, one-shot with last frame held. Diagnostic previews repeat. Existing v03 timing is retained without a new timing assumption.

| Frame | Pose | Duration ms |
| --- | --- | --- |
| 0 | idle | 400 |
| 1 | anticipation | 120 |
| 2 | prayer | 240 |
| 3 | charge | 100 |
| 4 | release | 140 |
| 5 | follow-through | 160 |
| 6 | recovery | 160 |
| 7 | settle | 300 |

Normal preview: 1620 ms. Half-speed inspection preview: 3240 ms. Frames 0 and 7 are identical; the combined 700 ms seam hold is deliberate diagnostic pacing. No frames added, reordered or retimed.

## Findings and actual repair
All eight before and after cells were inspected as enlarged stills, including close-ups of the lower legs and patch boundaries. The stationary casting poses vary the boot sole widths and highlight clusters despite retaining a planted stance. Both soles expand by one pixel in several exposures. This is sheet-art inconsistency, not an authored step or necessary anticipation.

Reuse only the original idle boot pixels in two half-open local boxes: (34,83)-(47,87) and (54,83)-(66,87), in frames 1 through 6. This changes 304 pixels: [0,53,42,52,46,57,54,0]. The two lower boot patches are now identical across the sequence. Pixels above the boxes, including upper boot transitions, leg/robe weight shifts, torso, hands, hair, facial features, halo and sparkles, are preserved. Idle and settle remain byte-identical. The earlier v02 registration and v03 halo-rim corrections remain intact. This is a precise pixel edit, not a generated redraw.

Anticipation, the longer prayer hold and the short charge-to-release pose change remain readable in the still sequence. Follow-through extends the hair and robe before recovery. Intentional spell particles, including the small recovery pixel, remain. No new blur, antialiasing, palette color, scaling or alpha fringe is introduced. Hair/head volumes and upper-boot contours still vary. There is no target here, so healing contact and impact synchronization cannot be evaluated. Motion arcs, spacing, perceived weight, follow-through rhythm and accidental temporal stutter are not approved from stills.

## Validation and limitations
Run `python3 assets/player-sheets/natsu-cure-v04/build.py` from the repository root. The editable script verifies the source hash, writes the PNG, reopens its delivered bytes, then derives metadata, the nearest-neighbor 4x sheet and all previews from that PNG. Assertions check exact unchanged regions, identical repaired boot patches, unchanged frame bounds, transparent cell padding, binary alpha, the same 24 opaque colors, identical endpoints, and every decoded GIF frame and delay. All pass. All eight final poses and the boot comparison were visually reinspected after the build; no additional patch-boundary defect was observed.

`tools/check.sh` passed, including animation checks, authoring checks and all-encounter battle smoke tests. Existing Quick Song/Delay drift warnings are already documented in docs/implementation-status.md. Unrelated creature-art attachment advisories remain. No gameplay code changed.

Live animation playback was NOT inspected in this run. The active environment has no native player API; prior attempts to reach the local review player in the cloud browser failed with connection refusal and URL-policy denial. That denied path was not retried or bypassed. Normal and slow GIFs were decoded and validated, which does not establish visual motion quality. No available reference video was replayed or used to certify rhythm. This localized contact-pixel repair does not require copying a reference pose, but full rhythm comparison remains pending.

Engine compatibility and full artistic cleanup remain incomplete. The standalone study was not installed over the engine's different atlas contract. The retained 24-color quantized shading and head/hair volume drift still need artistic review against the established FFVI/FFRK style. Keep the PR draft; no professional-animation pass, merge or auto-merge.

## Deliverables
Native PNG and matching JSON, 4x atlas, labeled stills, before/after normal and slow GIFs, final-only normal and slow GIFs, build.py and validation.json. Original v03 stays recoverable in its existing directory and git history without a redundant source copy. Library links are recorded in library-links.json and the persistent review record. Branch: `animation-review/2026-12-04-natsu-cure`; final publication SHA and PR URL are stored in the persistent rotation log.
