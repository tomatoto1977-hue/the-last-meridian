# THE LAST MERIDIAN — EP01 / EP02 Master Retrieval & Backup Manifest

Updated: 2026-12-11 JST
Repository: `tomatoto1977-hue/the-last-meridian`
Working branch: `feat/ep01-production-foundation`
Status: VERSION IDENTIFICATION RECORDED; EP02 MEDIA HASH VERIFIED; EP01 BINARY RECOVERY PENDING

This document is the single lookup point for the best-known EP01 and EP02 revisions. It deliberately distinguishes a historical version record from a binary file that is currently available and verified.

## EP01 — THE MISSING MINUTE (001)

### Best-known latest historical revision
- Filename: `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4`
- Duration: approximately 18:02 (historical record)
- Classification: quality-edited animatic, NOT a finished film or release master.
- v1 predecessor: `the_last_meridian_ep01_quality_edit_v1.mp4`, 18:02.
- v1 history: earlier 22:54 cut shortened by about 4:52; 37 intervals revised; last 11 subtitle shots shortened from 20 seconds to 14 seconds; 1280×720 H.264/AAC; historical report states full decode passed and no black frame >=0.5 seconds was found.
- v2 audio history: v1 picture retained; audio level reportedly corrected from -44.3 LUFS to -28.9 LUFS. This is a historical value, not remeasured in this session.
- Older 834-second / 13:53.9 animatic is superseded and must not be labelled the latest.
- Historical 894-second / approximately 14:54 animatic is also older than the 18:02 quality edit.

### Current binary state
<badge>NOT RECOVERED</badge>
- The v1/v2 MP4 bytes were not present in the 2026-12-11 working runtime.
- No current SHA-256, ffprobe, full decode, audio loudness measurement, or visual/audio review can be claimed for v1/v2 in this session.
- Action to finish binary recovery: reattach `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4` (or the latest export available). Then calculate SHA-256, probe streams/duration, full-decode, measure loudness, inspect representative frames and listen to the complete audio. Archive the exact bytes only after these checks.

Earlier lookup record: `production/EP01/EP01_ASSET_RETRIEVAL_INDEX.md`.

## EP02 — THE GIRL OUTSIDE TIME (002)

### Latest media actually present and verified in the 2026-12-11 runtime
- Filename: `TLM_EP02_12sequence_structure_animatic_v0.6.mp4`
- Duration: 67.708333 seconds
- Format: H.264, 1920×1080, 24fps
- Size: 14,870,856 bytes
- SHA-256: `ef18ccf3d19fd495761882d92cae16c7aa48819d9634373e93604af5b6bb3c62`
- FFprobe: PASS
- Full-file FFmpeg decode: PASS, return code 0, no errors
- Audio: no audio stream; silent structure animatic
- Classification: 12-sequence structural animatic only; NOT a full 17-minute episode, NOT an approved picture cut, NOT release-ready.

### Available scene preview files
All are H.264 1920×1080, 24fps previews; these are separate animatic previews, not approved final shots.

| File | Duration | Bytes | SHA-256 |
|---|---:|---:|---|
| `TLM_EP02_SQ01_SH001_animatic_preview_v0.1.mp4` | 4.500s | 1,602,799 | `519376507434a5cb3f2e0e8f981d2bdee2998e087342bf98675ba630a20b7984` |
| `TLM_EP02_SQ02_SH001_animatic_preview_v0.1.mp4` | 6.000s | 1,073,616 | `353e4d19f3d9b67099e033b969173e838f705110a5fc3e653f8b75a9114bb665` |
| `TLM_EP02_SQ05_SH001_animatic_preview_v0.1.mp4` | 6.000s | 1,345,444 | `791c743ca2d268b877f8382f3542e411603019ef16f54579e2e311ca9c92ec28` |
| `TLM_EP02_SQ06_SH001_animatic_preview_v0.1.mp4` | 6.000s | 852,966 | `2b3d7c66d7297c168c4715ce841e20fe7f553b86f28a9b7822515ee5a77067e6` |
| `TLM_EP02_SQ07_SH001_animatic_preview_v0.1.mp4` | 6.250s | 1,345,976 | `3a75a018a518b6234f0ddb40f0985d67caab2e72ae4ae21db573740c5c0fbf08` |
| `TLM_EP02_SQ08_SH001_animatic_preview_v0.1.mp4` | 6.000s | 1,459,245 | `5ac261fe9f8adfe59ff0b691b28d2186ae2869691445870b0e9a9f752703b1db` |
| `TLM_EP02_SQ09_SH001_animatic_preview_v0.1.mp4` | 6.000s | 1,430,888 | `bdc8ab200f121d32cbb920f8090bbc542d1d0e90373f0a8edf42a9a95cf6ea7a` |
| `TLM_EP02_SQ10_SH001_animatic_preview_v0.1.mp4` | 6.000s | 909,100 | `43cbb4aef471a474bb73bf4412294ec4e64f7d8c87502d5cb7d249f6b77bce7c` |
| `TLM_EP02_SQ11_SH001_animatic_preview_v0.1.mp4` | 6.000s | 1,227,661 | `8e0b278b04bc4ddcba33681da80d419c51dd93d17d9bddc1e1d92e94b3b5bed2` |
| `TLM_EP02_SQ12_SH001_animatic_preview_v0.1.mp4` | 6.000s | 1,176,577 | `f4f814b00891dffe9ba4ef12874af0efceeb4318975b410b6d2958ada503e597` |

