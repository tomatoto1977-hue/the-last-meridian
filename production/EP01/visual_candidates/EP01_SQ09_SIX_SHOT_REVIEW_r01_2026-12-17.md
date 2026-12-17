# EP01 SQ09 — Six-shot editorial review r01
Date: 2026-12-17 JST
Status: REVIEW CANDIDATE ONLY / NOT CREATOR-APPROVED / NOT MASTER

## Coverage
- SQ09 / THE GESTURE, six shots, planned 11:30–13:00.
- Six-panel editorial storyboard: archive frame, two-finger/left-wrist gesture, adjacent frame change, present-vs-recorded comparison, 3-short/1-long timing diagram, unresolved clue note.
- No face identity, costume identity, tattoo, scar, device, mark geometry, decoded gesture, or sound recording is asserted.
- SH005 is a visual timing study only; the MP4 is silent.

## Canonical source audit
- Screenplay: docs/EPISODES/EP01_SCREENPLAY_v0.4.1_SERIES_ALIGNED_VOICE_HOLD.md
- Prompt ledger: production/EP01/EP01_74SHOT_VISUAL_GENERATION_PROMPTS_v0.4_SYMBOL_HOLD.csv
- Gap matrix: production/EP01/EP01_74SHOT_REQUIRED_VISUAL_ASSET_GAP_MATRIX_v0.2_CANONICAL.csv
- Tracker: production/EP01/EP01_74SHOT_COVERAGE_REVIEW_TRACKER_v0.5.csv
- Director map: production/EP01/EP01_74SHOT_DIRECTOR_COVERAGE_MAP_v0.1.md
- All six SQ09 rows were read back from the canonical CSVs before production.

## Blocking dependencies
- P0: creator-approved Aria character sheet and Recorded Aria face-match reference are not available in the current source audit (SH002, SH004, SH006).
- P1: approved controlled archive UI strings and audio cue/source for SH001 and SH005 remain required.
- Therefore this storyboard cannot pass the final acceptance gate and must not be integrated into the master.

## Binary and QA
- Handoff ZIP: SQ09_six_shot_review_handoff_r01.zip (MP4 + README)
- MP4 SHA-256: 24b46cb8c49f4fe619acc831beb0ccd9f9a7a3e77337466dcd3c26cd9a28e19e
- ZIP SHA-256: bf52b020c7f2d888ff3a1180e57982405e988d29c173580a447fbea1fad9dc3f
- FFprobe: H.264, 1920x1080, 24fps, 89.958333 sec (nominal 90 sec), silent.
- Full decode: PASS. ZIP CRC: PASS.

## Next
Recover the approved Aria/Recorded Aria references and approved sound/graphics sources; then rebuild SQ09 as cinematic assets, review provenance/rights, and obtain creator approval. Do not change clue meaning.
