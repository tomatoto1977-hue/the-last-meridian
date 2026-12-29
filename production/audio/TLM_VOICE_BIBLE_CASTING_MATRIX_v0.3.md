# THE LAST MERIDIAN — Voice Bible & Casting Matrix
Version: 0.4.0
Date: 2026-12-28 JST
Status: SERIES ROLE ASSIGNMENTS APPROVED / PRODUCTION AUDIO HOLD

## 1. Authority and current source versions
This document records the creator-approved series-wide role-to-voice first-choice mapping. It does not by itself clear individual voice-asset rights, pin the runtime model revision, approve generated takes, authorize bulk recording, or approve publication.

- Current EP01 screenplay: `docs/EPISODES/EP01_SCREENPLAY_v0.4.1_SERIES_ALIGNED_VOICE_HOLD.md`
- Current EP01 cue map: `production/audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r03_v0.4.1.md`
- The cue map contains 30 narration cues and 11 dialogue cues.
- EP01 screenplay v0.4.1 was approved by the creator on 2026-12-28 as the recording-candidate text; it remains subject to the existing production-lock and asset gates.
- Older v0.2.0 and cue-sheet r01 references are superseded for EP01.
- Historical Elliot HD is withdrawn and must not be reintroduced.

## 2. Series-wide approved role-to-voice mapping
Creator approval recorded 2026-12-28. Apply these first-choice assignments consistently across the series:

| Role | First-choice Kokoro voice ID | Language | Use |
|---|---|---|---|
| ARIA VOSS (present/current self) | `af_heart` / Heart | American English | Present-day ARIA dialogue |
| RECORDED ARIA (recorded counterpart / double) | `af_bella` / Bella | American English | Recorded/double voice, only when the episode script calls for audible speech |
| External narrator | `bf_emma` / Emma | British English | External narration, natural and restrained British English |

These are approved role assignments and first-choice voice IDs, not unconditional production clearance. Each voice remains subject to exact model/runtime verification, individual asset provenance and rights/attribution review, no-cost verification, device playback, and explicit take-level acceptance before production use.

## 3. Character and episode continuity rules
- ARIA VOSS and RECORDED ARIA retain the same face, scars, clothing, and established visual identity. A voice difference must not be used to explain or reveal the double's origin or identity.
- The recorded counterpart may have a subtle vocal difference, but avoid exaggerated effects, accent shifts, or caricature.
- **EP01 RECORDED ARIA remains silent**, exactly as the existing screenplay specifies. Moving lips do not authorize synthesized speech. Bella's first audible appearance is deferred to a later episode whose approved script and direction explicitly call for it.
- Do not add new EP01 lines for RECORDED ARIA, NOVA, ELIAN ROOK, THE REGENT, or ARCHIVE SYSTEM. UNKNOWN VOICE remains unidentified unless later canon explicitly resolves it.
- The narrator uses natural, clear British English. Do not exaggerate the accent or imitate a caricatured “posh/BBC” delivery.

## 4. Global performance direction
Naturalistic cinematic drama; intimate, precise, restrained. Mystery comes from what a speaker notices, withholds, or cannot explain. Preserve intelligibility at ordinary iPhone speaker volume. Avoid trailer-announcer projection, melodrama, horror whisper, synthetic cheer, exaggerated accent caricature, and constant breathiness. Use pauses in the edit rather than synthesizing long dramatic silences into every line.

### External narrator — Emma / British English
Composed, intelligent, intimate, quietly unsettling; an external observer, not ARIA's inner monologue. Calm factual opening; emotional temperature rises from procedural observation to recognition of impossibility and personal threat. British English should sound natural and understated, with clear articulation and no forced accent.

### ARIA VOSS — Heart / American English
Observant professional who trusts evidence but discovers evidence that should not exist. Clear, grounded, intelligent, naturally supported mid-to-low female register; precise consonants without clipped diction. Arc: professional composure → quiet unease → protective resolve. Avoid overly sweet/childlike delivery, default breathiness, relentless drama, or detachment from human stakes.