Separate SQ03 and SQ04 preview MP4s were not found in the current runtime. Their content is represented in the 12-sequence structure animatic; do not claim standalone preview files exist.

### EP02 source documents (GitHub blob SHAs)
- Screenplay: `docs/EPISODES/EP02_SCREENPLAY_v0.1.md`, blob `ba6e3af2699c74e681f1b08376bf44b6e9920b75`; v0.1.0 development draft, not locked.
- Picture edit blueprint: `production/edit-plans/EP02_picture_edit_blueprint_v0.1.md`, blob `071869d36b522dfe8d5a8e4cb0ebc0bc63fdcbf0`; editorial plan, not a cut.
- Narration cue sheet: `production/audio/EP02_NARRATION_CUE_SHEET_v0.1.md`, blob `90f4727899b5c3da7c7184292e099c779763edf2`; recording preparation only, not approved audio.
- Dialogue cue sheet: `production/audio/EP02_DIALOGUE_CUE_SHEET_v0.1.md`, blob `97190202c0064afa6c846ecad80bd72b9008fba0`; recording preparation only, not approved audio.
- Shared previs shotlist: `production/shotlists/EP02_EP03_previs_shotlist_v0.1.md`, blob `75ac636a42475be3b564e3c0aadae24a2f84f64d`.

### Older EP02 checkpoints found
- `TLM_EP02_12sequence_structure_animatic_v0.5.mp4`: 67.708333s, 13,999,718 bytes, SHA-256 `6b557a6cba35499167b3a3abaeb1d22413d325a41ce6cdc1b44f4659421916f0`; full decode passed.
- `TLM_EP02_12sequence_structure_animatic_v0.4.mp4`: 67.708333s, 12,651,121 bytes, SHA-256 `09235506b5a35b1e1f016e563ed4f35c9913a7e9df219f4e12e288c8032d0947`; full decode passed.
- These are rollback checkpoints, not current latest.

## Recovery archive created in this session

- Local archive: `TLM_EP01_EP02_RECOVERY_SNAPSHOT_2026-12-11.zip`
- Size: 27,307,921 bytes
- SHA-256: `cea5e64a4c2499a82008c7d290f4e991fd97c5f0e46278537f42bc4a29cb7eee`
- Contains: EP02 v0.6 master animatic, all ten available SQ-level previews (SQ01, SQ02, SQ05–SQ12), README, and JSON manifest.
- Does NOT contain EP01 video bytes because the latest EP01 binary was not available.
- This is a verified session download artifact; it is not yet attached to Notion or stored as a GitHub binary. The Notion upload endpoint could not be reached from the current execution environment. The user should save this ZIP to iPhone Files/iCloud Drive for a local durable copy.

## Mandatory checkpoint and readback protocol for all future production

Every meaningful production boundary (per sequence, per approved asset batch, per audio batch, per edit revision, and each export) must create a checkpoint before work proceeds:
1. Preserve the original; never overwrite. Increment revision (r01, r02...) and retain previous approved/usable versions.
2. Save source/edit instructions and text records in GitHub on the active feature branch. Do not run Actions, merge, or deploy.
3. Save binary media as a downloadable archive and/or private Notion attachment when the upload path is available. Do not treat a GitHub filename or Notion index as a media backup.
4. Create a manifest with project/episode/sequence/shot IDs, filename, revision, parent inputs, source prompt/script revision, rights/provenance status, duration, frame size/rate, codecs/streams, byte size, SHA-256, and QA result.
5. Verify by fetching the saved text record from GitHub/Notion and comparing the exact contents/hash. For media, re-open the saved copy and re-run ffprobe + full decode; sample picture/audio and compare SHA-256.
6. Update the Notion project log with durable decisions, revision pointers, hashes, and any HOLD/NOT_RUN states. Read back after writing.
7. Do not advance a deliverable's status to COMPLETE until its binary, manifest, and QA evidence are all retrievable and verified. Human approval remains required for canon, final assets, and publication.

## Overall current decision
- EP01 latest identified revision: v2 audio-level quality edit, ~18:02, historical only; binary recovery pending.
- EP02 latest verified available media: v0.6 67.708s silent structural animatic; binary currently available in this session and included in the local recovery ZIP; full episode remains unbuilt.
- Neither episode is a completed film or release-ready.
