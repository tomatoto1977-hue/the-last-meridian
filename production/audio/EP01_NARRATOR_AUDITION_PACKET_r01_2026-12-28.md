# EP01 Narrator Audition Packet r01 — 2026-12-28

Project: THE LAST MERIDIAN / EP01 — THE MISSING MINUTE  
Decision: CREATOR APPROVED SCREENPLAY v0.4.1 FOR RECORDING-CANDIDATE USE  
Scope: SHORT AUDITION ONLY — NO CAST LOCK / NO PRODUCTION STEM APPROVAL

## 1. Approval record

On 2026-12-28 JST, the creator explicitly approved the exact English screenplay revision:

- Path: `docs/EPISODES/EP01_SCREENPLAY_v0.4.1_SERIES_ALIGNED_VOICE_HOLD.md`
- Source blob SHA-1: `91fd27bb9af3778f3cb4b98341775e387f10ff07`
- Related cue map: `production/audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r03_v0.4.1.md`
- Cue-map blob SHA-1: `6d47492b97e4317f763b0485fd5246aca7afcebc`

This approval applies to the exact screenplay text in that revision as a recording candidate. It does not cast a voice, approve a generated take, authorize bulk production recording, approve the final episode, or authorize publication.

## 2. Locked audition passage

Use one unchanged passage for every voice candidate. Do not paraphrase, translate, add stage directions, or append dialogue.

Source cues: NAR-001 through NAR-008 (SQ01–SQ02), in source order.  
Length: 66 words / 8 cue lines.  
UTF-8 SHA-256 of the exact text below (LF line endings, no trailing newline):  
`42757e0f8bc0ed2f75e169ae40e6b2c1ffc1c25c530ee219a3f4b62fc9da09c4`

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

## 3. Shortlist for comparative audition — not a cast decision

Use Kokoro English, not the Japanese voice presets. The shortlist deliberately compares two US-English female voices and one UK-English female voice:

| Voice ID | Accent | Official VOICES.md grade | Reason for inclusion |
|---|---|---:|---|
| `af_heart` | US English | A | Highest listed quality grade in the US female group; training duration not stated in the table |
| `af_bella` | US English | A- | High listed grade with HH-hours training-duration band |
| `bf_emma` | UK English | B- | UK accent comparison with HH-hours training-duration band |

The upstream grade estimates reference-data quality/quantity, not subjective performance or suitability for this role. The creator must listen and decide. These IDs are an audition shortlist only.

## 4. Runtime and rights evidence

Studio source repository: https://github.com/tomatoto1977-hue/jp-narrator-studio-safari  
Studio URL documented in the repository README: https://jp-narrator-studio-safari.onrender.com/  
Repository README identifies the current production app as v1.3.16 and records a LIVE Render deployment on 2026-12-23. This session inspected source and documentation but did not independently open the live app or verify the current deployed build.

Primary sources checked 2026-12-28:

- Kokoro-82M model card: https://huggingface.co/hexgrad/Kokoro-82M — repository/model card declares Apache-2.0.
- Official voice inventory: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md — lists the three candidate IDs, accents, quality grades and voice SHA prefixes.
- Browser implementation: https://github.com/nerosui/kokoro-js-jp — package docs identify browser-side English synthesis and pinned v0.2.0 usage.
- Third-party notices: https://github.com/nerosui/kokoro-js-jp/blob/main/THIRD_PARTY_NOTICES.md.

The English candidate rows in the official voice inventory do not identify an individual CC BY source. The model card separately discloses CC BY training sources, but does not map those sources to these three English candidates. Do not invent a per-voice attribution or claim blanket legal clearance. Preserve the model/package notices and re-check upstream terms before distribution. The exact model revision fetched by the browser is not pinned by the current app, as noted in the Studio's own runtime audit.

## 5. iPhone audition procedure

1. Open the Studio in Safari: https://jp-narrator-studio-safari.onrender.com/
2. Create one script-only clip and paste the exact locked passage above.
3. Select Kokoro, narration language English (US) for `af_heart` and `af_bella`; English (UK) for `bf_emma`.
4. Initialize Kokoro once, then generate one short take per candidate. Change only the voice ID between takes. Do not press the all-clips / full-script production generation path.
5. Play each complete take on the iPhone at ordinary speaker volume. Record pronunciation, naturalness, pace, emotional restraint, intelligibility, and listening comfort.
6. Save the audition WAVs and metadata in Files. Do not import them into the episode picture edit yet.
7. Return the three results to the creator for explicit selection. Only a selected take with explicit PASS may be considered for production; no other cue may be batch-generated before that separate approval.

## 6. Free-first and safety constraints

- Kokoro synthesis runs in the browser; script text is not sent to a TTS API. First use downloads runtime/model assets from their documented hosts.
- Do not choose a paid API, paid service, subscription, credit purchase, or upgrade.
- Do not use credentials or external engines.
- Do not run GitHub Actions, merge, deploy, publish, or post.
- Keep narration/dialogue dry stems separate from BGM/SFX.
- The Studio's prior basic iPhone acceptance is historical evidence, not a fresh test of this audition or this device session.

## 7. Remaining gates

- [ ] Current live Studio version and iPhone Safari load verified by the creator.
- [ ] Three short audition WAVs generated without cost.
- [ ] Each WAV fully listened to on iPhone.
- [ ] Creator records PASS / REVISE / REJECT and selects one voice.
- [ ] Exact selected voice/model/runtime/credit evidence retained.
- [ ] Separate explicit approval before any production narration batch.
- [ ] Recover EP01 picture assets; complete mix, timed subtitles, full-length iPhone playback and final episode acceptance.

Status: screenplay text approval recorded; audition packet prepared; no audition audio generated and no voice cast.
