# EP02 62-cue audio assembly crosswalk r01

Date: 2026-12-15 JST  
Branch: `feat/ep01-production-foundation`  
Status: AUDIO POST-PRODUCTION HANDOFF / NOT RECORDED / NOT TIMED / NOT APPROVED

## Authority

- Screenplay: `docs/EPISODES/EP02_SCREENPLAY_v0.1.md`, blob `ba6e3af2699c74e681f1b08376bf44b6e9920b75` (development draft v0.1.0; not production-locked).
- Narration source: `production/audio/EP02_NARRATION_CUE_SHEET_v0.1.md`, blob `90f4727899b5c3da7c7184292e099c779763edf2`.
- Dialogue source: `production/audio/EP02_DIALOGUE_CUE_SHEET_v0.1.md`, blob `97190202c0064afa6c846ecad80bd72b9008fba0`.
- Picture timing reference: `production/edit-plans/EP02_picture_edit_blueprint_v0.1.md`, blob `071869d36b522dfe8d5a8e4cb0ebc0bc63fdcbf0`.
- Sequence windows are screenplay target windows, not recorded or locked timecodes.

## Verified cue inventory

- Narration: **24/24** unique cue IDs parsed.
- Dialogue: **38/38** unique cue IDs parsed with speaker and sequence metadata.
- Combined: **62/62** cue IDs; no timing, take, audio file, approval, or synchronization is implied.
- Every source cue ID is retained exactly. Text remains in the source cue sheets; this crosswalk avoids duplicating script wording.

## Sequence-level assembly crosswalk

| Sequence | Target window | Narration cues | Dialogue cues | Required editorial note |
|---|---|---|---|---|
| SQ01 — The Unlisted Entrance | 00:00–01:20 | NAR-EP02-001, NAR-EP02-002, NAR-EP02-003, NAR-EP02-004 | DLG-EP02-001 (ARIA) | Keep cue timing flexible until actual performance and picture lock. |
| SQ02 — A Fresh Trace | 01:20–02:45 | NAR-EP02-005, NAR-EP02-006 | DLG-EP02-002 (ARIA); DLG-EP02-003 (ARIA) | Keep cue timing flexible until actual performance and picture lock. |
| SQ03 — The Threshold | 02:45–04:10 | NAR-EP02-007, NAR-EP02-008 | DLG-EP02-004 (ARIA) | Keep cue timing flexible until actual performance and picture lock. |
| SQ04 — The Small Test | 04:10–05:35 | NAR-EP02-009, NAR-EP02-010 | — | No dialogue/narration cue; preserve physical test, recorder clock and breath. |
| SQ05 — Someone Moves | 05:35–07:00 | NAR-EP02-011, NAR-EP02-012 | DLG-EP02-005 (ARIA); DLG-EP02-006 (ARIA); DLG-EP02-007 (NOVA); DLG-EP02-008 (ARIA) | Keep cue timing flexible until actual performance and picture lock. |
| SQ06 — The Wrist | 07:00–08:30 | NAR-EP02-013, NAR-EP02-014 | DLG-EP02-009 (ARIA); DLG-EP02-010 (NOVA); DLG-EP02-011 (ARIA); DLG-EP02-012 (NOVA); DLG-EP02-013 (NOVA); DLG-EP02-014 (ARIA) | Keep cue timing flexible until actual performance and picture lock. |
| SQ07 — The Zone Changes | 08:30–10:00 | NAR-EP02-015, NAR-EP02-016 | DLG-EP02-015 (ARIA); DLG-EP02-016 (NOVA); DLG-EP02-017 (NOVA); DLG-EP02-018 (ARIA) | Keep cue timing flexible until actual performance and picture lock. |
| SQ08 — The Offer | 10:00–11:30 | NAR-EP02-017, NAR-EP02-018 | DLG-EP02-019 (ARIA); DLG-EP02-020 (NOVA); DLG-EP02-021 (ARIA); DLG-EP02-022 (NOVA); DLG-EP02-023 (ARIA); DLG-EP02-024 (NOVA) | Keep cue timing flexible until actual performance and picture lock. |
| SQ09 — The Shifting Edge | 11:30–13:00 | — | DLG-EP02-025 (ARIA); DLG-EP02-026 (NOVA); DLG-EP02-027 (ARIA); DLG-EP02-028 (NOVA) | No narration cue; reserve seven uneven clicks for SQ11. |
| SQ10 — The Copy That Stays | 13:00–14:30 | NAR-EP02-019, NAR-EP02-020 | DLG-EP02-029 (ARCHIVE SYSTEM); DLG-EP02-030 (ARIA); DLG-EP02-031 (NOVA); DLG-EP02-032 (ARIA) | Keep cue timing flexible until actual performance and picture lock. |
| SQ11 — The Direction | 14:30–16:00 | NAR-EP02-021, NAR-EP02-022 | DLG-EP02-033 (NOVA); DLG-EP02-034 (ARIA); DLG-EP02-035 (NOVA); DLG-EP02-036 (ARIA) | Seven uneven clicks occur here; do not duplicate in SQ09. |
| SQ12 — One Second Out of Place | 16:00–17:00 | NAR-EP02-023, NAR-EP02-024 | DLG-EP02-037 (ARIA); DLG-EP02-038 (NOVA) | Keep terminal text post-added; final tick then cut to black. |

