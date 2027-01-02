# JP Narrator Studio ↔ THE LAST MERIDIAN Integration Handoff
Version: 0.1.0
Date: 2027-01-02 JST
Status: IMPLEMENTATION SPEC / NO APP CODE OR PRODUCTION AUDIO CHANGED

## Purpose
Use the existing iPhone Safari JP Narrator Studio as the narration/dialogue rendering workstation for THE LAST MERIDIAN. Keep each project's source script and cue sheets canonical in this repository. Exchange files through iPhone Files using the Studio's existing ZIP export/import workflow. No cloud API, new hosting, paid service, or automatic publishing is required.

## Verified source baseline
- THE LAST MERIDIAN repository: tomatoto1977-hue/the-last-meridian
- Source branch at integration-spec creation: feat/ep01-production-foundation
- Source HEAD: 1c978a77c07a81fde09e593c67e4fe64f2b71beb
- EP01 cue sheet: production/audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r04_BRYONY_NARRATOR.md
- EP01 production cue manifest: production/audio/EP01_PRODUCTION_CUE_MANIFEST_v1.0.json
- EP02 cue sheet: production/audio/EP02_NARRATION_CUE_SHEET_v0.1.md
- EP03 cue sheet: production/audio/EP03_NARRATION_CUE_SHEET_v0.1.md
- JP Narrator Studio Production URL: https://jp-narrator-studio-safari.onrender.com/
- JP Narrator Studio repository: https://github.com/tomatoto1977-hue/jp-narrator-studio-safari
- Studio current main baseline observed: 74bd88e2c33da932e218859e8d36695e75832c32 (PR #75/#76 merged)
- Existing export package supports combined.wav, subtitles.srt, script.txt, manifest.json, CREDIT.txt. It is a portable handoff package, not a direct cross-app API.

## Architecture
1. Keep canonical screenplay and cue text in THE LAST MERIDIAN GitHub repository.
2. Prepare one Studio project per episode + role/voice batch. This is required because the current multi-clip generation applies the selected voice to all clips in that generation batch; do not mix narrator and character roles in one batch.
3. Create one clip per cue, in exact cue order. Put the exact cue ID in the clip title/name where possible; preserve source text byte-for-byte except line-ending normalization.
4. Generate only with the creator-approved voice for that role and episode. Never silently substitute a voice.
5. Listen to every clip and compare it with the source cue text. Mark each cue reviewed only after listening.
6. Export the Studio ZIP to iPhone Files. Keep the ZIP unchanged as the original handoff artifact.
7. Import/extract the package into the picture/audio edit workflow. Match each cue ID to the shot/sequence map; do not infer cue timing from script length.
8. Rebuild episode SRT from approved audio timing. Studio subtitle timing is estimated and must not be treated as final speech alignment.
9. Keep narration, character dialogue, room tone, music, ambience and SFX as separate stems. Do not bake music/SFX into narration.
10. Record exact model/runtime/voice IDs, license notices, source screenplay/cue revision, export hash and human listening decision in the episode manifest.

## Episode and voice boundaries
### EP01 — THE MISSING MINUTE
- Narrator: creator-approved Phonon 31m Bryony; exact voice ID in the current production manifest is gfP44RlHwr2kEwk7. Use the exact selected Studio catalog ID only after confirming it matches the recorded runtime catalog entry.
- ARIA dialogue: Kokoro Heart / af_heart, separate batch from narrator.
- UNKNOWN VOICE: SOURCE_AUDIO_ONLY. Do not synthesize or assign a voice.
- Exact source cues: NAR-001–NAR-030 and DLG-ARIA-001–008 plus DLG-UNKNOWN-001–003. Use the r04 cue sheet; the manifest records the UNKNOWN VOICE policy.
- The historical Bryony long-form test WAV is not an EP01 production take. Generate from exact cue text.
- Voice/model/runtime rights and required notices must be rechecked for the actual export. Do not claim blanket commercial clearance.

### EP02 and EP03
- Each has 24 narration cues in its current v0.1 cue sheet.
- Voice assignments are not locked by the EP01-only Bryony decision. Do not carry Bryony forward automatically.
- Keep dialogue on a separate role/voice batch once an approved voice mapping exists.
- Their cue sheets are recording preparation only; no narration audio or measured timings are established by those documents.

## File naming
- Original Studio archive: TLM_EP01_NARRATOR_BRYONY_YYYYMMDD_r01.zip
- Extracted combined stem: EP01_NARRATOR_BRYONY_combined_r01.wav
- Individual cue stem (when available): EP01_NAR-001_BRYONY_take01.wav
- Character stem: EP01_DLG-ARIA-001_HEART_take01.wav
- Subtitle review copy: EP01_ja_audio_conformed_r01.srt
- Never overwrite a prior take. Increment r02/r03 for revisions.

## Acceptance gates
A. Source integrity: episode, source screenplay revision/hash, cue IDs/count and exact cue text match.
B. Voice integrity: actual engine, model/runtime, catalog revision, voice ID and role mapping captured.
C. Audio integrity: WAV is readable; sample rate/channels/bit depth/duration captured; no clipping, truncation or synthesis artifacts.
D. Human review: every cue listened to; pronunciation, performance and text match approved.
E. Timing: measured/edited against approved audio; Studio estimated SRT is marked provisional until conformed.
F. Rights: applicable model, runtime, voice asset and third-party notices recorded; commercial-use hold respected.
G. Delivery: ZIP CRC/integrity and file hashes verified; original ZIP retained in iPhone Files.
H. Picture integration: cues mapped to sequences/shots; silence and pauses preserved; music/SFX remain separate.
I. Publication: no publication or external posting without explicit human approval.

## Current limitations
- There is no direct Studio ↔ THE LAST MERIDIAN API integration in the verified baseline.
- Current workflow is iPhone Files ZIP handoff, not automatic cloud sync.
- Studio projects are browser-local (IndexedDB); export ZIP is the portable backup.
- Current Phonon multi-clip generation applies one selected voice to the whole generation batch. Use separate role/voice batches.
- SRT timing is estimated, not word-level ASR or measured speech alignment.
- Studio export manifest/CREDIT records must be preserved; do not rewrite them as if they were independently verified.
- Do not add a new server, credentials, API costs, GitHub Actions, merge, Production deploy or auto-publishing as part of this integration.

## First execution order
1. EP01 narrator batch NAR-001–030 using the approved Bryony mapping.
2. EP01 ARIA dialogue batch DLG-ARIA-001–008 using Heart/af_heart, separately.
3. Do not synthesize UNKNOWN VOICE cues.
4. Verify both exported ZIPs and record per-cue listening and provenance.
5. Conform Japanese subtitles against approved takes.
6. Only after EP01 acceptance, apply the same transport/manifest workflow to EP02 and EP03 after creator voice mapping is decided.

## Status
This document defines the first interoperable handoff contract. It does not claim that any new audio has been generated, that the two apps exchange data automatically, or that EP01 is complete. App source, Production deployment, GitHub Actions and public release were not changed.
