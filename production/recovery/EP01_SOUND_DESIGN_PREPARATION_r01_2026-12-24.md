# EP01 Sound Design Preparation r01
Date: 2026-12-24

## Evidence and source
- Canonical source: `production/EP01/EP01_74SHOT_CONFORM_AND_REBUILD_MAP_v0.3_SYMBOL_HOLD.csv` on branch `feat/ep01-production-foundation`.
- Existing cut-level work order: 74 rows; `bgm_sfx=NOT_BUILT` for all 74 and `audio_asset=NOT_FOUND_IN_CURRENT_SESSION` for all 74.
- Frame conform register used to map all 74 shots to the 17:00 / 24 fps timeline.

## New artifacts
- Sound cue register: `production/EP01/EP01_74SHOT_SOUND_DESIGN_CUE_REGISTER_r01_2026-12-24.csv` (74 rows).
- Original 4-second ending sound prototype created locally: one clock tick, a low final tone, then 2.1 seconds of exact silence.
- Prototype WAV SHA-256: `28735d1e26409019e3f720f6a34dee25d13fa15b28a94979c343acd55e505c44`.
- Cue register SHA-256: `52fa0d2117f8d78c2e9a3d2707c0b0ec2c6b860a7347dfe1f8b46f6f4890a3a6`.

## Creative and safety gates
- SQ01's scripted sound-vacuum/missing-minute silence is preserved.
- SQ12 ending cue: one clock tick, final low tone, then silence. Prototype is a review asset only; it is not inserted into the episode master and is not creator-approved.
- No per-shot sound events were invented where the canonical cue is not recovered.
- No music bed was generated or inserted. Sequence-specific BGM/SFX still require approved design/source and review.
- English narration remains held until silent picture acceptance. Japanese subtitle synchronization follows narration timing.
- No merge, deployment, GitHub Actions, public publishing, or paid action was performed.

## Status
This is sound-design preparation, not a finished mix. Rights clearance, creator approval, final BGM/SFX, silent picture acceptance, iPhone playback, JP Narrator Studio narration and subtitle sync remain open.
