# THE LAST MERIDIAN — EP01–EP03 Critical Path Checkpoint
Date: 2026-12-16 JST
Revision: v0.1
Status: PRODUCTION PREPARATION / MEDIA AND CREATIVE ACCEPTANCE HOLD
Repository: tomatoto1977-hue/the-last-meridian
Branch: feat/ep01-production-foundation
Parent checkpoint: production/recovery/MASTER_RECOVERY_AND_READBACK_PROTOCOL_2026-12-16.md
Purpose: Additive execution checkpoint. Does not replace any screenplay, shot map, cue sheet, acceptance matrix, or prior recovery package.

## 1. Evidence baseline re-read

- Current branch HEAD at checkpoint preparation: 903ad66b410c49436c7603997b1996af4f843a6b.
- Series Bible: docs/SERIES_BIBLE.md, blob 92c1da87d33dc96217dfafaad69bddfe675ee696. Canon foundation remains pending creator review.
- EP02 screenplay: docs/EPISODES/EP02_SCREENPLAY_v0.1.md, blob ba6e3af2699c74e681f1b08376bf44b6e9920b75; development draft, not production-locked.
- EP03 screenplay: docs/EPISODES/EP03_SCREENPLAY_v0.1.md, blob 9fc180dcdfc847c7cf0000e50cfce16ea364d0a3; development draft, not production-locked.
- EP03 48-shot still prompt pack: production/prompts/EP03_48_SHOT_STILL_PROMPT_PACK_r01.md, blob c5844a6eb7c9d889147508a0ecfcf647c6b8ed4e; prompt text only, no images generated.
- EP03 coverage map: production/shotlists/EP03_48_SHOT_COVERAGE_MAP_r01.md, blob e4005b3ef9f33c29d5fff1a8250a469c11bbcbc7.
- EP03 picture edit blueprint: production/edit-plans/EP03_picture_edit_blueprint_v0.1.md, blob f1d1c33ab0fe8081575d9c2eed9b82c9a1a55c69.
- EP01 74-shot media recovery matrix: production/EP01/EP01_74SHOT_MEDIA_RECOVERY_MATRIX_v0.1.csv, blob 474bd94ff1a934d61f853ec3bb3ccd2550d3cea2.
- EP02 61-shot acceptance matrix: production/qa/EP02_61_SHOT_ASSET_ACCEPTANCE_MATRIX_r01.md, blob 8fb641dfb745b79712c1e9de7c7460289cc151d4.
- EP03 48-shot acceptance matrix: production/qa/EP03_48_SHOT_ASSET_ACCEPTANCE_MATRIX_r01.md, blob b6be6eb01a0f05a93745d4f228ea565904c7805f.
- EP02 iPhone assembly pack v0.5 and runbook v0.4 remain execution instructions only, not an assembled episode.

## 2. Episode status — do not overstate completion

| Episode | Planning / coverage | Current media evidence | Audio / edit | Gate |
|---|---|---|---|---|
| EP01 — THE MISSING MINUTE | 74 shot IDs; v0.2/v0.3 shotlists and sound cue map | 74/74 recovery rows report no media binary in current branch; historic best-known quality edit v2 is approx. 18:02 but bytes are unavailable | pack 6 narration export historically played audibly on iPhone; voice ID, source-text hash, WAV hash and cue mapping are not established; no final voice/cast approval, licensed music/SFX or final mix | HOLD |
| EP02 — THE GIRL OUTSIDE TIME | 12 sequences / 61 planned shots / 17:00 planning allocation | 12 representative sequence candidates recorded historically; 49/61 individual shot previews unverified; v0.6 silent animatic is historical metadata only and its binary is not in current branch | 24 narration + 38 dialogue cue IDs; no approved recordings, measured cue sync, final subtitles or mix | HOLD |
| EP03 — SEVEN CITIES | 12 sequences / 48 planned shots; 48 still prompts | 48/48 acceptance rows are NOT RECEIVED / HOLD; prompt pack exists but no image assets have been generated/accepted | 24 narration + 37 dialogue cue IDs in draft; no approved recordings, measured sync, final subtitles or mix | HOLD |

## 3. Protected continuity and casting constraints

