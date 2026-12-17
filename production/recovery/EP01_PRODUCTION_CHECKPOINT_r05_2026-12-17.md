# EP01 Production Checkpoint r05 — 2026-12-17

## Verified environment
- FFmpeg 7.1.5 and FFprobe 7.1.5 available in the chat execution runtime.
- Prior technical pipeline test remains: 25.5s, 1920×1080, 24fps, H.264/AAC, full decode PASS. It is not episode footage.
- New archive-station visual review insert: 10.000s, 1920×1080, 24fps, H.264, silent; FFprobe PASS and full decode PASS.
- Review MP4 SHA-256: `61e8c06828960330db5ad4b6c813669b71a23c3fd6d2a6ccd1bcc07df465fe77`.
- New candidate PNG SHA-256: `0ee3600428086fca99a6f9cd490faee2f9d671299f65e6a5cd04b19286a11f1a`.
- Handoff ZIP SHA-256: `6da26f864ae53a76f4753e04433eb050d1523996ab0db213f03c15f857b6f6b6`; ZIP CRC PASS.

## New repository records
- `production/assets/EP01_ARCHIVE_STATION_UNASSIGNED_r01_asset_record.md`
- `production/recovery/EP01_FFMPEG_ASSEMBLY_HANDOFF_r01_2026-12-17.md`
- `production/tools/build_ep01_animatic.py`

## Current canon
- Screenplay v0.4.1 remains the current development draft; not production-locked.
- 74 shot IDs remain the canonical planning matrix. A new image candidate is unassigned and must not be silently mapped to Aria or a specific shot.
- Narration voice: NOT CAST; no approved candidate.
- Audio generated for current cue sheet: NO. Rights cleared: NO.
- Japanese subtitle translation is text-aligned only; not timed or approved.
- Historical EP01 quality-edit v2 (about 18:02) is recorded in Notion but its binary is not available in this execution runtime. Do not claim recovery or use it as source until the actual file is provided and verified.

## Remaining critical blockers
1. Recover the historical v2 media binary or explicitly rebuild from current approved materials.
2. Obtain/produce and verify 74 individual shot assets, with source/license, SHA, continuity review and creator approval.
3. Approve voice(s), record dry stems and review them on iPhone.
4. Lock picture and synchronize SRT/VTT to approved audio.
5. Complete music/ambience/SFX mix.
6. Render a full-length master and complete technical and iPhone QA.

## Next actions
- Continue asset recovery/creation against the 74-shot matrix, starting with continuity-safe anonymous environments and non-canonical inserts.
- Use the new helper only when a complete shot manifest and all input files exist. It refuses unapproved assets by default; preview override is review-only.
- Never substitute storyboard collages for individual shots or pad runtime with arbitrary footage.

## Safety and storage
- No merge, deploy, GitHub Actions, paid service, credential use, public release or automatic posting.
- Binary ZIP is a chat download artifact; user iCloud/Files retention is not confirmed. GitHub stores metadata and helper source, not the binary PNG/MP4/ZIP.