### RECORDED ARIA — Bella / American English
Same established person and visual identity as ARIA. Use only for later scripted audible appearances. Keep the difference subtle and purposeful; preserve recognizability and avoid making the voice sound like a separate unrelated character. No EP01 synthesized line.

### UNKNOWN VOICE — recorded warning
Identity remains unconfirmed. Human and close, urgent but controlled, intelligible at low volume. Recording damage belongs in post, not in exaggerated synthesized performance. Do not assign a known character identity or gender unless later canon authorizes it.

## 5. Technical inventory and rights status
JP Narrator Studio v1.3.16 documents Kokoro multilingual IDs including:
- American female: `af_heart`, `af_bella`, `af_nova`, `af_sarah`
- British female: `bf_emma`, `bf_isabella`, `bf_alice`
- Additional voices are listed in the Studio catalog.

The Kokoro-82M model card declares Apache-2.0, but model-level licensing does not automatically establish the provenance, license, attribution, or commercial-use status of every individual voice asset or training source. As of 2026-12-28, individual CC BY source mapping for the three selected English voice IDs has not been established in the project audit, and the exact model revision fetched at runtime is not pinned in the Studio's current implementation. Keep these as open gates; do not claim blanket rights clearance.

## 6. Production audition and recording protocol
1. Use the exact creator-approved script revision and cue IDs.
2. Use short, role-specific audition excerpts. Do not use Bella for EP01 audible dialogue; Bella is reserved for later scripted appearances.
3. Verify the exact Studio build, model revision, voice assets, dependencies, license, attribution and zero-cost path before generation.
4. Render only short auditions first, with identical settings where comparisons are made. No batch generation until a separate explicit production approval.
5. Record voice ID, engine/model/version, settings, date, output filename, duration, technical properties and SHA-256.
6. Listen to each entire take on iPhone. Score naturalness, intelligibility, pronunciation, emotional truth, character fit, fatigue and consistency.
7. Require explicit creator PASS / REVISE / REJECT for each production take. A role assignment alone does not approve a generated stem for picture edit.
8. Keep dry narration, ARIA dialogue, recorded-character dialogue and UNKNOWN VOICE stems separate from BGM/SFX. Japanese subtitles are timed to approved final audio, not estimated runtime.

## 7. Free-first and safety gates
No paid APIs, credits, subscriptions, upgrades, external credentials, or cost-incurring generation without explicit approval. If a rights term is unclear, mark HOLD. No merge, deployment, GitHub Actions, public release, or automatic posting is authorized by this document. Public publishing requires human approval.

## 8. Current status — 2026-12-28
- Series-wide role-to-voice first-choice mapping: **APPROVED** (creator decision, 2026-12-28).
- ARIA / RECORDED ARIA visual continuity and EP01 silence rule: **APPROVED AS SERIES PRODUCTION RULE**.
- Natural, understated British English direction for Emma: **APPROVED**.
- Individual voice-asset provenance/rights/attribution: **OPEN / HOLD**.
- Exact model revision pinning and live runtime verification: **OPEN / HOLD**.
- Short audition decision: **CREATOR PASS for Heart = ARIA and Emma = external narrator (2026-12-28)**. This is audition acceptance only; separate device verification of the exact archived WAV files is not independently evidenced. Rights/runtime checks remain HOLD.
- Production batch recording: **NOT AUTHORIZED YET**.
- EP01 RECORDED ARIA/Bella speech: **PROHIBITED BY CURRENT EP01 SCRIPT**.
- Production narration, final synchronized subtitles, final mix and episode master: **NOT COMPLETE**.

## 8.1 2026-12-29 audition and commercial-rights reconciliation