- EP02 is the sealed records annex / same corridor / stopped-time zone story with Aria and Nova only. No train, Elian, station, first-city arrival or invented geography.
- EP03 has seven independent records/settlements; settlement names and architecture remain undefined. The repeated mark stays obscured and incomplete. The seven-position board is evidence comparison, not a map; its center remains blank and does not establish an eighth city.
- No character face, age, body, costume, origin or voice is to be locked without creator-approved references. Use cropped hands, backs, anonymous silhouettes and over-shoulder framing where appropriate.
- EP01 visual master must be recovered before locking series-wide palette, grade, lens, grain, lighting or shared look.
- Voice Bible v0.2 is CASTING DESIGN / NOT CAST-LOCKED. Elliot HD is withdrawn and must never be reintroduced. Do not infer a narrator/character voice ID from an unrelated audio test. Aria, Unknown Voice and external Narrator remain distinct roles; Recorded Aria is silent in EP01. No EP01 Nova/Elian/Regent lines.
- All audio assets remain separate stems; preserve intentional silence. Unknown rights or missing credit evidence = HOLD.

## 4. Critical path — execution order

1. **Binary recovery first.** Search the user-controlled iPhone Files/iCloud Drive and original export/download locations for the exact EP01 quality-edit v2, EP01 source panels, EP02 v0.6 master and sequence previews, EP03 any existing stills, plus the dated recovery ZIPs. Preserve originals; create a separate working copy. A text index, filename or historical SHA is not the binary.
2. **Verify recovered files before editing.** Record exact filename, bytes, SHA-256, container/codec, dimensions, fps, duration, streams, full decode and iPhone playback. Reconcile every source to the existing shot/asset registers. Do not overwrite previous revisions.
3. **EP01 picture remediation.** Once the exact v2 and panel assets are present, resolve Q-001–Q-010 against the actual picture, compare shot continuity, and preserve the existing 18:02 historical cut as a separate checkpoint. No silent reconstruction from storyboard markers.
4. **EP01 narrator pilot.** Reconfirm the exact creator-approved screenplay passage and exact Studio voice ID/model/build, current license and attribution. The historical pack 6 playback is not enough to establish these fields. Keep the pilot exploratory until the exact take is listened to and explicitly approved.
5. **EP02 visual assembly.** Recover the 12 representative previews and v0.6 silent animatic, then produce/recover the 49 missing shot assets from the existing r01 ledger and v0.5 prompt pack. SQ03 paper-boundary motion and SQ04 two distinct washer outcomes require visible action proof; a still or optical zoom cannot pass.
6. **EP03 still production.** Use the existing r01 prompts one shot at a time, starting with static evidence compositions. Maintain WORKROOM-A/BOARD-A continuity and all MARK-HOLD restrictions. Do not claim the 48-shot pack is produced merely because prompts exist. Every new still needs provenance, terms, exact source filename, dimensions, SHA-256, continuity review and creator review.
7. **Audio and subtitles.** Only after screenplay wording and role/cast are approved, generate short approved pilots, then stems. Measure cue in/out against actual picture; do not use target sequence windows as real sync. Finalize Japanese subtitle timing only against approved audio and measured edit.
8. **Assembly and release QA.** Export new revision only after all picture/audio inputs pass. Verify complete decode, runtime, dimensions/fps, streams, audio intelligibility/loudness/true peak, subtitle legibility/sync, continuity, rights, iPhone full playback and exact hash. Creator's explicit review and separate publication approval remain mandatory.

## 5. Immediate next work that can proceed without master binaries

- Continue text-only cross-check of EP01 74-shot remediation notes against the current screenplay and sound cue map; keep all panel claims marked as tracker-only until bytes are present.
- Prepare EP03's first four SQ01 source stills as individual review candidates from the existing r01 prompts only after checking each prompt against the screenplay and global negative prompt. Do not treat them as canonical look references.
- Reconcile EP02's 61-shot execution ledger against the acceptance matrix, preserving its 12 representative candidates and 49 unverified individual previews as separate states.
- Maintain a source pointer register for each recovered or newly generated binary; no historical /mnt/data path is valid evidence in a later session.

## 6. Explicit non-actions

No paid generation or services, credentials, deployment, merge, GitHub Actions, automatic posting, public release, destructive overwrite, or changes to shared permissions. No voice cast lock, story canon lock, rights clearance, or creator approval is inferred.

## 7. Acceptance truth

At this checkpoint, EP01, EP02 and EP03 are NOT finished films and are NOT release-ready. The package records a verified text-based execution path and current holds; it does not create or restore any missing video/audio/image binary.
