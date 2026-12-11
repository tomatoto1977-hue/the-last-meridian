# EP01 Screenplay-to-Picture Conform Review v0.2

Date: 2026-12-11 JST
Status: PROVISIONAL CONFORM REVIEW — NOT EDITORIAL LOCK

## Correction
The earlier integration handoff v0.1 assumed twelve equal 84-second blocks. That assumption is withdrawn. The screenplay v0.2.0 contains unequal sequence targets. The 16:48 picture-only v0.2 does not match the screenplay's 17:00 target exactly.

## Verified inputs
- Screenplay: docs/EPISODES/EP01_SCREENPLAY_v0.2.md (branch feat/ep01-production-foundation; blob 3e03b860b5bb6311389b9af26fe34fad231f30f2)
- 72-shot coverage: production/shotlists/EP01_shotlist_v0.2.csv (blob 01373bde2e718e764c2d4d78e2d316857e81958e); rows remain DRAFT.
- Picture v0.2: 1008.000 sec (16:48), 1280x720, H.264 12fps, AAC.
- Screenplay target: 1020 sec (17:00), still development draft.

## Sequence target map

| Sequence | Target in | Target out | Target duration |
|---|---:|---:|---:|
| SQ01 THE GAP | 00:00 | 01:15 | 75s |
| SQ02 THE RECORDS NAVIGATOR | 01:15 | 02:40 | 85s |
| SQ03 THREE INDEPENDENT CLOCKS | 02:40 | 04:05 | 85s |
| SQ04 THE CAMERA THAT REMEMBERED | 04:05 | 05:30 | 85s |
| SQ05 THE OTHER ARIA | 05:30 | 07:00 | 90s |
| SQ06 THE TEST | 07:00 | 08:30 | 90s |
| SQ07 THE MARK | 08:30 | 10:00 | 90s |
| SQ08 THE WARNING | 10:00 | 11:30 | 90s |
| SQ09 THE GESTURE | 11:30 | 13:00 | 90s |
| SQ10 THE UNVISITED RECORD | 13:00 | 14:30 | 90s |
| SQ11 THE COPY | 14:30 | 16:00 | 90s |
| SQ12 THE DATE | 16:00 | 17:00 | 60s |

## Provisional conform method
Map screenplay target times proportionally onto the 1008-second picture: scale = 1008 / 1020 = 0.9882352941. Propose one 7-second labelled insert at each mapped sequence start; retain the original picture audio.

This is a mathematical review proposal, NOT verified editorial cut detection. Actual source frames near each mapped insert point were extracted into a contact sheet in the companion ZIP. Those stills do not prove story alignment. The earlier 84-second equal-block insertion proposal is superseded.

## Canon safety
- Elian is not physically seen in EP01; UNKNOWN VOICE remains unidentified.
- Aria and Recorded Aria are the same person; visual identity is not approved.
- Wrist gesture, mark, three-one pulse and future date remain unresolved.
- Do not invent settlement names, location codes, exact future date, or cosmological explanation.
- NAR-023 remains “It had left a trace.”
- No eSpeak narration; wait for approved JP Narrator Studio workflow.

## Remaining gates
1. Human editorial check of all 12 proposed cut points against moving picture and screenplay.
2. Adjust to real story cuts; do not lock the proportional map without review.
3. Render integrated picture in short chunks only after cut points are approved.
4. Full decode, black/freeze scan, audio continuity and duration checks.
5. Full iPhone playback and creative approval.
6. Narration/subtitle sync, final mix and rights/provenance review.

EP01 remains NOT COMPLETE / NOT RELEASE-READY.
