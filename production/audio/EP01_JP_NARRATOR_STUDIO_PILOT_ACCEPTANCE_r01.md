# EP01 — JP Narrator Studio pilot acceptance sheet r01

Date: 2026-12-15 JST
Project: THE LAST MERIDIAN
Status: HOLD — CURRENT REPOSITORY SCREENPLAY IS A DEVELOPMENT DRAFT; NO AUDIO GENERATED.

## Authority and scope

- JP Narrator Studio is the approved narration-generation environment for this project.
- The creator-approved EP01 screenplay and its existing narration cues remain the sole authority for spoken wording and order. The currently located repository copy EP01_SCREENPLAY_v0.2.md is explicitly DRAFT / NOT PRODUCTION-LOCKED and cannot pass this gate until the creator approves the wording.
- Do not paraphrase, translate, shorten, or invent a line for the test. After creator approval of the source wording, select one short, contiguous narration passage and record its exact source file, version, line/beat ID, and text hash in the test manifest. Before that approval, only the separately labelled exploratory source card may be used for engine/performance checks; never use it for picture edit.
- The first pilot is a voice-quality and export test only. It does not approve the voice for the episode, lock the mix, or authorize publication.
- Existing sound policy remains unchanged. Do not auto-select a replacement voice or introduce a new musical/sound signature.

## Voice selection and rights gate

- Elliot HD is withdrawn by creator direction and is not a candidate. Do not reintroduce it. Casting restarts from zero using the current Voice Bible; no voice ID is selected.
- Do not assume the voice's license, commercial-use scope, attribution text, or export rights. Record the Studio's current primary-source license terms, retrieval date, exact voice/model name and ID, and required credit wording.
- If license or credit evidence is unavailable or ambiguous, stop before generation/export and mark RIGHTS HOLD.
- No paid model, upgrade, external credential, or paid API path without separate explicit approval.

## Pilot procedure

1. Open JP Narrator Studio on iPhone Safari/PWA using the normal user-controlled workflow.
2. Import/paste only the exact short EP01 narration passage selected from the locked screenplay.
3. Confirm language/accent, voice identity, voice ID, pronunciation dictionary, and generation settings. Preserve established project voice direction; do not change the voice policy.
4. Generate one short test take. Do not batch-generate episode lines.
5. Listen to the entire test on iPhone. Check intelligibility, natural English pronunciation, proper nouns, stress, pacing, pauses, artifacts, clipping, noise, and sentence ending.
6. If pronunciation is wrong, make a logged dictionary/text pronunciation correction only when it preserves the exact spoken words. Do not silently rewrite the screenplay.
7. Export the approved candidate as WAV only after the listener explicitly accepts that take. Keep the original generated take and any rejected take clearly separated; never overwrite source evidence.
8. Export/retain the matching script, SRT (if generated), manifest, and credit/license record. Confirm the export package opens and all referenced files are present.
9. Record the listener's explicit decision: PASS / REVISE / REJECT. Only PASS may be considered for later editorial sync; final episode use still requires creator approval.

## Required pilot manifest

| Field | Required value |
|---|---|
| project / episode | THE LAST MERIDIAN / EP01 |
| screenplay | exact approved filename and version |
| narration cue | exact line/beat ID(s) |
| source text | exact text; no paraphrase |
| source text SHA-256 | computed from exported UTF-8 text |
| studio version | exact displayed version/build |
| voice | exact displayed name and voice ID |
| language / accent | exact selected values |
| engine / model | exact displayed name/version, if exposed |
| generation settings | all non-default settings; otherwise state defaults |
| generated audio | WAV filename, duration, sample rate, channels, bit depth |
| audio SHA-256 | computed after export |
| license evidence | primary-source URL/title, checked date, applicable terms |
| credit | exact required attribution text, or "none stated" with evidence |
| review | reviewer, device, date, PASS / REVISE / REJECT, notes |
| related exports | script, SRT, manifest, credit file |

## Acceptance gates

- [ ] Creator has approved the exact EP01 screenplay wording; source passage is copied verbatim from that approved version.
- [ ] Voice identity and ID are captured; no substitute voice was selected.
- [ ] License and attribution are supported by current primary-source evidence.
- [ ] Entire short take was listened to on iPhone.
- [ ] English pronunciation and proper nouns are intelligible and correct.
- [ ] No clipping, truncation, unexplained noise, or malformed ending.
- [ ] WAV export opens and its technical properties are recorded.
- [ ] Script/SRT/manifest/credit records correspond to the same take.
- [ ] Audio hash and source-text hash are recorded.
- [ ] Explicit listener decision is recorded.

## Hold conditions

Any missing creator-approved source text, uncertain voice identity, unverified license/credit, failed listen-through, or missing export evidence keeps the pilot at HOLD. The currently located EP01 screenplay v0.2.0 is a development draft, so production narration remains on HOLD. A successful Studio operation alone is not a creative approval.

## Expansion rule

Only after the EP01 pilot receives PASS and creator approval may the same approved workflow be applied to remaining EP01 cues. EP02/EP03 are separate batches and require their own exact script/cue verification, voice/license checks, listening review, and approval. EP03 currently remains a development draft; its 24 narration IDs are not authorization to synthesize.

## Current completion truth

This sheet is an acceptance protocol, not an audio artifact. No narration was generated or approved by creating it. Direct automatic integration between JP Narrator Studio and the picture-editing workflow remains unverified; use explicit export/import and manifest evidence until an end-to-end test proves otherwise.
