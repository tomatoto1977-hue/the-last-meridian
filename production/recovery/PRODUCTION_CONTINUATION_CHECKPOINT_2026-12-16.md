# THE LAST MERIDIAN — Production Continuation Checkpoint
Date: 2026-12-16 JST
Status: RECOVERY / PRE-PRODUCTION / NOT RELEASE-READY
Branch: `feat/ep01-production-foundation`
Parent branch HEAD before this checkpoint: `903ad66b410c49436c7603997b1996af4f843a6b`

## Purpose
Add a current, evidence-based production checkpoint after rereading the current branch, the EP02 Notion production packet and attached recovery indexes. This is additive: no prior master, source, screenplay, asset register, or checkpoint is replaced.

## Current verified repository state
- EP01 recovery matrix: `production/EP01/EP01_74SHOT_MEDIA_RECOVERY_MATRIX_v0.1.csv`, 74 shot rows. All 74 rows currently say no media binary in the branch tree, creative acceptance HOLD, rights UNVERIFIED, and NOT_ELIGIBLE_FOR_MASTER. The panel-asset marker is not binary verification.
- EP02: 61 planned shots / 12 sequences / 1,020-second planning target. The r01 acceptance matrix records 12 representative sequence candidates and 49/61 individual shot previews unverified. All candidates remain unapproved; no rights/provenance clearance or creator approval is inferred. The v0.6 structural animatic is historically verified at 67.708333 seconds, 1920x1080, 24fps, silent, SHA-256 `ef18ccf3d19fd495761882d92cae16c7aa48819d9634373e93604af5b6bb3c62`; its actual binary is not present in the current branch/runtime.
- EP02 sound: 24 narration + 38 dialogue cue IDs (62 total), sequence-level inventories only. No approved recordings, measured cue timings, final mix or full-length picture master are verified.
- EP03: current r01 acceptance matrix contains 48 planned shot IDs (12 sequences × 4). All 48 are NOT RECEIVED / HOLD. The 61-shot map and sound-conform map are planning aids, not proof of media or timed mix. Screenplay and Japanese translation remain drafts.
- EP01 audio: the 74-shot sound-conform map is explicitly draft/not timed/not approved. Its cue sheet selects no actual music/SFX assets; rights, voice stems, final mix and iPhone full-playback remain open.
- EP01 historical latest edit remains `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4`, approximately 18:02, but the binary is not recovered and historical loudness figures are not remeasured here.
- JP Narrator Studio pack 5/6 historical checks and pack 6 iPhone playback report are recorded in the recovery protocol. Pack 6 exact voice ID, source-text hash, WAV SHA-256, credit wording and EP01 cue mapping remain unknown. Do not infer a voice ID or treat playback as casting approval.
- Current branch HEAD at the time of this checkpoint: `903ad66b410c49436c7603997b1996af4f843a6b`. No GitHub Actions, merge, deploy, publication, paid generation or credential use.

## Canon / casting controls
- Follow `docs/SERIES_BIBLE.md`, the current episode screenplays and current edit blueprints; older superseded EP02 train/Elian/first-city proposal text is not production authority.
- EP02 remains the sealed records annex / same corridor / stopped-time zone story with Aria and Nova only. No train, station, Elian, invented city or extra character.
- EP03's seven settlements remain unnamed and visually undefined; the mark remains obscured/incomplete; the center stays blank and does not imply an eighth settlement.
- Nova's age, face, build, costume, origin and voice remain unapproved; UNKNOWN VOICE remains unidentified.
- EP01 voice authority is Voice Bible v0.2, CASTING DESIGN ONLY / NOT CAST-LOCKED. Elliot HD is withdrawn and must never be reused. No EP01 role assignment or final voice is inferred from historical test playback.
- No shared series visual look, LUT, lens, grain, lighting or subtitle typeface is locked until the actual EP01 master/reference frames are recovered and approved.

