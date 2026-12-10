# THE LAST MERIDIAN — EP01 / 001 Asset Retrieval Index

Updated: 2026-12-11 JST
Status: RETRIEVAL RECORD CORRECTED / HISTORICAL MEDIA BYTES NOT PRESENT IN CURRENT WORKING SESSION

## Canonical project identity
- Series: THE LAST MERIDIAN
- Episode: EP01 — THE MISSING MINUTE
- This index is the stable lookup record. It is not a video file and does not imply the episode is finished or release-ready.

## Best-known historical EP01 media references

The following paths were recorded in prior production work as ChatGPT working files. They are historical file references, not durable GitHub repository paths. The files were not mounted in the 2026-12-11 working session, so their continued byte availability is not verified.

| Version | Historical filename/path | Recorded technical facts | Classification |
|---|---|---|---|
| Opening 60s | `/mnt/data/the_last_meridian_ep01_opening_60s_animatic.mp4` | 60.000s, 1280×720, 12fps, video+AAC; ~17.1MB; ffprobe and sample-frame checks recorded 2026-12-04 | Early animatic |
| 120s | `/mnt/data/the_last_meridian_ep01_animatic_120s.mp4` | 120.046s, 1280×720, 12fps, video+AAC; ~25.96MB | Animatic |
| 180s | `/mnt/data/the_last_meridian_ep01_animatic_180s.mp4` | 180.083s, 1280×720, 12fps, H.264+AAC | Animatic |
| 240s | `/mnt/data/the_last_meridian_ep01_animatic_240s.mp4` | 240.094s, 1280×720, H.264+AAC | Animatic |
| 300s | `/mnt/data/the_last_meridian_ep01_animatic_300s.mp4` | 300.126s, 1280×720, H.264+AAC | Animatic |
| 360s | `/mnt/data/the_last_meridian_ep01_animatic_360s.mp4` | 360.126s, 1280×720, H.264+AAC; earlier timestamp warning, full listening/sync check outstanding | Animatic |
| 420s | `/mnt/data/the_last_meridian_ep01_animatic_420s.mp4` | 420.000s, 1280×720, 12fps, H.264+AAC; rebuilt with replacement temporary ambience after prior AAC decode errors | Animatic |
| 480s | `/mnt/data/the_last_meridian_ep01_animatic_480s.mp4` | 479.75s, 1280×720, 12fps, H.264+AAC | Animatic |
| 540s | `/mnt/data/the_last_meridian_ep01_animatic_540s.mp4` | 539.75s, 1280×720, 12fps, H.264+AAC | Animatic |
| 600s | `/mnt/data/the_last_meridian_ep01_animatic_600s.mp4` | 599.782s, 1280×720, 12fps, H.264+AAC; whole-file decode and sample frame check recorded | Animatic |
| 660s | `/mnt/data/the_last_meridian_ep01_animatic_660s.mp4` | 659.782s, 1280×720, 12fps, H.264+AAC | Animatic |
| 720s | `/mnt/data/the_last_meridian_ep01_animatic_720s.mp4` | 719.782s, 1280×720, 12fps, H.264+AAC | Animatic |
| 780s | `/mnt/data/the_last_meridian_ep01_animatic_780s.mp4` | 779.782s, 1280×720, 12fps, H.264+AAC | Animatic |
| Earlier long animatic | `/mnt/data/the_last_meridian_ep01_animatic_834s.mp4` | 13:53.9, 1280×720, H.264; reported verified 2026-12-04 | Animatic; superseded by later quality-edit records |
| Quality edit v1 | `/mnt/data/the_last_meridian_ep01_quality_edit_v1.mp4` | 18:02; reduced from 22:54 by about 4:52; 37 edit intervals revised; latter 11 subtitle shots shortened from 20s to 14s; 1280×720 H.264/AAC; full decode reported successful; no black screen >=0.5s detected | Quality-edited animatic |
| Quality edit v2 audio-level | `/mnt/data/the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4` | Approximately 18:02; historical record says v1 picture retained and audio level corrected from -44.3 to -28.9 LUFS. Current file bytes and independent measurement are not available here. | Later audio-level revision of quality edit; animatic |

## Version correction — 2026-12-11

The previous version of this index incorrectly described the 834-second / 13:53.9 animatic as the newest known EP01 version. That is superseded by the historical quality-edit records:

1. `the_last_meridian_ep01_quality_edit_v1.mp4` — 18:02, shortened from 22:54; 37 intervals re-edited; full decode and black-frame checks were reported complete.
2. `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4` — later audio-level revision, approximately 18:02; reported audio level changed from -44.3 to -28.9 LUFS.

The 13:53.9 / 834s file is an earlier animatic and must not be described as the latest or longest historical EP01 edit. These records are based on prior production-session notes, not a fresh inspection of the MP4 files in this session.

## Related source material
- Historical narration sample: `the_last_meridian_ep01_narration_sample_en.wav`; recorded as 48kHz stereo, 16-bit, ~18.19s. Speaker identity/approval was not verified; do not treat as approved final narration.
- EP01 scripts, shot plans, visual generation logs, and the full historical production notes are documented in the Notion design record:
  https://app.notion.com/p/42c7868c8f6f810dbdc5e6419643b622
- Project production log:
  https://app.notion.com/p/42b7868c8f6f819eb884eef46236b6f8
- GitHub source-of-truth repository:
  https://github.com/tomatoto1977-hue/the-last-meridian
- Active working branch recorded for current project documentation: `feat/ep01-production-foundation`.

## Retrieval instructions
1. Open the Notion design record and search for `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4` or `the_last_meridian_ep01_quality_edit_v1.mp4`.
2. For the best-known historical quality-edited EP01 cut, use the 18:02 quality edit v1 record; the later v2 is an audio-level revision at approximately the same duration.
3. For earlier checkpoints, use the version table above.
4. Do not assume a historical `/mnt/data/` path still exists in a later session. It is a session working path, not durable storage.
5. The v1 and v2 MP4 bytes were not present in the 2026-12-11 runtime. If the media bytes are needed for playback or fresh verification, reattach the v2 file (or the newest available export). Then verify SHA-256, ffprobe, full decode, audio loudness, and representative picture/sound before treating it as a durable archived copy.
6. Keep scripts and text production records in GitHub; do not add large MP4 binaries to the source repository without a separately approved storage design.

## Release-state warning
EP01 is NOT COMPLETE / NOT RELEASE-READY. The 18:02 quality edit is a quality-edited animatic, not the final film. Historical next-work notes include character continuity (Aria/Nova/Elian), subtitle and on-screen UI accuracy, story consistency, dialogue/environment/music mix, full-length iPhone playback and audio-sync QA, rights review, and human release approval. Do not call any listed animatic the final film.

## Provenance and confidence
- Source: prior EP01 production-session record supplied in conversation and historical production notes.
- Retrieval index corrected: 2026-12-11 JST.
- Confidence: filenames and reported technical facts are historical records; actual media file availability and byte identity are not verified in the current runtime.
