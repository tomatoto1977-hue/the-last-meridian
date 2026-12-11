# EP01 Picture-Only Finishing Package — Screen Graphics v0.1
Date: 2026-12-11 JST
Status: EDITORIAL MASTER SPEC / NOT YET APPLIED TO MP4

## Scope
This package resolves the authored text and graphic design decisions that can be completed without audio. It does not claim that the historical MP4 has been modified. The source MP4 bytes were unavailable in the current working session. Apply these graphics to the recovered latest picture master, preserving the existing cut unless a shot-level correction is required.

## Global graphic rules
- Use clean, controlled editor-generated typography. Never rely on AI-generated lettering inside images.
- No invented settlement/city names, station names, location codes, exact future date, symbol meaning, or identity for the unknown voice.
- UI is restrained, legible, and diegetic: neutral archival typography, consistent margins, no decorative sci-fi HUD clutter.
- Keep critical text inside a 10% title-safe margin; use high contrast and avoid placing text over faces or evidence.
- Use one typography system throughout: neutral sans serif for system UI; mono/typewriter face only for timecodes, IDs, and raw record values. Do not mix more than two families.
- Text should appear long enough to read at normal playback; proof at full-screen iPhone size.

## Q-001 — missing-minute overlay
Replace the invalid generated string `00:00:60 GAP DETECTED`.
Approved controlled overlay:
```
UNACCOUNTED INTERVAL
00:01:00
```
Use the two lines as a single graphic unit. Do not show 00:00:60. Do not imply a clock format beyond the explicitly approved one-minute interval.

## Q-002 — source labels
Replace illegible generated mixed-language labels with exactly:
- `RECORDS NAVIGATION STATION`
- `SOURCE A`
- `SOURCE B`
- `SOURCE C`
Do not add settlement names, platform names, district names, or technical identifiers not present in the screenplay.

## Approved on-screen text inventory
Use only where the picture edit calls for the relevant record/UI:
- `NO ANOMALY FOUND`
- `ARCHIVE SEGMENT UNAVAILABLE`
- `SESSION REVIEW REQUESTED`
- `ACCESS DENIED`
- `SUBJECT — VOSS, ARIA`
- `RECORD STATUS: RETURNED`
- `UNACCOUNTED INTERVAL`
- `00:01:00`
- `SOURCE A`, `SOURCE B`, `SOURCE C`
- `RECORDS NAVIGATION STATION`
- `TWO FINGERS / LEFT WRIST / THREE-ONE`
The last phrase is Aria's handwritten note, not a decoded system label. Preserve the unresolved clue.

## Sequence graphic treatment
| Sequence | Required controlled graphics | Restrictions |
|---|---|---|
| SQ01 THE GAP | Public clock faces; one-minute jump; UNACCOUNTED INTERVAL / 00:01:00 if the prior GAP DETECTED insert exists | Do not invent readable city names or destination data |
| SQ02 THE RECORDS NAVIGATOR | RECORDS NAVIGATION STATION; SOURCE A/B/C; three timestamps 21:14:08 and 21:15:09 | Keep the blank interval visible; do not add an unapproved timestamp |
| SQ03 THREE INDEPENDENT CLOCKS | NO ANOMALY FOUND; source integrity status only if already present in cut | No fake hash values or invented incident IDs |
| SQ04 THE CAMERA THAT REMEMBERED | ARCHIVE SEGMENT UNAVAILABLE | No generated pseudo-text on thumbnail |
| SQ05 THE OTHER ARIA | Camera timecode treatment only; no identity caption | Do not add labels explaining the double |
| SQ06 THE TEST | Printed still and current image; shift record only as screenplay describes | Do not fabricate badge IDs or staff names |
| SQ07 THE MARK | SESSION REVIEW REQUESTED; ACCESS DENIED; untitled file | Do not explain the mark or assign a name |
| SQ08 THE WARNING | No subtitle timing changes here; picture waveform/player UI may be simplified | Voice remains UNKNOWN; no speaker name |
| SQ09 THE GESTURE | Aria's handwritten note exactly as listed | Do not turn THREE-ONE into a decoded code |
| SQ10 THE UNVISITED RECORD | SUBJECT — VOSS, ARIA; corrupted location/date fragments remain unreadable except existing authored fragments | Do not invent a location code or date |
| SQ11 THE COPY | SESSION REVIEW REQUESTED; local copy confirmation only | No fake encryption algorithm, file size, or key |
| SQ12 THE DATE | One-day-in-future field; RECORD STATUS: RETURNED | The exact date remains unspecified; no invented calendar date |

## Picture-only continuity corrections
- Keep Aria's face, hair, clothing, left-hand behavior, and carried objects consistent across all shots. The current visual reference is not approved; treat mismatches as HOLD, not as new character design.
- Recorded Aria must read as the same person as Aria, not a similar-looking second actor or a reflection.
- The public clock wall, concourse pillars, floor repair seam, records station terminals, and archive UI must maintain spatial continuity.
- Do not introduce Elian physically in EP01.
- No train is required as an EP01 plot event; any transit element already present is background only and must not create a new story beat.
- The child and wheeled case in the historical SQ01 generated still are background extras only, not new recurring characters or plot devices.

## Editor application checklist
1. Recover the latest available 18:02 quality edit; verify its exact filename and streams before editing.
2. Duplicate the source project/export as a new revision. Never overwrite the historical source.
3. Find every generated text occurrence and replace only those that are illegible or violate Q-001/Q-002.
4. Compare all UI against the approved inventory above.
5. Review every title at full-screen iPhone size and at normal speed.
6. Export a picture-only revision with the original audio stream retained untouched only as a temporary technical carry-through, or mute/remove it only if the editor supports a clearly labeled picture-only review export. Do not describe this as the final sound mix.
7. Record export filename, duration, resolution, frame rate, codec, file size, SHA-256, and reviewer.
8. Reopen and play the export from start to end on iPhone. Inspect seek points at beginning, each sequence boundary, and end.

## Acceptance
- Q-001 and Q-002 can be marked resolved only after visual inspection of a new export.
- Other graphic text must match the screenplay and this inventory.
- No canon unknown has been filled in.
- A document or mockup does not close a media QA item.
