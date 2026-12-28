# EP01 JP Narrator Studio Readiness Reconciliation r01
Date: 2026-12-28 JST
Project: THE LAST MERIDIAN / EP01 — THE MISSING MINUTE
Status: PREPARATION ONLY — NO CAST LOCK, NO RECORDING AUTHORIZATION

## Scope
Reconcile the current EP01 narration source, cue map, voice-design document, and JP Narrator Studio pilot gate without changing screenplay text or generating audio.

## Source readback
- Current production cue sheet: `production/audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r03_v0.4.1.md`
  - Source screenplay: `docs/EPISODES/EP01_SCREENPLAY_v0.4.1_SERIES_ALIGNED_VOICE_HOLD.md`
  - Source blob recorded in cue sheet: `91fd27bb9af3778f3cb4b98341775e387f10ff07`
  - 30 narration cues + 11 dialogue cues.
  - Status: PRE-PRODUCTION CUE MAP / NOT APPROVED FOR RECORDING.
- Current voice design document: `production/audio/TLM_VOICE_BIBLE_CASTING_MATRIX_v0.2.md`
  - The document still describes EP01 screenplay v0.2.0 and points its audition procedure to the older r01 cue sheet.
  - Its role/performance guidance remains useful as design context, but its source-version and audition-source references are stale for current EP01 production.
- Existing pilot acceptance sheet: `production/audio/EP01_JP_NARRATOR_STUDIO_PILOT_ACCEPTANCE_r01.md`
  - Correctly requires creator-approved exact wording, iPhone listening, rights evidence, output hashes and an explicit PASS/REVISE/REJECT.
  - Its source-text references also need alignment to the current v0.4.1 cue map before any production pilot.
- Current Studio version previously documented in project records: JP Narrator Studio v1.3.16. This readback did not independently test the live Studio UI or generate/export a new take.

## Reconciled decisions
1. Use the v0.4.1 cue sheet as the current EP01 narration/dialogue cue reference. Do not use stale v0.3.0 or r01 cue mappings.
2. Preserve exact cue text and cue IDs. No paraphrase, shortening, translation-as-source, or invented line.
3. No production voice is cast. Historical Elliot HD is withdrawn and must not be reintroduced.
4. Kokoro voice IDs previously documented in the Voice Bible are only a technical audition pool, not proof of audible fit, per-voice rights, commercial permission, or approval.
5. Do not synthesize EP01 production narration until the creator approves the exact screenplay wording and the specific audition passage.
6. Keep UNKNOWN VOICE unidentified. Do not assign it to Elian, Nova, or the Regent. RECORDED ARIA remains silent where the screenplay specifies missing audio.
7. Keep dry narration/dialogue stems separate from BGM/SFX. Subtitle timing follows the approved final audio, not estimated runtime.
8. No paid service, credit purchase, subscription, API spend, credential use, external posting, merge, deployment, or GitHub Actions run.

## Readiness gates
| Gate | Current state | Evidence required to close |
|---|---|---|
| Exact EP01 wording | HOLD — v0.4.1 is a development draft | Creator approval of exact screenplay revision |
| Pilot passage | NOT SELECTED | One short contiguous cue copied verbatim from the approved source |
| Voice candidate | NOT CAST | Same passage rendered with only voice ID varied, after source approval |
| Voice/model/dependency rights | OPEN | Primary-source terms, exact asset/model IDs, date checked, attribution |
| JP Narrator Studio runtime | NOT RE-TESTED IN THIS PASS | iPhone Safari/PWA test with displayed build/version |
| Audio export | NOT GENERATED IN THIS PASS | WAV, metadata, SHA-256, matching script/manifest/credit |
| Human listening | NOT RUN IN THIS PASS | Full iPhone listen and explicit PASS/REVISE/REJECT |
| Japanese subtitle timing | NOT READY | Align to approved narration and verify on iPhone |

## Efficient next sequence
1. Obtain creator approval of EP01 v0.4.1 exact wording (or a newer approved screenplay).
2. Select one short, contiguous narration passage from that approved version; record cue IDs and text hash.
3. Verify current JP Narrator Studio build and the exact Kokoro model, voice asset and dependency notices from primary sources.
4. If rights are clear and a no-cost path is confirmed, generate a short identical audition for the documented candidate voices only; do not batch-generate episode cues.
5. User listens on iPhone and selects or rejects the take. Preserve every candidate separately with metadata and hashes.
6. Only after explicit PASS and production approval, generate remaining narration/dialogue stems, then time Japanese subtitles to the approved audio.

## Completion truth
This reconciliation is a preparation artifact only. It does not claim that JP Narrator Studio was tested in this session, that any audio was generated, that rights were cleared, that a voice was selected, or that EP01 is complete. EP01 picture recovery, silent-picture acceptance, final audio mix, synchronized subtitles, full-length iPhone playback and creator sign-off remain separate gates.