- Creator confirmed both short audition performances acceptable on 2026-12-28: Heart (`af_heart`) for ARIA VOSS and Emma (`bf_emma`) for the external narrator. This confirms the first-choice role mapping and audition decision; it does not authorize bulk recording, production stems, picture edit, or publication.
- ARIA audition evidence: `TLM_EP01_ARIA_HEART_AUDITION_EXTRACT_r01.wav`, 28.90 seconds, 24 kHz mono PCM16, SHA-256 `628bee434f701a2c9019ee47f6b0a75b17fe945adaa6e5d575d563722f712787`, source cues NAR-001–008.
- Narrator audition evidence: `emma.wav`, 25.485 seconds, 24 kHz mono PCM16; ZIP/technical QA PASS. A separate SHA-256 was not present in the retrieved record and is not invented here.
- The approval record does not independently prove that the exact archived WAVs were replayed on the iPhone; retain that as an evidence gap rather than overstating device acceptance.
- Kokoro-82M weights are Apache-2.0, but the upstream model card lists CC BY 3.0 / CC BY 4.0 training-audio sources without mapping them to `af_heart` or `bf_emma`. Individual voice asset provenance, commercial-use permissions, attribution, and exact runtime/model revision remain unresolved. Commercial production rendering stays **HOLD**.
- Investigated alternative: Phonon 31m English weights are Apache-2.0 and the browser WASM runtime can synthesize WAV locally without an API key. It uses its own voice catalog and cannot preserve the Heart/Emma identities. iPhone Safari performance, exact voice selection, quality, and Studio integration remain untested. Treat as a technical candidate, not a selected replacement.
- No production batch, role reassignment, code integration, deployment, merge, GitHub Actions, paid service, or public release was performed.

## 8.2 Phonon 31m alternative voice shortlist — research only, not cast

- The upstream Phonon 31m English model is Apache-2.0; the browser runtime package is MIT OR Apache-2.0; the Gradium voice catalogue repository is Apache-2.0. The model and voice files are distinct licensed artifacts and should be pinned to immutable revisions for reproducible builds.
- Reviewed model revision: `gradium/phonon-31m-en@92741c5b07d085ff840e26fea8ce43110b87852f` (Apache-2.0). Reviewed voice catalogue revision: `gradium/phonon-voices@da6c9ec0d47be8df5c87c730a3aa97187f3229c3` (Apache-2.0). The catalogue documents 42 English options: 16 female, 14 male and 12 character voices.
- Provisional candidates based on the publisher's written voice descriptions (not yet auditioned):
  - ARIA / US English: Hadley (`bXwrkHhURL1VFJdG`) — even-toned, kind, crisp consonants described as holding up over a handset; and Delia (`nGzMHMPAWGaJFHOo`) — low, grounded, direct.
  - External narrator / UK English: Bryony (`gfP44RlHwr2kEwk7`) — rich mid-range, relaxed, close-mic delivery. This appears closer to the restrained narrator brief than the catalogue's more upbeat UK options.
- Publisher samples: [Hadley](https://huggingface.co/gradium/phonon-voices/resolve/da6c9ec0d47be8df5c87c730a3aa97187f3229c3/samples/en/en-us/female/5_hadley_bXwrkHhURL1VFJdG.ogg), [Delia](https://huggingface.co/gradium/phonon-voices/resolve/da6c9ec0d47be8df5c87c730a3aa97187f3229c3/samples/en/en-us/female/6_delia_nGzMHMPAWGaJFHOo.ogg), [Bryony](https://huggingface.co/gradium/phonon-voices/resolve/da6c9ec0d47be8df5c87c730a3aa97187f3229c3/samples/en/en-gb/female/7_bryony_gfP44RlHwr2kEwk7.ogg).
- The `phonon-tts` browser package can load the English model, add catalogue voice embeddings, stream audio, and return a WAV Blob without a hosted inference API. Safari/WebKit has supported WebAssembly SIMD since Safari 16.4; the runtime selects a threaded build only when cross-origin isolation is available and otherwise has a single-threaded fallback. This makes modern Safari technically plausible, not yet proven on this iPhone or in JP Narrator Studio.
- These are replacement candidates only. They do not preserve Heart/Emma identity, have not been auditioned by the creator, and are not selected. Do not change the approved Heart/Emma role mapping or generate production stems without a new explicit creator decision. No code integration or device test was performed in this research pass.

## 9. Revision note
Version 0.4.0 supersedes v0.3.0's “no voice selection / no cast lock” wording with the creator-approved series-wide first-choice role mapping dated 2026-12-28. It preserves the distinction between role assignment approval and separate rights, runtime, audition, take acceptance, production recording and publication gates.
