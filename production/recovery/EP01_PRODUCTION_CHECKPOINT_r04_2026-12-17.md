# THE LAST MERIDIAN — EP01 Production Checkpoint r04
Date: 2026-12-17 JST
Branch: feat/ep01-production-foundation
Status: FFmpeg PIPELINE PROVEN / TECHNICAL TEST RENDER VERIFIED / EPISODE MASTER NOT COMPLETE

## Latest verified source state
- Screenplay: docs/EPISODES/EP01_SCREENPLAY_v0.4.1_SERIES_ALIGNED_VOICE_HOLD.md.
- Cue sheet: production/audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r03_v0.4.1.md (30 narration / 11 dialogue cues; text only).
- Japanese subtitle text: production/subtitles/EP01_JAPANESE_SUBTITLE_TEXT_v0.4.1_SERIES_ALIGNED.md (not timecoded, not approved).
- Director coverage map: production/EP01/EP01_74SHOT_DIRECTOR_COVERAGE_MAP_v0.1.md.
- 300 episode cards: ten 30-episode boards, preserved by canonical retrieval index.

## FFmpeg capability and completed render test
- Confirmed FFmpeg 7.1.5 and FFprobe 7.1.5 are installed in the active ChatGPT Python execution environment.
- Rendered a real 25.5-second technical proof-of-pipeline MP4 from three existing candidate PNGs: SQ01-SH001, SQ01-SH002, SQ07-SH001.
- Applied slow zoompan to each still and 0.75-second crossfades between the three clips.
- Output: TLM_EP01_FFmpeg_pipeline_test_1080p24_r01.mp4
- Container: MP4; video H.264, 1920×1080, 24 fps, yuv420p; audio AAC, 48 kHz stereo (silent track); duration 25.500 seconds; size 6,215,988 bytes.
- FFprobe stream/format inspection PASS; full FFmpeg decode PASS.
- SHA-256: 9b521108c9adbdc4afc42f0328557830757949c52b6c8a3edf907623a574f5bb.
- This is a silent technical pipeline test only, not a story cut, not a timed animatic, and not the 17-minute episode master. It uses three unapproved still candidates; SH001 and SH002 remain continuity-mismatched.

## Production asset truth
- Four PNG candidate archive r03: 7,446,431 bytes; SHA-256 2aed67607b0ecb4569e75ccc9aff2d2948080cc0b8fbddf3d515bdc3248c5acb; ZIP CRC test PASS.
- No candidate is creator-approved or included in the master. PNG binaries remain conversation artifacts; GitHub stores metadata/text records, not these binary images.
- The user must save downloadable MP4/ZIP to iCloud Drive/Files for durable user-controlled retention; this has not been verified by the assistant.

## Hard blockers to a real EP01 master
1. Recover/approve creator-provided visual inventory and the Aria character reference.
2. Approve the damaged-mark reference or preserve it obscured/non-geometric.
3. Establish one approved public-concourse reference and rebuild SQ01 as a continuity-matched set.
4. Reconcile all 74 prompts/matrix rows semantically against screenplay v0.4.1, then create and review actual shot-specific assets.
5. Obtain approved narration/dialogue voice recordings and licensed/cleared music/SFX.
6. Time subtitles against final voice and picture.
7. Build the complete shot-ordered picture edit, render 15–18 minutes, inspect with FFprobe, full-decode, and perform full iPhone playback/creator approval.

## Next execution order
- Continue safe, non-identifying P0 visual candidates only after exact prompt-to-screenplay row matching.
- Build a shot-level edit decision list and duration ledger before any long-form assembly; do not pad runtime with black/silence.
- Once real audio and approved visual assets exist, use this verified FFmpeg environment for assembly, mix, subtitle burn-in and delivery encoding.
- Preserve every render with versioned manifest, source SHAs, FFmpeg command line, output SHA and QA report.

## Safety
No merge, deploy, GitHub Actions, paid action, credential use, auto-post, public release, or destructive action performed.
