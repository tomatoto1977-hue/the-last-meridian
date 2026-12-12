# EP02 SQ05 / SQ06 / SQ07 / SQ12 review reel r01

Date: 2026-12-12 JST  
Status: REVIEW REEL ONLY / NOT MASTER / NOT CONTINUITY-APPROVED

## Output
- File: `TLM_EP02_SQ05-SQ07-SQ12_REVIEW_REEL_r01.mp4`
- Duration: 20.000 sec
- Video: H.264, 1920×1080, 24fps, 480 frames
- Audio: none (silent)
- Bytes: 2,722,359
- SHA-256: `161dcc66111276c9ac075717483535e6da157bc930188eaaf50b5976c74507e5`
- QA: ffprobe stream/duration readback PASS; full ffmpeg decode PASS.

## Source clips and order
1. SQ05 SH001 r01 preview — 5 sec
2. SQ06 SH001 r01 preview — 5 sec
3. SQ07 SH001 r01 preview — 5 sec
4. SQ12 SH001 r01 preview — 5 sec

Each clip is concatenated as a separate candidate shot. The reel is not a continuity assertion that the locations, characters or action are approved. In particular:
- SQ05 corridor differs from the SQ03-derived SQ07/SQ12 candidate corridor; do not cut as one continuous axis.
- SQ06 is a partial gesture interpretation and does not represent two independent matched hand actions.
- SQ07 is a crop from the SQ03 corridor plate; indicator movement/dust motion/relay sound/light change are not implemented.
- SQ12 is a crop from the same SQ03 plate; second-hand reversal/dust fall/terminal overlay are not implemented.

## Not included
No EP02 master assembly, no 17-minute runtime, no narration/dialogue, no subtitles/UI, no BGM/SFX, no color lock, no rights clearance, no creator approval, no iPhone end-to-end review. No EP01 master was available for visual matching.

## Reproduction
Input filenames and ordering are listed above. Output was generated with FFmpeg concat demuxer and H.264 encode, without audio. Full decode was run after export.
