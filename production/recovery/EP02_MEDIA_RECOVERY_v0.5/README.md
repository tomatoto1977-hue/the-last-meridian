# EP02 Media Recovery v0.5

Created: 2026-12-11 JST
Branch: `feat/ep01-production-foundation`
Status: structural media recovery update; not a completed episode.

## What changed from v0.4

The v0.6 master structural animatic was used to create two missing sequence-level review excerpts:
- SQ03: source range 00:10.500–00:15.000, 4.500 seconds.
- SQ04: source range 00:15.000–00:19.500, 4.500 seconds.

These are derivative excerpts re-encoded from the master, NOT recovered original standalone previews. The original SQ03/SQ04 files remain unrecovered.

## Verified derivative files

| File | Bytes | SHA-256 | QA |
|---|---:|---|---|
| `TLM_EP02_SQ03_SH001_animatic_preview_v0.2_DERIVED_FROM_MASTER.mp4` | 1,626,602 | `7f703a558c677a3c4169e6bfb97c37e3cb7b9fb14b3e1895820623c71003b576` | ffprobe + full decode PASS |
| `TLM_EP02_SQ04_SH001_animatic_preview_v0.2_DERIVED_FROM_MASTER.mp4` | 1,285,774 | `24569772e76c835add24daa645e996d5374aa77b99f08d52d538f006e275fafa` | ffprobe + full decode PASS |

Both: H.264, 1920×1080, 24fps, silent.

## Package

- Archive: `TLM_EP02_MEDIA_RECOVERY_v0.5_2026-12-11.zip`
- Bytes: 30,178,328
- SHA-256: `b8ab99f55e5c035e0a6dcbd33fef44285545ee0602c95caf0b7e4cb72dd42d1d`
- Entries: 15
- MP4 count: 13 (master + 10 original available previews + 2 derivative excerpts)
- ZIP integrity: PASS

## Canon and quality holds

- EP02 remains the sealed records annex / stopped-time zone story with Aria and Nova. Do not introduce the EP04 train setting or Elian.
- The archive-rack/shelving and warm practical lighting visible in the existing master remain NON-CANON / REVIEW ONLY pending comparison with approved EP01 frames and creator approval.
- EP02 v0.6 remains a 67.708-second silent structural animatic, not the 17-minute feature episode.
- EP01 v2 audio-level quality edit binary remains unrecovered.
- No narration/dialogue, BGM/SFX, subtitles, final edit, rights review, or iPhone full-length QA is claimed complete.

## Source

The derivative clips were extracted from the v0.6 master included in the v0.4 recovery snapshot. Source master SHA-256:
`ef18ccf3d19fd495761882d92cae16c7aa48819d9634373e93604af5b6bb3c62`.

This record does not store binary video files in GitHub. The ZIP remains a local downloadable artifact until a binary-storage route is completed.
