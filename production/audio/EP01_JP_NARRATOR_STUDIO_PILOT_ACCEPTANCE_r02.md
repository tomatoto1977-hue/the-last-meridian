# EP01 — JP Narrator Studio pilot acceptance sheet r02
Date: 2026-12-28 JST
Project: THE LAST MERIDIAN
Status: HOLD — CURRENT SCREENPLAY IS A DEVELOPMENT DRAFT; NO PILOT AUDIO GENERATED IN THIS REVISION.

## Authority and scope
- Current EP01 screenplay: `docs/EPISODES/EP01_SCREENPLAY_v0.4.1_SERIES_ALIGNED_VOICE_HOLD.md`.
- Current cue source: `production/audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r03_v0.4.1.md` (30 narration cues + 11 dialogue cues).
- Both are development/pre-production materials, not production-locked or approved for recording.
- The screenplay's canon/invention notice states that specific dialogue, the records station, evidence test, symbol, warning and final record anomaly are proposed scene material for creator review. Do not treat the version number alone as creator approval.
- Older pilot references to screenplay v0.2.0 / EP01_SCREENPLAY_v0.2.md and cue sheet r01 are stale. This r02 supersedes those references for future EP01 pilot preparation only.
- The pilot is a short voice-quality/export test; it does not cast a voice, approve the full episode, lock the mix, or authorize publication.
- Elliot HD is withdrawn and prohibited as a candidate.

## Mandatory pre-generation gate
1. Obtain explicit creator approval of the exact EP01 screenplay revision and wording.
2. Select one short contiguous narration passage copied verbatim from that approved source.
3. Record exact source path, revision, cue ID(s), UTF-8 text and SHA-256.
4. Verify current JP Narrator Studio build and exact engine/model/voice asset/dependency terms from primary sources, including attribution and commercial-use scope.
5. Confirm a no-cost path. If any rights, credit or cost detail is unclear, stop at HOLD.
No generation is authorized by this checklist alone.

## Pilot procedure after the gates pass
1. Open JP Narrator Studio on iPhone Safari/PWA using the normal user-controlled workflow.
2. Paste only the approved exact short passage.
3. Record Studio build, engine/model/version, voice name/ID, language/accent and all generation settings.
4. Render a short audition only. Do not batch-generate episode cues.
5. Listen to the entire take on iPhone; assess intelligibility, natural English, proper nouns, stress, pacing, pauses, artifacts, clipping, noise and sentence ending.
6. Make pronunciation adjustments only when they preserve exact spoken words; log all settings and dictionary changes.
7. Export WAV only after the user explicitly accepts the take. Preserve rejected takes separately; never overwrite evidence.
8. Verify package contents and record matching script, SRT (if generated), manifest, credit/license record, source-text hash and audio hash.
9. Record explicit PASS / REVISE / REJECT. A pilot PASS is not final episode-use approval; picture-edit use requires separate explicit creator approval.

## Required manifest
| Field | Required value |
|---|---|
| project / episode | THE LAST MERIDIAN / EP01 |
| screenplay | exact approved filename and version |
| narration cue | exact line/beat ID(s) |
| source text | exact verbatim text |
| source text SHA-256 | hash of exported UTF-8 text |
| studio version | displayed version/build |
| voice | exact displayed name and voice ID |
| language / accent | exact values |
| engine / model | exact name/version, if exposed |
| generation settings | all non-default settings or state defaults |
| generated audio | WAV filename, duration, sample rate, channels, bit depth |
| audio SHA-256 | hash after export |
| license evidence | primary-source URL/title, date checked, applicable terms |
| credit | exact attribution or “none stated” with evidence |
| review | reviewer, device, date, decision and notes |
| related exports | script, SRT, manifest, credit file |

## Acceptance checklist
- [ ] Exact screenplay revision and wording explicitly approved by creator.
- [ ] Pilot passage copied verbatim from approved source; cue IDs and text hash recorded.
- [ ] Exact voice ID captured; no substitute voice selected.
- [ ] Model, voice asset and dependency rights/attribution supported by current primary-source evidence.
- [ ] No-cost route confirmed.
- [ ] Entire take listened to on iPhone.
- [ ] Pronunciation and proper nouns intelligible and correct.
- [ ] No clipping, truncation, unexplained noise or malformed ending.
- [ ] WAV opens; technical properties recorded.
- [ ] Script/SRT/manifest/credit correspond to same take.
- [ ] Audio hash and source-text hash recorded.
- [ ] Explicit PASS / REVISE / REJECT recorded.

## Hold conditions
Any missing source approval, uncertain voice identity, unverified license/credit, unconfirmed cost, failed listen-through, or missing export evidence keeps the pilot at HOLD. A successful Studio operation alone is not creative approval.

## Expansion rule
Only after pilot PASS and separate creator approval may the same workflow be applied to remaining EP01 cues. EP02 and EP03 are separate production batches and require their own source/cue verification, rights checks, listening review and approval. No episode batch generation is authorized by this pilot sheet.

## Current completion truth
This is an acceptance protocol, not an audio artifact. No narration was generated or approved by creating it. The Studio UI/build was not retested in this pass; automatic integration with picture editing remains unverified. Use explicit export/import and manifest evidence until an end-to-end test proves otherwise.
