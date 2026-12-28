# EP01 Narrator Audition Packet r02 — 2026-12-28

Project: THE LAST MERIDIAN / EP01 — THE MISSING MINUTE  
Decision: CREATOR APPROVED SCREENPLAY v0.4.1 FOR RECORDING-CANDIDATE USE  
Scope: SHORT AUDITION ONLY — NO CAST LOCK / NO PRODUCTION STEM APPROVAL

## 1. Approval record

On 2026-12-28 JST, the creator explicitly approved the exact English screenplay revision:
- `docs/EPISODES/EP01_SCREENPLAY_v0.4.1_SERIES_ALIGNED_VOICE_HOLD.md` — blob `91fd27bb9af3778f3cb4b98341775e387f10ff07`
- Cue sheet `production/audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r03_v0.4.1.md` — blob `6d47492b97e4317f763b0485fd5246aca7afcebc`

This approval applies only to the exact screenplay text as a recording candidate. It does not cast a voice, approve a generated take, authorize bulk production recording, approve the final episode, or authorize publication.

## 2. Locked audition passage

Use this exact passage for all candidates. Do not paraphrase, translate, add stage directions, or append dialogue.

Source cues: NAR-001 through NAR-008 (SQ01–SQ02).  
Length: 66 words / 8 cue lines.  
UTF-8 SHA-256 (LF line endings, no trailing newline): `42757e0f8bc0ed2f75e169ae40e6b2c1ffc1c25c530ee219a3f4b62fc9da09c4`

> In 2189, the clocks stopped.
>
> Not everywhere. Not for long.
>
> Just long enough for the world to lose something it could not name.
>
> Across seven settlements, one minute disappeared.
>
> Aria Voss was paid to find errors in the record.
>
> A missing signature. A duplicated arrival. A second that belonged to the wrong day.
>
> The systems disagreed about almost everything.
>
> Except the minute they could not remember.

## 3. Shortlist — audition only, not cast decision

| Voice ID | Accent | Official VOICES.md grade |
|---|---|---:|
| `af_heart` | US English | A |
| `af_bella` | US English | A- |
| `bf_emma` | UK English | B- |

Upstream grades estimate reference-data quality/quantity, not subjective suitability. The creator must listen and choose.

## 4. Studio source inspection and efficient iPhone workflow

Source inspection of `tomatoto1977-hue/jp-narrator-studio-safari` on 2026-12-28 confirms that the documented v1.3.16 UI contains script-only clip creation, English (US/UK) language selection, voice selection, Kokoro initialization/test-read, Kokoro all-script generation, per-clip review, and ZIP export.

Important behavior:
- The initialization/test-read button speaks a generic sample sentence, not the EP01 audition passage. Use it only to confirm model initialization and the selected voice ID.
- `Kokoroで全台本を音声化` applies the currently selected voice to every script clip. Therefore use exactly ONE script-only clip during the comparison.
- Save a separate ZIP after each voice before generating the next take, so a later regeneration cannot overwrite the earlier take.

1. Open https://jp-narrator-studio-safari.onrender.com/ in iPhone Safari.
2. Tap `台本だけで新規作成` once. Paste the exact passage in section 2 into that one clip. Do not create extra clips.
3. Select language English (US), voice `af_heart`; tap `Kokoroを初期化・試し読み`. Wait for success and confirm the status reports `af_heart`. The generic test phrase is not the audition.
4. Tap `Kokoroで全台本を音声化`. Since there is only one script clip, only the locked passage is synthesized. Wait for success.
5. Play the generated clip from beginning to end. Check “2189”, “Aria Voss”, “settlements”, “duplicated”, and “disappeared”, then assess pace, naturalness, emotional restraint, intelligibility, and listening comfort. Mark reviewed only after listening.
6. Tap `音声を結合してZIPを作成`; save the one-clip project to iPhone Files as `EP01_AUDITION_af_heart.zip`. Confirm the ZIP is saved before continuing.
7. Keep the same one clip and exact script. Change to English (US) / `af_bella`, generate, listen, mark reviewed, and save as `EP01_AUDITION_af_bella.zip`.
8. Change to English (UK) / `bf_emma`, generate, listen, mark reviewed, and save as `EP01_AUDITION_bf_emma.zip`.
9. Keep all three ZIPs separate. Return the three ZIPs or extracted WAVs for comparison.

Do not run the all-clips path on any multi-clip project during audition. If model download or synthesis fails, stop and report the exact message; do not switch to a paid provider or external engine.

## 5. Runtime and rights evidence

Studio source repository: https://github.com/tomatoto1977-hue/jp-narrator-studio-safari  
Studio URL documented in its README: https://jp-narrator-studio-safari.onrender.com/  
The README documents v1.3.16 and a LIVE Render deployment on 2026-12-23. Source inspection confirms the English UI and generation controls. The live page could not be independently opened through the current inspection environment; current deployed build and this iPhone audition flow are not freshly verified.

Primary sources checked 2026-12-28:
- Kokoro-82M model card: https://huggingface.co/hexgrad/Kokoro-82M — declares Apache-2.0.
- Official voice inventory: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md — lists candidate IDs, accents, grades and voice SHA prefixes.
- Browser implementation: https://github.com/nerosui/kokoro-js-jp — browser-side English synthesis and pinned v0.2.0 usage.
- Third-party notices: https://github.com/nerosui/kokoro-js-jp/blob/main/THIRD_PARTY_NOTICES.md.

The English candidate rows do not identify an individual CC BY source. The model card discloses CC BY training sources but does not map them to these English candidates. Do not invent per-voice attribution or claim blanket legal clearance. Preserve model/package notices and re-check terms before distribution. The exact model revision fetched at runtime is not pinned by the current app.

## 6. Free-first and safety constraints

- Kokoro runs in the browser; script text is not sent to a TTS API. First use downloads runtime/model assets from documented hosts.
- No paid API, service, subscription, credits, upgrade, credentials, or external engines.
- No GitHub Actions, merge, deployment, publishing, or posting.
- Keep narration/dialogue dry stems separate from BGM/SFX.
- Do not clear Safari website data during audition; browser-local drafts/audio may be lost.
- Historical Studio acceptance is not a fresh test of this audition or this iPhone session.

## 7. Remaining gates

- [ ] Creator verifies current live Studio version and iPhone Safari load.
- [ ] Three short takes generated without cost and exported as separate ZIPs.
- [ ] All takes fully listened to on iPhone.
- [ ] Creator records PASS / REVISE / REJECT and selects one voice.
- [ ] Exact selected voice/model/runtime/credit evidence retained.
- [ ] Separate explicit approval before production narration batch.
- [ ] Recover EP01 picture assets; complete mix, timed subtitles, full-length iPhone playback and final episode acceptance.

Status: screenplay approval recorded; source-level audition route confirmed; packet r02 prepared; no audition audio generated and no voice cast.
