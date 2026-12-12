# EP01 74-shot tracker audit — 2026-12-12 JST

Status: INVENTORY RECONCILIATION COMPLETE / SHOT-LEVEL CREATIVE ACCEPTANCE NOT COMPLETE

## Source state
- Repository: `tomatoto1977-hue/the-last-meridian`
- Branch: `feat/ep01-production-foundation`
- Branch HEAD before this audit: `814f5e97266636e4bb1031833846e1d077d48d3e`
- Tracker: `production/EP01/EP01_74SHOT_COVERAGE_REVIEW_TRACKER_v0.5.csv`
- Tracker blob SHA: `76708e460b8c07abbb34d8e5e03074285b47e9ee`
- Screenplay: `docs/EPISODES/EP01_SCREENPLAY_v0.2.md`, blob `3e03b860b5bb6311389b9af26fe34fad231f30f2`
- Storyboard QA: `production/EP01/EP01_12SEQ_STORYBOARD_ANIMATIC_v0.7_QA.md`, blob `49b06786d494d85ca9005460b4a241f78335f649`

## Tracker readback
- 74 data rows and 74 unique shot IDs across 12 sequences.
- Distribution: SQ01 6; SQ02 6; SQ03 6; SQ04 6; SQ05 7; SQ06 6; SQ07 6; SQ08 6; SQ09 6; SQ10 6; SQ11 6; SQ12 7.
- All 74 rows remain DRAFT.
- All 74 rows have a concept-panel asset marker (YES).
- 55 rows are PANEL_PRESENT_REVIEW_REQUIRED.
- 19 rows are PANEL_PRESENT_CREATOR_APPROVAL_PENDING.

A panel marker means a storyboard/concept panel is recorded. It does NOT mean approved artwork, generated video footage, rights-cleared media, or creator-accepted coverage.

## Version reconciliation
- The older EP01 screenplay-to-picture conform review v0.2 refers to a 72-row v0.2 shotlist. It is historical/provisional and is not the current inventory count.
- The current v0.5 tracker has 74 unique shot IDs and includes the SQ12 status/ending coverage. Use v0.5 as the current shot inventory.
- The v0.7 storyboard QA reports a 17:00, 1280x720, H.264, 12fps silent animatic and full decode PASS. The MP4 binary was not present for independent re-decode at this checkpoint; these remain carried-forward QA claims, not fresh binary verification.
- The v0.7 asset is a silent storyboard animatic, not a finished cinematic episode.

## Acceptance boundary
No shot is promoted to PASS by this audit. Open gates:
1. Compare all 74 panels to screenplay v0.2.0 action, order, and continuity.
2. Review Aria / Recorded Aria identity, station geography, props, and shot-to-shot continuity; obtain creator approval.
3. Recover the actual EP01 v0.7 MP4 and approved reference media; recompute SHA-256, ffprobe, full decode, and representative frames.
4. Confirm provenance, generation source, and usage rights for every retained panel and media asset.
5. Connect only approved JP Narrator Studio stems; measure actual audio duration before timing Japanese subtitles.
6. Complete BGM/SFX and final mix while preserving intentional silence.
7. Perform full iPhone playback/seek and final creator sign-off.

## Next execution order
1. Use the 74-row v0.5 tracker as the only current EP01 shot inventory; do not restart the obsolete 72-row review.
2. Complete the 74-row screenplay-to-panel conformity review with explicit MATCH / PARTIAL / MISSING / HOLD evidence per shot.
3. Repair only evidenced mismatches and retain prior revisions.
4. Reconcile the reviewed panel set against the recovered v0.7 animatic before picture edits.
5. Keep EP01 NOT COMPLETE / NOT RELEASE-READY until all acceptance gates pass.

## Execution record
This is a new audit report only; no existing tracker or screenplay was modified. No merge, deployment, GitHub Actions run, paid generation, credential use, or publication was performed. Notion/Obsidian synchronization is not claimed.

## Binary inventory cross-check at audit commit
- Recursive Git tree at the audit commit: 197 entries; no MP4, MOV, M4V, WAV, MP3, M4A, PNG, JPG/JPEG, WEBP, or ZIP blobs found.
- The only matching media-adjacent file is the unsynchronized subtitle draft `production/subtitles/EP01_ja.unsynced.srt`; it is not a timed release subtitle.
- Therefore, the 74 tracker YES markers do not correspond to recoverable image binaries in this branch. Treat them as tracker-level panel records/claims until the actual panel files are located and matched.
- The historical v0.7 MP4 SHA-256 and decode result remain documented claims only; the binary is not present in this repository tree and cannot be re-verified here.

