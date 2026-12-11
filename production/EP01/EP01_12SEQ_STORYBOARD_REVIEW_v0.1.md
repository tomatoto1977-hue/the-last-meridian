# EP01 12-sequence storyboard review v0.1
Date: 2026-12-11 JST
Status: CONCEPT STORYBOARD / EDITORIAL HOLD / NOT FINAL MASTER

## Source basis
- `docs/EPISODES/EP01_SCREENPLAY_v0.2.md` v0.2.0 (DRAFT / NOT PRODUCTION-LOCKED), branch `feat/ep01-production-foundation`.
- `production/shotlists/EP01_shotlist_v0.2.csv` (72 rows, all DRAFT).

## New local artifacts
- `TLM_EP01_12SEQ_STORYBOARD_REVIEW_v0.1.mp4`: 72.000 sec, H.264, 1280x720, 12fps, silent. SHA-256: `a9dae39ccf14862d8f20653a20342ba6fa78528894b0a4cf8a85e3855d8676c3`.
- `TLM_EP01_12SEQ_STORYBOARD_REVIEW_v0.1.zip`: 12 sequence keyframes, 72-shot planning CSV, README, QA, silent review reel. SHA-256: `d1d9caf9a24a82be147bef84751ca29874824c165fa16794b979dea975df17cf`.
- `EP01_72_SHOT_COVERAGE_PLAN_v0.1.csv`: 72 rows, one per existing SQ01-SQ12 shot ID; six coverage beats per sequence.
- Sequence planning windows are evenly subdivided within screenplay target windows solely for planning; they are not editorial cut locks.

## Canon and safety controls
- SQ02/SQ03 use the script's exact record interval 21:14:08 → 21:15:09.
- Exact future date and destination code remain unresolved; no value is invented.
- UNKNOWN VOICE remains unidentified; wrist gesture and three-one pulse remain unresolved.
- EP02 material excluded. No provisional narration, dialogue, BGM, or SFX.
- Generated imagery is concept art; Aria appearance/costume/continuity and rights/provenance remain unapproved.
- The review reel is a storyboard review, not a full-motion episode or final master.

## Verification
- ffprobe: 72.000 sec, H.264, 1280x720, 12fps.
- Full FFmpeg decode: PASS (exit 0).
- 12/12 panels and 72/72 planning rows present.
- Human story/character review, rights/provenance, iPhone full playback, measured cut conform: HOLD.

## Next critical path
1. Convert each of the 72 storyboard beats into approved/consistent individual shots, prioritizing action coverage rather than repeated motifs.
2. Conform actual cut points against source footage and sequence timings; do not use evenly divided planning windows as locked edit points.
3. Build the silent picture master first. Audio remains deferred pending approved narrator workflow.
