# THE LAST MERIDIAN — EP01 Rebuild & Picture-Body Handoff
Version: 0.1.0
Updated: 2026-12-11 JST
Branch: `feat/ep01-production-foundation`
Status: EDITORIAL PREPARATION UPDATED / SOURCE MEDIA RECOVERY AND FINAL ASSEMBLY OPEN

## 1. Episode identity and delivery target
- Episode: EP01 — THE MISSING MINUTE.
- Screenplay basis: `docs/EPISODES/EP01_SCREENPLAY_v0.2.md`, development draft, not production-locked.
- Target runtime: 17:00; acceptance range 15–18 minutes. Do not pad footage to hit runtime.
- Picture format target: landscape 16:9, 1080p preferred; 720p acceptable for an iPhone-first review export if storage/performance requires it.
- Narrative structure: 12 sequences, SQ01–SQ12.
- Current body is a quality-edited animatic record, not a finished film or release master.

## 2. Verified source-of-truth records
- `production/EP01/EP01_ASSET_RETRIEVAL_INDEX.md`: historical media references and recovery instructions.
- `docs/EP01_QA_REMEDIATION.md`: Q-001–Q-010 defect register and evidence rules.
- `production/edit-cards/EP01_iPhone_remediation_card_v0.1.md`: exact iPhone edit steps.
- `docs/EP01_MUSIC_AMBIENCE_INSERT_PLAN_v0.1.md` and `production/audio/EP01_MUSIC_SFX_CUE_SHEET_v0.1.md`: music/ambience/SFX design only; no final assets are approved.
- `production/narration/EP01_Elliot_HD_recording_script_v0.2.md`: text-only narration recording script, updated to v0.2.1 on 2026-12-11.
- `production/subtitles/EP01_ja_translation_v0.2.md`: Japanese translation draft; not time-synchronized.
- `production/shotlists/EP01_shotlist_v0.2.csv`: 72-shot coverage breakdown, six shots per sequence, derived from screenplay v0.2.0. All rows remain DRAFT pending source-image and continuity review.

## 3. Historical cut identification — not current media availability
- Best-known historical revision: `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4`, approximately 18:02. The historical note says v1 picture was retained and interim ambience level was adjusted. The recorded -28.9 LUFS is not a final mix target.
- Predecessor: `the_last_meridian_ep01_quality_edit_v1.mp4`, approximately 18:02; historical notes report 1280×720, H.264/AAC, full decode and black-frame checks.
- Both MP4 byte streams are absent from the current working session and not stored in this repository. No current checksum, stream probe, decode, listening review, or frame review is claimed.
- Older 834-second animatic and earlier duration checkpoints are superseded by the 18:02 quality-edit records. Do not label them latest.

## 4. Canon and editorial guardrails
- Keep the UNKNOWN VOICE unidentified. Do not assign it to Elian, the Regent, or another character.
- Elian is not physically seen in this episode per screenplay v0.2.0.
- The wrist gesture and three-one pulse remain unresolved clues. NAR-023 is “It had left a trace.”; do not change it to “instruction”.
- Do not invent settlement names, location codes, future date, symbol meaning, or cosmological explanation.
- Aria/Other Aria identity continuity must be clear; do not treat an unapproved generated face as a final character reference.
- The earlier generated opening image with a cliffside city, waterfall, twin moons, or mismatched era is rejected for EP01 canon and must not be reused.
- Generated text/UI/numerals are not trusted. Replace with editor-created, proofread overlays.

## 5. Priority picture-body repair
1. Recover the exact v2 audio-level MP4 (preferred) or newest surviving export. Preserve original; work on a duplicate.
2. Verify SHA-256, duration, frame size/rate, video/audio codecs, stream presence, full decode, and representative frames/audio before editing.
3. Resolve Q-001: replace generated `00:00:60 GAP DETECTED` with neutral editor text `UNACCOUNTED INTERVAL` and, only if needed, `00:01:00`.
4. Resolve Q-002: replace illegible generated city/station text with controlled generic labels only: `RECORDS NAVIGATION STATION`, `SOURCE A`, `SOURCE B`, `SOURCE C`. Do not add new settlement or agency names.
5. Inspect Q-003 at 13:07.96–13:50.41 and Q-004 at 14:31.55–end. These are historical scan positions, not freshly verified. Classify each as INTENTIONAL SILENCE, MISSING AMBIENCE, MISSING DIALOGUE/MUSIC, or SOURCE FILE ISSUE after watching/listening with picture. Never fill silence automatically.
6. Repair character and location continuity against approved references. If references cannot be recovered/approved, mark the affected shot HOLD and use non-identifying inserts rather than inventing faces.
7. Complete picture inserts and shot coverage from the 72-row shotlist. Preserve story causality; no arbitrary repeated stills or empty runtime padding.
8. Add narration only after the selected Elliot HD sample is actually recorded and human-approved through the agreed JP Narrator Studio workflow. The script is not an audio file. The rejected eSpeak sample must not be used.
9. Time Japanese subtitles from approved final audio. Current translation and SRT draft are not synchronized masters.
10. Add only rights-cleared music/SFX with source, license, attribution, download date, file hash, and review state. Keep stems separate.
11. Export a review candidate, then run full decode, audio/video sync, black/freeze scan, subtitle proofreading, loudness/listening review, and full iPhone playback/seek test.
12. Record a new manifest with exact file size, SHA-256, stream metadata, QA results, and human review. Do not overwrite prior revisions.

## 6. Open QA gates
- Q-001 generated timecode correction — OPEN.
- Q-002 generated labels/UI correction — OPEN.
- Q-003 low/silent span classification — OPEN.
- Q-004 near-silent tail classification — OPEN.
- Q-005 character continuity approval — OPEN.
- Q-006 Japanese subtitle proofreading and audio synchronization — OPEN.
- Q-007 approved natural narration — OPEN.
- Q-008 final dialogue/music/ambience/SFX mix — OPEN.
- Q-009 full iPhone playback/seek/sync — OPEN.
- Q-010 rights/provenance/credits — OPEN.

## 7. Current completion statement
Editorial preparation has advanced: screenplay v0.2.0 is the current draft basis, narration line NAR-023 was aligned to the unresolved-clue canon, and a 72-shot sequence coverage list has been added and read back from GitHub. This does NOT mean the MP4 body has been edited or rebuilt. The source MP4 is still missing, no narration or final music assets are present, and all Q-001–Q-010 gates remain open. EP01 remains NOT COMPLETE / NOT RELEASE-READY.

## 8. Next concrete dependency
The single highest-value input is the actual `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4` file. Once available in the working session, perform source verification first and then execute the ordered picture/audio remediation above. No paid services, public release, merge, deploy, or GitHub Actions are part of this handoff.
