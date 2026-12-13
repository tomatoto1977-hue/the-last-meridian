# EP01 — 74-shot sound cue conform map
Version: 0.1.0 | 2026-12-13 JST
Status: DRAFT EDITORIAL MAP / NOT A TIMED MIX / NOT APPROVED

## Source lock
- Shot inventory: `production/EP01/EP01_74SHOT_COVERAGE_REVIEW_TRACKER_v0.5.csv`, blob `76708e460b8c07abbb34d8e5e03074285b47e9ee`.
- Screenplay: `docs/EPISODES/EP01_SCREENPLAY_v0.2.md`, v0.2.0 development draft.
- Parent audio design: `production/audio/EP01_MUSIC_SFX_CUE_SHEET_v0.1.md`, blob `6d9dad9774f905c83b8fe55efc2d9ad993a5af00`.
- This map covers the current 74 unique IDs across 12 sequences. It does not replace the tracker, screenplay, or sequence-level cue sheet.

## Coverage reconciliation
- Rows generated from the exact 74-row tracker: 74.
- Unique shot IDs: 74.
- Sequence counts: EP01-SQ01=6, EP01-SQ02=6, EP01-SQ03=6, EP01-SQ04=6, EP01-SQ05=7, EP01-SQ06=6, EP01-SQ07=6, EP01-SQ08=6, EP01-SQ09=6, EP01-SQ10=6, EP01-SQ11=6, EP01-SQ12=7.
- Every row remains `DRAFT_NOT_CONFORMED`. This is a cue assignment proposal, not approval or proof of audio.
- No timecodes are supplied. Sequence windows are guides only; conform to recovered picture and approved voice stems.

## How to use
1. Use the sequence music cue and existing SFX cue references from the parent sheet; do not create substitute source audio.
2. The shot-specific sync design identifies the visible/story event that should lead or stop a sound. It is not a waveform edit instruction until actual footage/audio is available.
3. Keep dialogue/narration stems separate from music and SFX.
4. For each future asset, log source/provider, exact license/terms, attribution, retrieval date, SHA-256, and human review.
5. Measure cue in/out from the approved picture edit. Never derive exact timecodes from the target 17:00 runtime.
6. Listen on iPhone to each cut and the full episode; preserve all intended silence.

## Protected story/sound rules
- SQ01 missing minute: hard sound vacuum at the scripted event; return thinner ambience only after the gap.
- SQ05 recorded Aria clip ends in silence; do not add a reveal hit.
- SQ07 three-stroke mark remains unresolved; do not sonically decode it.
- SQ08 UNKNOWN VOICE remains unidentified; no identity processing or added words.
- SQ09 pulse is three short beats, pause, one longer beat from the actual source only; do not recreate or add an extra beat.
- SQ12 recorded Aria's moving lips have missing audio; do not synthesize dialogue. Final black is one clock tick, final low tone, then silence.
- No unlicensed or unknown-rights music/SFX is accepted. Unknown rights = HOLD.

## Current asset/acceptance status
- Music/SFX assets selected and approved: 0 / 0.
- Actual voice recordings approved and verified: 0 confirmed in this repo.
- Picture binaries in the branch at the source checkpoint: none.
- Cue timing / final mix / loudness / true peak / MP4 / iPhone full-playback: NOT RUN.
- The 74 source tracker rows remain DRAFT. This map does not promote any shot or close any visual-review gate.

## Next critical path
Recover the actual EP01 picture/audio master and panel assets; verify hashes, metadata, full decode, and human playback. Then conform this map to actual shots and approved JP Narrator Studio stems. Keep all rights and creator-approval gates open until evidence is recorded.
