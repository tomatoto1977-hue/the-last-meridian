# EP02 SQ01–SQ12 preview media QA — 2026-12-12

Status: TECHNICAL FILE QA PASS / CREATIVE AND CONTINUITY APPROVAL HOLD  
Scope: 12 individual sequence representative previews plus coverage review r02. This is not the 61-shot master or 17-minute episode.

## Verification method
- Confirmed each file exists in the current production runtime.
- ffprobe readback: H.264, 1920×1080, 24/1 fps; frame count/duration/size recorded below.
- Full FFmpeg decode: PASS for every listed MP4.
- SHA-256 recomputed from the exact local file bytes.
- All previews are silent. No narration, dialogue, BGM, SFX, subtitles or final UI mix is included.

## Individual sequence previews

| Sequence / shot | File | Duration | Frames | Bytes | SHA-256 | Decode |
|---|---|---:|---:|---:|---|---|
| SQ01-SH001 | `TLM_EP02_SQ01_SH001_r01_preview.mp4` | 6.000s | 144 | 1,029,369 | `00882c1d8b4cab1d6888e2feeff89a344acfe91d2a3af95c9908df7ca874a40e` | PASS |
| SQ02-SH001 | `TLM_EP02_SQ02_SH001_r01_preview.mp4` | 5.000s | 120 | 568,188 | `7b73ebca4e9a38ba12f26891100c481b099f4cd3ab43ee2a671f174fae9c7fd8` | PASS |
| SQ03-SH001 | `TLM_EP02_SQ03_SH001_r01_preview.mp4` | 5.000s | 120 | 1,468,348 | `862c3b8622301c83f4a8839bacdfac63f1bf88727aaa97c565e67a9897214072` | PASS |
| SQ04-SH001 | `TLM_EP02_SQ04_SH001_r01_preview.mp4` | 5.000s | 120 | 1,370,856 | `d6ed87bb62f4c744ec6a419290cbccde2c8d9801600e6a242cba2f7db845e495` | PASS |
| SQ05-SH001 | `TLM_EP02_SQ05_SH001_r01_preview.mp4` | 5.000s | 120 | 581,105 | `92d50964d2f8ee11b13f24c5681695fee3b69dd2a7af6ad1de5a5f88e1452000` | PASS |
| SQ06-SH001 r03 | `TLM_EP02_SQ06_SH001_r03_matched_hands_preview.mp4` | 6.000s | 144 | 1,007,809 | `165bcbe5867ef2c121b0cf46d4885d93bed2240db0b8ccd47966ca77cd391b38` | PASS |
| SQ07-SH001 | `TLM_EP02_SQ07_SH001_r01_preview.mp4` | 5.000s | 120 | 1,257,295 | `cb01d006dd0672407a4996d8d5d9058cd3d2a5d0fdcf34b6e90535085049191b` | PASS |
| SQ08-SH001 | `TLM_EP02_SQ08_SH001_r01_preview.mp4` | 5.000s | 120 | 1,407,437 | `29ddbf7503a715afd6d3c9f990ade673f284219a1531d88c83103d2d63a2e83e` | PASS |
| SQ09-SH001 | `TLM_EP02_SQ09_SH001_r01_preview.mp4` | 5.000s | 120 | 1,462,671 | `355ceab7717ce09ed53d562551907efe388493db974aa536f76dfaf6fa58bdc8` | PASS |
| SQ10-SH001 | `TLM_EP02_SQ10_SH001_r01_preview.mp4` | 5.000s | 120 | 386,706 | `1e8d09bb00400610caa9c763969e65a3c6a1b45013390879ae9f0dbe3a456682` | PASS |
| SQ11-SH001 | `TLM_EP02_SQ11_SH001_r01_preview.mp4` | 5.000s | 120 | 392,529 | `647c93f4650c9c1ba88c966c60dcbc5143d517f857de5453f1c713974131e658` | PASS |
| SQ12-SH001 r02 | `TLM_EP02_SQ12_SH001_r02_clock_preview.mp4` | 5.000s | 120 | 912,489 | `c7f008dbab0cf7e9af42a19b3d20a8288f7e391eed3fa9cdf3f0b9e99b1a0e01` | PASS |

## Coverage review r02

- File: `TLM_EP02_SQ01-SQ12_COVERAGE_REVIEW_r02.mp4`
- 62.000s, H.264, 1920×1080, 24fps, 1,488 frames, 15,432,643 bytes.
- SHA-256: `51d724e0ec60badd49759d49ebacabc21ce1813ef3ca9610bba3a685f90881dd`
- ffprobe readback PASS; full FFmpeg decode PASS.
- Includes one representative candidate preview per sequence in order SQ01–SQ12. It does not represent every shot in the 61-shot breakdown.

## Important non-claims / holds

- Technical decode PASS does not mean creative approval, continuity approval, rights clearance, or final-cut acceptance.
- Most previews are still-image editorial moves; they do not prove the physical actions described in the screenplay.
- SQ03/SQ04 remain provisional plates; the paper-strip boundary test and two-washer behavior are not fully animated.
- EP01 master comparison remains blocked because the approved master binary is unrecovered.
- 61 individual shots, approved audio, sound design, subtitles, final 17-minute edit, full iPhone playback, and creator sign-off remain outstanding.
- No binary media was committed to GitHub by this audit. Only this text QA record is committed.

## Source and reproducibility
Current session local files under `/mnt/data`; ffprobe + FFmpeg decode + SHA-256 executed 2026-12-12 JST. GitHub branch only; no merge, deployment, Actions, or publication.
