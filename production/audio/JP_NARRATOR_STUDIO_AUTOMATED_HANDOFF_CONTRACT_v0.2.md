# JP Narrator Studio ↔ THE LAST MERIDIAN Automated Audio Handoff Contract v0.2

Date: 2027-01-02 JST
Status: DESIGN / IMPLEMENTATION NOT PRESENT
Repository: tomatoto1977-hue/the-last-meridian
Working branch: feat/jp-narrator-studio-episode-handoff-20270102

## 1. Goal

Remove repeated manual cue-by-cue preparation from the iPhone workflow. The target is a controlled episode handoff: source cue manifest → eligible synthesis adapter → immutable audio takes and provenance → subtitle conform → human review. This document is a contract for a future implementation; it does not claim that the Studio currently exposes an API or that automatic exchange is live.

## 2. Non-negotiable release and rights policy

**Commercial-use eligibility is fail-closed.** A voice may enter the production allowlist only when all of the following are recorded and verified for the exact assets and versions actually used:

- model/weights licence and any model-card restrictions;
- runtime/package licence and exact version;
- voice asset / embedding / catalogue licence and exact revision;
- required attribution, notices, redistribution and output-use conditions;
- evidence URL, retrieval date, reviewer, and a short decision rationale.

A permissive model licence alone does not clear a voice asset or runtime. Missing, ambiguous, stale, non-commercial, or mismatched evidence means HOLD_NOT_ELIGIBLE. Never infer commercial permission from a provider's general marketing page or from a previous manifest label. The prior rights review recorded the exact Phonon 31M, voice catalogue and phonon-tts runtime licences as commercial-use eligible; packaging/NOTICE inclusion remains a separate delivery check and must not be misreported as a missing commercial grant.

Current EP01 treatment:
- Phonon 31M / Bryony: **COMMERCIAL-USE CLEARED** in the prior rights review: model `gradium/phonon-31m-en` revision `92741c5b07d085ff840e26fea8ce43110b87852f` (Apache-2.0); voice catalogue `gradium/phonon-voices` revision `0ee17205...` (Apache-2.0); runtime `phonon-tts@0.10.2` (MIT OR Apache-2.0); approved voice ID `gfP44RlHwr2kEwk7`. Keep the licence/NOTICE and attribution files in the distributable package and verify their presence as a packaging gate; this is not a reason to put the commercial permission itself on hold. Do not substitute the older catalogue revision `da6c9ec0...` recorded in the first draft manifest without checking the actual deployed revision.
- Kokoro Heart (af_heart): **HOLD pending exact runtime/model/voice asset and permission-email evidence.** Do not synthesize EP01 ARIA until clearance is recorded.
- UNKNOWN VOICE: SOURCE_AUDIO_ONLY; never synthesize, clone, or assign a substitute voice.
- Any other voice: not eligible unless separately entered in the allowlist with evidence.

The allowlist is an explicit versioned file. No default voice, automatic fallback, or silent substitution is permitted. If a requested voice is not allowlisted, stop before synthesis and return the missing evidence fields.

## 3. Target architecture

1. **Source adapter** reads the canonical episode cue sheet and screenplay revision from GitHub. It verifies source path, blob SHA, cue IDs, exact text, role, sequence, and language.
2. **Rights gate** resolves engine, model revision, runtime version, voice ID, and asset/catalogue revision against the approved allowlist. Any mismatch blocks the batch.
3. **Synthesis adapter** invokes only an already available, no-cost, rights-cleared local/browser or existing Studio engine. No new paid API, server, credentials, or provider account is assumed.
4. **Artifact writer** saves each cue take without overwriting earlier takes, plus combined WAV, provisional subtitle file, manifest, and required notices/credits.
5. **Conformer** measures actual audio durations and updates SRT timing from approved takes. Estimated Studio timestamps remain provisional until conformed.
6. **Review gate** presents cue-by-cue playback and source text on iPhone. A human explicitly approves each take and the episode mix.
7. **Export** packages WAV, SRT, source script, manifest, credits/licence notices, and checksums into a ZIP for iPhone Files. Publication remains a separate manual action requiring approval.

## 4. Interface contract (future; not an existing endpoint)

A future adapter should accept a job equivalent to:

