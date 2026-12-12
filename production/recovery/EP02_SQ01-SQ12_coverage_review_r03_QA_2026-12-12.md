# EP02 SQ01–SQ12 Coverage Review r03 — technical QA

Date: 2026-12-12 JST  
Status: TECHNICAL FILE QA PASS / CREATIVE CONTINUITY HOLD / NOT FINAL CUT

## What changed from r02
- Rebuilt the 12-sequence review reel using the newest recovered representative previews available in this session:
  - SQ03-SH001 r02 threshold preview (replaces r01).
  - SQ04-SH001 r02 washer preview (replaces r01).
  - SQ06-SH001 r03 matched-hands preview.
  - SQ12-SH001 r02 clock preview.
  - Other sequences use their currently verified r01 SH001 representatives.
- Input order: SQ01 through SQ12. Built with FFmpeg concat filter and a full H.264 re-encode; did not use concat demuxer.
- No audio stream was added.

## Output
- File: `TLM_EP02_SQ01-SQ12_COVERAGE_REVIEW_r03.mp4`
- H.264, 1920×1080, 24fps, 1,488 frames, 62.000 seconds, 13,465,180 bytes.
- SHA-256: `f1b64791c718d0673b9f68c433ede709d299bff1f66c5f97f3c01a1795320337`
- ffprobe readback: PASS.
- Full FFmpeg decode: PASS.
- Silent video: no audio/subtitle streams.

## Current shot inventory
- Exactly 61 editorial IDs are defined in `production/shotlists/EP02_61_SHOT_BREAKDOWN_v0.1.md`.
- Asset inventory in `production/shotlists/EP02_61_SHOT_ASSET_MAP_r01.md` and CSV maps one representative preview to SH001 in each of the 12 sequences.
- 49 shot IDs have no individual MP4 preview verified in the current session. This does not prove no remote backup exists.
- These 12 previews are 5–6 second representative candidates, not completed full-length shots or proof of every screenplay action.

## Holds / exclusions
- SQ03 r02 remains a threshold/corridor plate; the paper-strip boundary test is not fully shown.
- SQ04 r02 remains a washer/pencil plate; the two-washer movement and outcome are not fully shown.
- Promotional posters, collages, status dashboards, completion graphics and composite thumbnails are excluded from picture coverage.
- EP01 approved master/reference frames remain unrecovered; series-wide look and continuity remain HOLD.
- All previews are silent. Approved narration/dialogue, music, SFX, subtitles, final UI and full 17-minute edit remain outstanding.
- Technical decode PASS is not creative approval, rights clearance, continuity approval, or release acceptance.

## Reproducibility
Inputs were local verified MP4s in current runtime. ffprobe, SHA-256, and full FFmpeg decode were run on 2026-12-12 JST. No binary video was committed to GitHub; only the QA record and asset maps are committed on the feature branch. No merge, deployment, Actions, paid generation, or publication.