## Required track layout

1. `DX`: production dialogue, one separate clip per DLG ID; keep speaker labels and take numbers.
2. `VO`: narration, one separate clip per NAR ID; keep breaths and deliberate gaps; no music printed into VO.
3. `SFX`: tactile and environmental cues from the picture blueprint; separate assets/takes, no baked-in music.
4. `ROOM`: clean room tone and ventilation bed, independent from dialogue and SFX.
5. `MUS`: optional score only if separately approved; no score should explain The Silence or decode the wrist gesture.
6. `SUB`: Japanese subtitle track is created only after approved English script and actual approved audio timing exist.

## Sound-event placement constraints

- SQ01: one clock tick, then a perceptibly late second tick; restrained ventilation and uneven tapping.
- SQ02: tactile latch/paper/fiber/sleeve sounds; latch click is the punctuation.
- SQ03: paper edge stops at boundary; no explanatory sonic effect or artificial barrier sound.
- SQ04: pencil contact, first washer roll/angled stop, second washer stationary; faint ambiguous breath.
- SQ05: one ordinary footfall, not delayed/distorted.
- SQ06: quiet cloth/hand movement; no musical cue decoding the wrist gesture.
- SQ07: low floor vibration, single relay click, restrained light/power sound.
- SQ08: reduce mechanical bed under dialogue; no sentimental swell.
- SQ09: one soft directional click and shifting dust/washer action; do not use the seven-click pattern here.
- SQ10: neutral archive terminal tone; transmission closure returns to room tone/silence.
- SQ11: seven distinct uneven clicks; intervals are measured only during approved final sound design.
- SQ12: clock tick, brief ordinary room tone, return to restrained silence, final out-of-time tick, cut to black.

## Recording and timing gates

- Do not record until JP Narrator Studio approved voice workflow is ready and creator-approved voice/performance assignments exist.
- No eSpeak, substitute TTS, synthetic Nova identity, or unapproved cast voice.
- Preserve original cue wording; alternate takes are labeled, never silently substituted.
- No timecodes are fabricated here. Record actual in/out timecodes only after WAV/approved media exists.
- For each cue, record filename, take, format, sample rate, bit depth, channels, duration, LUFS/peak where applicable, SHA-256, source revision, creator/voice approval, and editor sync status.
- Dialogue, narration, room tone, SFX, music and subtitles remain separate until approved mix.
- Do not add Japanese subtitle timings until final audio and script are locked.

## Acceptance state

| Gate | Current state |
|---|---|
| 24 narration IDs | PASS — inventory only |
| 38 dialogue IDs | PASS — inventory only |
| 62 audio files present | NOT VERIFIED |
| Recording | NOT RECORDED |
| Voice/performance approvals | NOT APPROVED |
| Cue timecodes | NOT MEASURED |
| Sync against 17:00 picture | NOT RUN |
| Japanese subtitle conform | BLOCKED |
| Final mix / full-length iPhone listening | NOT RUN |

## Change log

2026-12-15 — Created crosswalk from fresh GitHub readback of the two cue sheets and picture edit blueprint. Parsed 24 narration IDs and 38 dialogue IDs; checked expected per-sequence cue distribution. No audio generated, no recordings made, no approvals changed.
