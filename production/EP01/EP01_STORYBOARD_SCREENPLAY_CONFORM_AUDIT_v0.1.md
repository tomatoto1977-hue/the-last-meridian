# EP01 v0.3 — Storyboard-to-Screenplay Conform Audit v0.1
Date: 2026-12-11 JST
Status: EDITORIAL HOLD — not a final master.

## Source basis
- Screenplay `docs/EPISODES/EP01_SCREENPLAY_v0.2.md`, v0.2.0, DRAFT / NOT PRODUCTION-LOCKED.
- Shotlist `production/shotlists/EP01_shotlist_v0.2.csv`, 72 rows, all DRAFT.
- Render inspected: `THE_LAST_MERIDIAN_EP01_PICTURE_INSERT_CANDIDATE_v0.3.mp4`, 1008.000s.
- 36 base shots sampled at 10s into each 28s shot; 12 insert boundaries sampled PRE/INSERT/POST.

## Critical finding
The v0.3 candidate is technically decodable but its picture coverage is not a screenplay conform. The base storyboard repeats a small set of motifs (clock wall, concourse, recorded figure, wrist gesture, mark, archive wafer) across 36 shots. Several sequences require distinct actions not depicted in the assembled pictures. Sequence labels do not establish story coverage.

## Insert assignment audit
| Sequence | Required screenplay beat | Current insert | Audit |
|---|---|---|---|
| SQ01 THE GAP | Seven clocks, crowd, missing minute, transit discontinuity | Grand clock hall | Partial; does not show all discontinuity evidence. |
| SQ02 THE RECORDS NAVIGATOR | Aria at records station, paper log, three source records | Three clocks | Mismatch; no records-station work. |
| SQ03 THREE INDEPENDENT CLOCKS | Compare transit, camera, power-grid records and database result | CCTV archive | Mismatch; only one source. |
| SQ04 THE CAMERA THAT REMEMBERED | Missing archive segment and cached thumbnail/witness | Recorded Aria in monitor | Partial; skips unavailable segment and thumbnail discovery. |
| SQ05 THE OTHER ARIA | Damaged clip resolves to Aria; wrist gesture revealed | Aria at console | Mismatch; no recorded-Aria reveal. |
| SQ06 THE TEST | Hash/signature/calibration/maintenance photo; room geometry matches | Mark close-up | Mismatch; no evidence validation. |
| SQ07 THE MARK | Three strokes crossed by a line, failed searches, untitled locked file | Corridor/lamp | Mismatch; no mark or search interface. |
| SQ08 THE WARNING | Isolated audio, unknown voice, offline copy | Wrist gesture | Mismatch; no audio isolation/warning visual. |
| SQ09 THE GESTURE | Two fingers on left wrist, three-one pulse, Aria notes clue | Sealed door | Mismatch; no gesture/pulse. |
| SQ10 THE UNVISITED RECORD | Metadata, location code, sealed inactive annex, subject Aria | Archive wafer/copy device | Mismatch; copy device belongs to SQ11. |
| SQ11 THE COPY | Central archive correction request, local wafer copy, sealed notes | Date-on-screen | Mismatch; future date belongs to SQ12. |
| SQ12 THE DATE | Private terminal, future date, RECORD STATUS: RETURNED | Grand hall | Mismatch; no private terminal/date/status. |

## Base 36-shot audit
The sampled 36-shot overview shows repeated motifs and coverage gaps. It is unsafe to reorder these shots into a final narrative solely from sampled frames: many do not contain the required screenplay actions, and the 72-row shotlist remains DRAFT. Do not invent events, UI values, dates, locations, or canon explanations to disguise missing coverage.

## Safe next production move
1. Keep v0.3 as a technical review candidate only; do not use sequence-start proportional insertion as the final edit map.
2. Build missing picture coverage from the 72 shot IDs, prioritizing SQ02 station work; SQ03 three-source comparison; SQ04 cached thumbnail discovery; SQ05 recorded Aria reveal; SQ06 evidence test; SQ07 mark/search; SQ08 isolated warning audio; SQ09 wrist gesture; SQ10 unvisited annex record; SQ11 local wafer copy; SQ12 future-date status.
3. Reuse existing assets only where they genuinely depict the beat. Mark unavailable coverage missing rather than relabel unrelated footage.
4. Rebuild using shot IDs and measured cut points; rerun full decode, black/freeze checks, and human story-continuity review.
5. Audio remains out of scope: no provisional narration. No EP02 material or unconfirmed settings may be introduced.

## Technical status from v0.3 QA
- 1008.000s (16:48), 1280x720, H.264 12fps, AAC stereo 48kHz.
- Full FFmpeg decode PASS; blackdetect >=0.5s: 0; freezedetect >=5s: 0.
- SHA-256: a52da19014993c8890ad270ea1906cfffe2a91d85f98fa24994f6eb689b8de75.
- Technical PASS is not editorial acceptance.
