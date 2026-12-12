# EP02 SQ01–SQ12 Coverage Review r02

Date: 2026-12-12 JST  
Status: 12-SEQUENCE PREVIEW COVERAGE / NOT 17-MINUTE MASTER / NOT CREATOR-APPROVED / CONTINUITY HOLD

## Purpose
Replace the SQ03/SQ04 missing-preview slates from r01 with actual candidate previews derived from the existing recovered SQ03 corridor and SQ04 washer stills. This improves sequence-level preview coverage only; it does not complete the 61-shot episode.

## Newly completed candidate previews

### SQ03 — THE THRESHOLD
- Source still: `a_cinematic_moody_photorealistic_industrial_corr.png`, 1672×941 RGB PNG, 1,882,235 bytes; SHA-256 `1352817043a552dc82d66166a614882faa685d5c1ed2d44a1f1107eec0101528`.
- Preview: `TLM_EP02_SQ03_SH001_r02_threshold_preview.mp4`, 5.000 sec, H.264, 1920×1080, 24fps, 120 frames, silent, 396,108 bytes.
- SHA-256 `b4bcdda7b0e30f0e235f9a261275fb3da98657457837a6d19ccad3b16cfef839`.
- Treatment: restrained slow push-in from existing corridor plate. No new architecture or readable UI added.

### SQ04 — THE SMALL TEST
- Source still: `a_cinematic_close_up_macro_still_life_on_a_dark_t.png`, 1672×941 RGB PNG, 1,992,962 bytes; SHA-256 `3a0056ad777b0b513b9e0415747bea343c4d306201469b4d5307fef5deba0cd5`.
- Preview: `TLM_EP02_SQ04_SH001_r02_washer_preview.mp4`, 5.000 sec, H.264, 1920×1080, 24fps, 120 frames, silent, 406,874 bytes.
- SHA-256 `fa7f95ff58d0760142caa47ef689b365a6689ffdd5a3046de76cdcb940e38d32`.
- Treatment: restrained slow push-in on the existing washer/pencil still. No washer movement or magnetic effect added.

## Updated ordered review reel
- File: `TLM_EP02_SQ01-SQ12_COVERAGE_REVIEW_r02.mp4`.
- Sequence order: SQ01, SQ02, SQ03, SQ04, SQ05, SQ06 r03, SQ07, SQ08, SQ09, SQ10, SQ11, SQ12 r02.
- 62.000 sec; H.264; 1920×1080; 24fps; 1,488 frames; silent; 13,465,163 bytes.
- SHA-256 `40e267dfcc6907cc5b1c2f323839bb0dc3f5f41d74d22551800fb45a556b0f39`.
- ffprobe metadata readback PASS; full FFmpeg decode PASS.

## QA
- SQ03/SQ04 previews each ffprobe readback PASS and full FFmpeg decode PASS.
- Combined reel ffprobe readback PASS and full FFmpeg decode PASS.
- SQ03/SQ04 missing-preview slates from r01 are no longer used in r02.

## Important scope and continuity holds
- r02 contains one candidate SH001 preview per sequence, not all 61 planned shots. Total review duration remains 62 seconds, not the 17:00 target episode runtime.
- SQ03 corridor and SQ04 washer source stills were already present in the recovered working set; this pass adds only the preview encodes and an updated ordered reel.
- SQ03 corridor architecture/shelving/warm practical lights remain provisional and must be compared with the approved EP01 master. SQ04 physical washer/pencil test remains a still-based candidate; no scripted physical interaction is animated.
- All shots remain candidate-only pending asset provenance/rights review, EP01 visual continuity check, creator review and approval.
- 24 narration + 38 dialogue cues remain NOT_RECORDED / NOT_APPROVED per EP02 Assembly Runbook v0.3. No music, SFX, dialogue, narration, subtitles, UI overlays or final grade included.
- EP01 v2 master and EP02 v0.6 structural animatic binaries are not available in this current runtime. No 17-minute master assembled.

## Source and process
- Assembly Runbook v0.3, media recovery v0.4, existing source stills and current preview binaries.
- Re-encoded with FFmpeg to H.264 1920×1080 24fps; validated with ffprobe and full FFmpeg decode.
- No GitHub Actions, merge, deployment, publication, paid service or credential use.
- Binary preview files are in the current ChatGPT working session; this GitHub record is their manifest, not a binary upload.

## Next critical path
1. Recover approved EP01 master and lock the annex corridor visual reference.
2. Complete all remaining individual shots for 61-shot plan, with SQ03 threshold action and SQ04 washer test action—not only SH001 plates.
3. Record/approve 24 narration and 38 dialogue cues; add approved BGM/SFX and editor-authored UI/subtitles.
4. Assemble the actual 17:00 timeline, then full technical and creator review.
