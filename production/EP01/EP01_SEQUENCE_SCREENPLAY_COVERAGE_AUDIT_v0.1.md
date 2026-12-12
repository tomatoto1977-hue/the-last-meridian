# EP01 — Sequence-by-sequence screenplay coverage audit v0.1
Date: 2026-12-12 JST
Status: DOCUMENT REVIEW COMPLETE / VISUAL CONFORM NOT VERIFIED / NOT EDIT-LOCKED

## Scope and method
- Canonical screenplay: `docs/EPISODES/EP01_SCREENPLAY_v0.2.md` (v0.2.0, DRAFT / NOT PRODUCTION-LOCKED).
- Shot tracker: `production/EP01/EP01_74SHOT_COVERAGE_REVIEW_TRACKER_v0.5.csv` (74 shot rows; all DRAFT / creator review).
- Sequence storyboard/animatic records: SQ01 v0.7 QA + SQ01 coverage check v0.1; SQ02–SQ12 individual storyboard/animatic records.
- This audit compares written screenplay beats with written storyboard/animatic descriptions and shot-tracker intent. It does NOT inspect the missing MP4/ZIP binaries and is not a frame-by-frame visual review.

## Sequence results
| Sequence | Required beats compared with storyboard record | Textual result | Visual result |
|---|---|---|---|
| SQ01 THE GAP | Seven synchronized clocks/crowd; sound loss with crowd continuing; one-minute discontinuity; transit display and child's case; minute hand trembles; public information screen self-corrects; reversed tick | MATCH 6/6 per prior SQ01 audit v0.1 | NOT VERIFIED — v0.7 binary unavailable |
| SQ02 THE RECORDS NAVIGATOR | Aria alone at station; paper log/time records; three independent sources; common jump 21:14:08→21:15:09; handwritten timestamps and blank line | MATCH at sequence-record level; six IDs retained | NOT VERIFIED — binary unavailable |
| SQ03 THREE INDEPENDENT CLOCKS | Integrity signatures; raw references and backup index; three-source common gap; NO ANOMALY FOUND; manual result appears then vanishes; paper identifiers persist | MATCH at sequence-record level; six IDs retained | NOT VERIFIED — binary unavailable |
| SQ04 THE CAMERA THAT REMEMBERED | Archive gap; unavailable raw segment; secondary mirror gap; cached thumbnail sliver; block breakup; valid signature with inconsistent timecode | MATCH at sequence-record level; six IDs retained | NOT VERIFIED — binary unavailable |
| SQ05 THE OTHER ARIA | Damaged sequence; empty concourse/frozen clock; figure enters and turns; reveal as Aria; direct look; two-finger wrist gesture | MATCH at sequence-record level; seven IDs retained | NOT VERIFIED — binary unavailable |
| SQ06 THE TEST | Hash/signature/calibration; geometry compared to maintenance photo; print/current photo comparison; two independent shift records place badge at station; evidence does not prove identity | MATCH at sequence-record level; six IDs retained | NOT VERIFIED — binary unavailable |
| SQ07 THE MARK | Three short strokes crossed by narrow line; failed public/maintenance searches; untitled locked file; empty date; access denied; session review notice | MATCH at sequence-record level; six IDs retained | NOT VERIFIED — binary unavailable |
| SQ08 THE WARNING | Isolated faint audio; static/pulse/breath; warning dialogue; speaker remains unidentified; fragment copied offline; no reply | MATCH at sequence-record level; six IDs retained | NOT VERIFIED — storyboard waveform/dialogue are placeholders; no audio embedded |
| SQ09 THE GESTURE | Recorded hand before/gesture/after; Aria mirrors then stops; three-short/one-long pulse; written clue; relationship unresolved | MATCH at sequence-record level; six IDs retained | NOT VERIFIED — binary unavailable |
| SQ10 THE UNVISITED RECORD | Metadata-only inspection; partial external identity reference; corrupted destination; no prior visit; sealed inactive annex; subject VOSS, ARIA | MATCH at sequence-record level; six IDs retained | NOT VERIFIED — binary unavailable |
| SQ11 THE COPY | Central correction request; compare original evidence; encrypted removable wafer copy; preserve originals; seal notes; session review notice; leave with wafer | MATCH at sequence-record level; six IDs retained | NOT VERIFIED — binary unavailable |
| SQ12 THE DATE | Private terminal; incomplete identity record; one-day-future date without concrete invented value; two clocks agree; recorded Aria silent; RECORD STATUS: RETURNED; final tick | MATCH at sequence-record level; six IDs retained in storyboard record | NOT VERIFIED — binary unavailable |

## Aggregate result
- Written sequence records available: 12/12.
- SQ01 detailed shot-level screenplay mapping: 6/6 MATCH (from `EP01_SQ01_SCREENPLAY_COVERAGE_CHECK_v0.1.md`).
- SQ02–SQ12: sequence-level beat coverage is documented in their storyboard/animatic records; this is not a full individual-shot screenplay mapping.
- Tracker: 74 rows, all DRAFT / creator review. Presence of a storyboard/animatic record does not promote a shot to approved.
- Prior v0.3 conform audit identified material picture mismatches in the assembled v0.3 candidate. This document does not supersede that finding and does not certify v0.7 as a conforming final cut.

## Binary recovery / technical gate
- The latest repository tree contains written production records and hashes, but no recovered v0.7 MP4 or Review ZIP binary.
- Hashes and FFprobe/decode results written in production records are historical claims until the corresponding exact binary is recovered and independently rechecked.
- Therefore: full decode, black/freeze scan, frame sampling, visual continuity, screen text, Aria likeness, and iPhone playback remain NOT VERIFIED in this session.

## Editorial and release gates still open
1. Recover exact v0.7 MP4/Review ZIP from an existing durable store; verify SHA-256 against the recorded manifest.
2. Run fresh ffprobe and full decode; sample every shot and inspect all 74 tracker rows against actual frames.
3. Resolve any genuine conform gaps by shot ID; do not reuse unrelated motif footage to fill a beat.
4. Verify Aria/station continuity and all asset provenance/usage rights.
5. Integrate only approved JP Narrator Studio stems after that system's acceptance; no substitute voice.
6. Complete Japanese subtitle timing from approved audio, music/SFX mix with deliberate silence, export QA and full iPhone playback.
7. Obtain creator approval before picture lock or release.

## Canon protections
- Do not reinterpret the wrist gesture or three-one pulse.
- Keep UNKNOWN VOICE unidentified.
- Do not invent the future date, location, settlement name, or explanatory mechanism.
- Preserve the v0.7 SQ01-SH006 public-information-screen correction; do not revert to the obsolete clock-only interpretation.
- EP01 remains NOT COMPLETE / NOT RELEASE-READY until all gates above pass.