- job_id, episode_id, source_revision, source_blob_sha
- batch_id, role, language
- ordered cues: cue_id, sequence, exact_text, direction
- exact engine/model/runtime/voice identifiers and revisions
- rights_allowlist_version

It should return per cue:
- cue_id, status, take_path, audio_sha256, duration_ms
- actual engine/model/runtime/voice identifiers and revisions
- notices/credit references
- structured error code when blocked or failed

Required idempotency: the same job and source revision must not overwrite a previous take. New attempts create take02, take03, etc. A source-text or voice change creates a new job revision. Partial failure must preserve successful takes and identify failed cues; it must not silently retry with a different voice.

## 5. Artifact layout

Recommended package layout:

- audio/<episode>/<role>/<cue_id>_<voice>_takeNN.wav
- audio/<episode>/<episode>_<role>_combined_takeNN.wav
- subtitles/<episode>_ja_audio_conformed_takeNN.srt
- manifests/<episode>_<batch_id>_takeNN.json
- CREDIT.txt and original licence/notice files where redistribution is permitted
- SHA256SUMS.txt

Never replace the source screenplay, source cue sheet, previous take, or original Studio export. Keep a provenance link from every output to its exact source cue and synthesis configuration.

## 6. iPhone operator flow

1. Open the episode handoff in Safari.
2. Choose the prepared role batch; the UI shows the exact cue count and source revision.
3. The app checks the rights allowlist before enabling Generate.
4. If all gates pass, generate the batch and show per-cue progress/results.
5. Listen to every cue; approve or request a new numbered take.
6. Export the ZIP to Files.
7. Reopen the ZIP and verify its contents/checksums; only then mark the batch delivered.
8. Conform subtitles to actual approved audio and perform episode-level review.

No desktop-only command line is required in the intended operator flow. The backend/adapter implementation may require code changes, but it must not make the user perform manual file renaming or repeat source entry.

## 7. Safety and cost boundaries

- Free-first; no paid API or metered synthesis without explicit approval.
- No credentials in source files, manifests, Notion, or chat.
- No automatic publishing, posting, merge, deployment, or GitHub Actions.
- No new server or external service until its cost, data handling, rights and deployment implications are separately approved.
- Human approval is mandatory before any public release.
- Do not change the Studio Production deployment as part of this design document.

## 8. Acceptance criteria

- Source cue count, order and exact text match the canonical source revision.
- Every generated cue has exact engine/model/runtime/voice provenance.
- Rights gate blocks any voice without complete exact-version commercial-use evidence.
- No voice fallback or substitution is possible.
- Repeated runs preserve prior takes and are deterministic/idempotent at job level.
- WAV format, duration, decode integrity and SHA-256 are verified.
- SRT is explicitly marked provisional until conformed to approved audio.
- ZIP integrity and all included files are verified.
- iPhone Safari can run the approved flow and save/reopen the package.
- No production or publication action occurs without separate approval.

## 9. Current implementation gap

Verified baseline Studio exports ZIP packages and stores browser project state locally; the existing integration record describes an iPhone Files handoff. No direct Studio ↔ TLM API, batch endpoint, remote job queue, or automatic cloud sync has been verified. Therefore the current truthful status is **manual ZIP handoff + prepared manifests**, not automation. Implementation should start with the rights allowlist and a no-cost adapter boundary, then add the UI only after a real supported synthesis path is proven.

## 10. Current EP01 batches

- Narrator: NAR-001–030; Bryony mapping is commercially cleared under the prior rights review. Verify actual runtime/voice provenance and include required notices in each delivered package.
- ARIA: DLG-ARIA-001–008; Kokoro Heart remains on hold until exact evidence is verified.
- UNKNOWN: DLG-UNKNOWN-001–003; source audio only, no synthesis.
- No audio was generated by authoring this contract.

## 11. Revision history

- v0.2 (2027-01-02): Added fail-closed commercial rights allowlist, exact asset/runtime evidence requirements, no-fallback rule, iPhone operator flow, adapter contract, and explicit current implementation gap. Correction appended 2027-01-02: restored the previously verified commercial-use clearance for Phonon 31M/Bryony; separated licence clearance from package NOTICE verification.
- v0.1 (2027-01-02): Initial interoperable ZIP handoff contract.
