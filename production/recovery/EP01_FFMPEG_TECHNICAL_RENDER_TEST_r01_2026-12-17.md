# EP01 FFmpeg Technical Render Test r01
Date: 2026-12-17 JST
Status: TEST PASSED / NOT EPISODE MASTER

## Environment
- FFmpeg 7.1.5
- FFprobe 7.1.5

## Input stills
- EP01-SQ01-SH001_r01.png
- EP01-SQ01-SH002_r01.png
- EP01-SQ07-SH001_r01.png

## Render settings
- 1920x1080, 24 fps, H.264/libx264, yuv420p, CRF 20
- 9 seconds per still; 0.75 second crossfade; total 25.5 seconds
- Slow centered zoompan
- AAC 48 kHz stereo silent audio track (no approved audio source supplied)

## Output
- TLM_EP01_FFmpeg_pipeline_test_1080p24_r01.mp4
- 6,215,988 bytes
- SHA-256 9b521108c9adbdc4afc42f0328557830757949c52b6c8a3edf907623a574f5bb

## QA
- FFprobe: MP4, H.264 1920x1080 24fps, AAC 48kHz stereo, 25.500s — PASS
- Full decode to null sink — PASS

## Limitations
- Three images are unapproved candidates. SQ01-SH001 and SH002 are not continuity-matched.
- The clip is a technical test, not a screenplay-conformed animatic, not the 17-minute EP01 master, and not approved for publication.
