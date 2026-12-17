# EP01 FFmpeg assembly handoff r01

Date: 2026-12-17 JST
Runtime verified: FFmpeg 7.1.5 / FFprobe 7.1.5

## New work completed
- Generated one anonymous archive-station visual candidate; deliberately UNASSIGNED.
- Candidate PNG: 1672×941, 1,814,820 bytes, SHA-256 `0ee3600428086fca99a6f9cd490faee2f9d671299f65e6a5cd04b19286a11f1a`.
- Rendered a 10.000-second silent review insert with slow push-in.
- Review MP4: H.264, 1920×1080, 24fps, 1,807,703 bytes, SHA-256 `61e8c06828960330db5ad4b6c813669b71a23c3fd6d2a6ccd1bcc07df465fe77`.
- FFprobe inspection PASS; full FFmpeg decode PASS.
- ZIP handoff: `TLM_EP01_FFmpeg_assembly_handoff_r01_2026-12-17.zip`, 3,478,124 bytes, SHA-256 `6da26f864ae53a76f4753e04433eb050d1523996ab0db213f03c15f857b6f6b6`; ZIP CRC PASS.

## Why this is not a story shot or master
The image has not been approved or assigned to a shot. The candidate is an environment concept only. The review insert contains no approved narration, dialogue, music, SFX or timed subtitles. It is not a 17-minute episode render.

## Current canon and media gates
- Screenplay: EP01 v0.4.1, development draft, not production-locked.
- Narration/dialogue: 30 + 11 cues; voice NOT CAST; no recording approved.
- Japanese subtitle text: aligned to v0.4.1 but NOT TIMED / NOT APPROVED.
- Shot matrix: 74 unique IDs; all require real binary, provenance/rights, continuity and creator review.
- Historical 18:02 quality-edit v2 is referenced in Notion, but its binary is absent in this runtime; it cannot be reused until recovered and re-verified.
- No actual 17-minute master exists in this runtime.

## Next critical path
1. Recover the historical quality-edit v2 MP4 and verify SHA, ffprobe, full decode and audio.
2. Recover or create all 74 individual shot assets, not collages; preserve shot IDs and revisions.
3. Record each asset's source, license, hash, continuity review and creator approval.
4. Approve voices and record dry dialogue/narration stems. No synthetic placeholder voice may be treated as approved.
5. Lock picture, then time Japanese SRT/VTT to the approved audio.
6. Mix approved music, ambience and SFX as separate stems.
7. Render the complete episode and run full decode, black/freeze, loudness, subtitle and iPhone playback QA.

## Safety
No paid services, credentials, merge, deployment, GitHub Actions, public publishing or automatic posting were used.


## 74-shot render manifest template
- [EP01 74-shot render manifest template v0.1](../EP01/EP01_74SHOT_RENDER_MANIFEST_TEMPLATE_v0.1.csv) — 74 unique canonical shot IDs and source time windows carried forward. Image paths intentionally blank; approval set to `no` for all rows until verified assets and creator approval exist.
