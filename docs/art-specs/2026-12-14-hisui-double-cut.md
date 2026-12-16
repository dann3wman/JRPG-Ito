# Hisui Double Cut v01 implementation brief

## Purpose and selection

Double Cut is Hisui's established zero-MP core skill, defined as two light hits with Delay 2. It had no built package or open animation PR on the 2026-12-14 default branch. Blood Strike and Water already exist, so Double Cut fills a useful basic-action gap without repeating Spiral Cut, Cure, or an existing Hisui sequence.

Exactly one new action is in scope: preparation, forward burst, two opposite blade contacts, target recoil on both contacts, crossed residue, return, and terminal cleanup. Combat balance and the canonical damage calculation are unchanged.

## Sources and continuity

- Identity: current embedded Hisui portrait and battle sprite, plus `cast.json` and the design document.
- Reused context: `target-context.png` from the existing Blood Strike package. It is visibly labelled as a placeholder outside import art.
- New art: eight generated Hisui actor keys and eight generated crossing-slash keys.
- Continuity consulted: current Miren recovery and Natsu Halo Glance briefs, Library animation review rotation version 41, open Kuro Drain review PR 107, and all five supplied FFRK reference clips. No reference footage is committed.
- Timing influence: the movement clips support distinct travel and contact beats; the effect clips support buildup, apex, residue, and cleanup. No reference characters, colors, or exact timings are copied.

## Implemented geometry

- Native scene 384x216; preview 1536x864 at exact 4x nearest-neighbor for pixel layers.
- Actor atlas 384x192, 4x2, 96x96 cells, no gutters or margins, pivot 48,87.
- Effect atlas 512x256, 4x2, 128x128 cells, no gutters or margins, pivot 64,64.
- Origin top-left; facing left; baseline y180; actor home feet 280,180; target feet 104,180.
- Pixel layers use binary alpha and 24/16-color controlled palettes. Smooth trails and contact glows are separate 768x432 partial-alpha layers, linearly filtered, composited behind and above the native pixel layer.

## Timing and behavior

The action lasts 3600 ms and is one-shot. Actor exposures total 3600 ms. The effect starts at 700 ms and hides at 2020 ms. Contacts and damage cues occur at 860 and 1540 ms. Hisui returns home by 2800 ms and holds ready for 800 ms. Replay resets all state and cue history. Seeking changes visual state and disarms passed cues without dispatching gameplay events.

The complete copy-ready actor and effect prompts are preserved in `source/generation-prompts.txt`. The actual generated rasters, deterministic build, renderer, editable ORA files, atlases, controlled player, MP4/APNG/GIF, review sheet, timeline, and validation report are in the package.

## Status

- Reference available: yes.
- Specified: yes.
- Generated and built: yes.
- Exported: yes.
- Technically checked: yes, subject to final repository check.
- Artistically reviewed: yes, at normal and half speed on light and dark backgrounds. The padded terminal hold found during review was removed before publication.
- Artistically approved: no. This remains a standalone action study pending project-owner approval.
- Engine tested: no. This is a standalone import study.
