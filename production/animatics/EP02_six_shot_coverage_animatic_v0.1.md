# EP02 — Six-shot coverage animatic assembly
Revision: v0.1 | Created: 2026-12-10 JST
Status: LOCAL PREVIS / NOT APPROVED FOR FINAL CUT

## Output
- Local file: `/mnt/data/TLM_EP02_coverage_6shots_animatic_v0.1.mp4`
- Container/codec: MP4 / H.264 / yuv420p
- Frame: 1920×1080, 24 fps, 762 frames
- Duration: 31.750 seconds (ffprobe)
- Size: 8,173,104 bytes
- SHA-256: `ea61a572ab068d8784350937f4b78bc67d2c8ff16dd06a79cf694cd93303c3c4`
- Audio/subtitles: none

## Included material, in order
1. EP02-SQ01 / SQ03 / SQ04 three-shot assembly — 13.458s
2. EP02-SQ07 indicator insert — 6.000s in this assembly
3. EP02-SQ08 corridor offer — 6.000s
4. EP02-SQ09 boundary-shift floor insert — 6.000s

## Editorial treatment and limits
- Concatenated existing silent animatic previews; H.264 re-encode at 24fps.
- No new dialogue, narration, music, SFX, subtitles, titles, or overlays.
- This is a six-shot coverage sample, not the full 12-sequence episode and not a 17-minute cut.
- All generated stills remain candidates pending creator approval, rights/provenance review, and continuity review.
- SQ09 is a single still with a subtle push-in; the boundary does not actually animate.
- EP02 remaining SQ02, SQ05, SQ06, SQ10, SQ11, SQ12 are not represented in this assembly.

## Verification
- FFmpeg concat-filter export succeeded.
- ffprobe readback: H.264, 1920×1080, 24fps, 762 frames, 31.750 seconds.
- SHA-256 computed after export.
- No GitHub Actions, merge, deployment, paid service, or publication used.