## Critical path — next work in dependency order
1. **Preserve and recover source binaries.** Search only exact known archive/media names in existing user-authorized Notion attachments, Library, current conversation files and GitHub. Keep source ZIPs immutable; record bytes and SHA-256. Do not reuse historical sandbox paths or rebuild a purported master from a filename, index or screenshot.
2. **Recover EP01 v2 and its source frames.** This is the prerequisite for the shared visual reference and sound-motif extraction. Verify actual file metadata, full decode, representative frames and audio playback before changing the edit.
3. **Resolve the narration package provenance.** Locate the actual pack 6 ZIP/audio or a durable original attachment; extract and verify the exact manifest, WAV hash, source text, voice ID and credits. Until then pack 6 remains a historically tested but production-unmapped audio deliverable.
4. **EP01 picture remediation.** Use the existing 74-shot matrix and iPhone remediation card only after the real source master and panels are available. Resolve Q-001–Q-010 against actual footage; keep NAR/DLG/MUS/SFX separate. No new mix timing may be fabricated from guide windows.
5. **EP02 assembly.** Recover v0.6 and the 12 sequence previews; preserve their exact historical hashes. Then generate/recover the 49 missing shot assets from the existing prompt pack, one shot at a time, with provenance, rights, hash, action proof and creator review. SQ03 paper-boundary and SQ04 two-washer actions require visible before/action/after evidence, not stills or zooms.
6. **EP03 coverage.** Use the existing 48-shot acceptance matrix and prompt pack; recover/generate candidates only against the current screenplay and continuity rules. No invented city names, mark completion, map, coordinates or extra settlement.
7. **Only after asset and voice gates pass:** conform real picture/audio, subtitle timing, music/SFX rights, full-length runtime, full decode, loudness/true peak and complete iPhone playback. Creator approval remains separate from technical QA; publication approval is not granted.

## iPhone-first execution boundary
- Use the iPhone Files app to preserve an original archive and make a separate working copy.
- Use VLLO or an existing free workflow only after source assets are available; no paid credits, new subscription or upgrade.
- Do not ask the user to repeat files already historically inspected; continue searching existing connected stores first. If an original is absent from all accessible stores, report exactly which binary is missing and why a true master cannot be assembled without it.
- Never overwrite an earlier revision. A text index is not a binary backup.
- No auto-post, credential use, payment, deployment, merge, GitHub Actions or public release without explicit approval.

## Current completion verdict
- EP01: NOT COMPLETE — historical edit identified, binary unrecovered; 74/74 shot media rows HOLD.
- EP02: NOT COMPLETE — planning package and historical silent animatic metadata exist; no verified current binary, no approved shots, no approved voice, no full edit.
- EP03: NOT COMPLETE — 48/48 shot assets NOT RECEIVED / HOLD; no approved voice, no full edit.
- Three-episode package: NOT RELEASE-READY.
- No new media binary was generated in this checkpoint.

## Evidence sources
- `production/recovery/MASTER_RECOVERY_AND_READBACK_PROTOCOL_2026-12-16.md`
- `production/EP01/EP01_74SHOT_MEDIA_RECOVERY_MATRIX_v0.1.csv`
- `production/qa/EP02_61_SHOT_ASSET_ACCEPTANCE_MATRIX_r01.md`
- `production/edit-plans/EP02_IPHONE_ASSEMBLY_EXECUTION_PACK_v0.5.md`
- `production/qa/EP03_48_SHOT_ASSET_ACCEPTANCE_MATRIX_r01.md`
- `production/audio/EP01_74SHOT_SOUND_CUE_CONFORM_MAP_NOTES_v0.1.md`
- `production/audio/EP02_61SHOT_SOUND_CUE_CONFORM_MAP_NOTES_v0.1.md`
- `production/audio/EP03_61SHOT_SOUND_CUE_CONFORM_MAP_NOTES_v0.1.md`
- Notion: EP02 12-sequence production packet (2026-12-11); Master Recovery Index (2026-12-11); Master Recovery v0.2.2; EP02 Assembly Runbook v0.3; EP02 media recovery v0.4.
