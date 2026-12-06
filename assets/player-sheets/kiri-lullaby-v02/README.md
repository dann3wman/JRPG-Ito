# Kiri Haldane: Lullaby registration review, 2026-12-02

**Partial correction, not an artistic pass.** The three humming poses drift left despite a fixed stage anchor and no drawn step. Translate limit1 by +8px, limit2 by +12px and limit3 by +10px horizontally. Keep idle1 byte-identical, all visible pixels and colours, 96x96 cells, ordering, pivots, vertical positions and the 3200ms authored timing.

## Source and rotation

Exactly one character atlas selected: `assets/party-fx/kiri-lullaby-v01/actors.png` at default commit `b5d0e9f9ac45c21b2acf28784d75fd977d35eb91`, branch `ccr-d8829a5a-ays4x1`. SHA256 `23b0166a9ff584d1d4d3c2e8191c6b379526479668c9a65800d2507596c0eb04`.

Kiri was the least recently reviewed named character, last reviewed November13. This four-cel regular Lullaby package had no independent review entry. Read all current open review PR descriptions through77 and the version30 persistent rotation. Kuro72, Miren75 and other pending reviews remain separate and untouched. Newly created Kuro73/76 already retain72's correction; choosing them would repeat the most recent character. No matching review branch/PR existed for this run.

Downloaded `kiri.sheet.v02.png` from Library (`libfile_77e2101aeb808191a29c506409cb509e`), SHA256 `368c1829ae640e49723dc2e168c00f8d518af79fa50bd0fcf1e550c13147a270`. Its cells0,27,28,29 match all four actor cells exactly in decoded RGBA. Exact-title Lullaby/actors searches did not resolve a separate current Library package. This establishes crop parity with the saved character sheet, not a blanket claim that no newer source exists. Original source atlas and builder remain recoverable and unchanged in the repository.

Applicable AGENTS, sprite/party rules, correction log, cast identity, design rules, import metadata and prior Kiri review were read. This is regular stress-relief Lullaby, not the healing Limit Break. It reuses the existing humming drawings. Her scarf curl, hair, costume, sword and drawn spirals are retained.

## Geometry and timing

Native sheet384x96, four96x96 cells, no gutters, pivot48,88. One sequence, seven exposures:

| Frame | Interval ms | Duration ms |
| --- | --- | --- |
| idle1 | 0–320 | 320 |
| limit1 | 320–720 | 400 |
| limit2 | 720–1520 | 800 |
| limit3 | 1520–2320 | 800 |
| limit2 | 2320–2560 | 240 |
| limit1 | 2560–2800 | 240 |
| idle1 | 2800–3200 | 400 |

Timing comes directly from source timeline.json; no assumption or retiming. This action plays once and holds idle1. APNG diagnostics repeat for inspection, with6400ms half-speed cycles. The800ms humming holds support the intended sustained, unsettling connection, so no blanket in-betweens were added.

## Findings and actual correction

All four original and corrected poses were inspected enlarged, including foot crops and every exposure's frame mapping. Before correction, bottom boot-span centres are48.5,40,36.5,38.5px (idle blade excluded). After correction they are48.5,48,48.5,48.5px. The maximum displacement from the idle centre drops from12px to0.5px. Sole row87 stays fixed, leaving8px bottom padding. This addresses accidental lateral registration, not intentional torso/head posing.

The relaxed idle transitions to a taller humming silhouette; the source does not draw a continuous sword-stowing or return action. Hand/forearm, boot contour, hair/head volume and shaded clusters vary across poses. Floating spirals are authored secondary motion, not stray pixels, and remain intact. Recovery reuses the humming keys in reverse. The final idle equals the initial idle, but continuous seam quality has not been observed. This non-contact support action has no weapon impact to certify.

The source has5994 opaque colours and baked shaded/antialiased clusters. Integer translation introduces no blur, filtering, new colours, scaling or redrawing, but does not turn this source into strict20-colour FFVI production art. A broader drawing pass is still required for the requested professional animation quality.

## Evidence and validation

- [Corrected native sheet](kiri-lullaby.v02.png), [frame order/timing/import metadata](timing.v02.json), [exact4x atlas](kiri-lullaby.v02.4x.png), [labelled before/after frames](registration-review.4x.png).
- Before: [normal](before.normal.apng), [half speed](before.slow.apng). After: [normal](after.normal.apng), [half speed](after.slow.apng).
- [Portable player](playback.html) compares the atlases on one clock, with replay/pause and1x/0.5x controls. Download and open locally. Previews are actor-only; they do not certify full stage/effect contact.
- [Editable deterministic processor](build.py) reuses the original PNG source. Run `python3 assets/player-sheets/kiri-lullaby-v02/build.py`. There is no existing layered actor source for this package, so none is falsely invented.
- [Validation](validation.json): reload delivered PNG; preserve all6747 visible pixels,5994 colours and binary alpha; idle unchanged; no clipping; minimum8px padding; exact nearest4x; every decoded APNG pixel and delay matches the final sheet/track. Totals3200/6400ms.
- `tools/check.sh` passed with0 errors, the existing Quick Song/Delay warnings and unrelated creature-attachment advisories. Those existing drift decisions are already documented in implementation-status. Full output: [repository check](repository-check.txt).

Reference `20150123_0qY82e8qugk.mp4` was inspected as eight samples at12–15.5s. The stable actor positions under a sustained support effect support retaining the holds. This was not continuous reference playback or a source timing measurement.

**Playback blocker:** a fresh local HTTP player was served, but the cloud browser returned `ERR_CONNECTION_REFUSED`. Its failed-page observation was then denied by URL policy. No bypass was attempted. Native computer APIs are disabled. Neither before nor after was visually inspected in live playback, and simulated/export checks are not a substitute.

**Remaining integration work:** the original action's thread root is bound to unshifted pose positions. Reattach it per corrected pose before using this sheet in that full action; the offsets are explicit in timing.v02.json. This PR supplies a standalone actor correction, does not overwrite the existing action/player, and is not an engine installation or a54-frame importer replacement. Live playback, broader artistic cleanup, effect attachment and engine compatibility remain incomplete. Keep this PR draft; no merge or auto-merge.

## Saved deliverables

- [README.md](https://chatgpt.com/library?file_id=libfile_fde3_f-9a6e2b37e2e081919c1b04efa86b6807_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [after.normal.apng](https://chatgpt.com/library?file_id=libfile_fde3_f-ac1df89fc2dc8191bb5b7a1ac1b256f9_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [after.slow.apng](https://chatgpt.com/library?file_id=libfile_fde3_f-5fbc7d8f97888191b5ce85f67c33431d_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [before.normal.apng](https://chatgpt.com/library?file_id=libfile_fde3_f-25ec957d9d0081919ddd63887a7eb6b1_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [before.slow.apng](https://chatgpt.com/library?file_id=libfile_fde3_f-8ee7bd549ba481919151d8c29e210908_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [build.py](https://chatgpt.com/library?file_id=libfile_fde3_f-6704f99a13d081919fa324ea8d033c12_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [kiri-lullaby.v02.4x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-6e7df6ca44dc81919019e358a02ef653_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [kiri-lullaby.v02.png](https://chatgpt.com/library?file_id=libfile_fde3_f-0d4875f6c06c819187ed2ac136e97357_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [playback.html](https://chatgpt.com/library?file_id=libfile_fde3_f-262f51bd657c8191bec9994765354472_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [registration-review.4x.png](https://chatgpt.com/library?file_id=libfile_fde3_f-1a8e7c2d9bf4819186cad698ecc3385c_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [repository-check.txt](https://chatgpt.com/library?file_id=libfile_fde3_f-654f083297c88191b8aaeeadf3e11825_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [timing.v02.json](https://chatgpt.com/library?file_id=libfile_fde3_f-57c476f856d48191a776d6c3975dd24d_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)
- [validation.json](https://chatgpt.com/library?file_id=libfile_fde3_f-27ee805ed2f0819184a7c2c0b0267abd_5857d73f1cec8191b4bdff001e4a3037&account_id=personal)

Persistent rotation keeps the complete30-entry prior history; the repository rotation preserves its existing history and appends this review without copying unrelated pending changes.
