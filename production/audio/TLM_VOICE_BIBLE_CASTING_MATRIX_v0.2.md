# THE LAST MERIDIAN — Voice Bible & Casting Matrix
Version: 0.2.0
Date: 2026-12-15 JST
Status: CASTING DESIGN / NOT CAST-LOCKED

## 1. Purpose and canon boundary

Create a consistent, emotionally credible English-language voice identity for THE LAST MERIDIAN. The historical Elliot HD candidate is withdrawn by creator direction and must not be reintroduced.

Series premise: In 2189, fragments of time disappear from memory and records across seven megasettlements. Records navigator Aria Voss investigates footage of herself in a minute the world says never happened. Genre: original science-fiction mystery, adventure, human drama. Core question: Can truth be revealed without sacrificing the people it may destroy?

Narration and dialogue in EP01 screenplay v0.2.0 are English; Japanese subtitles are maintained separately. This screenplay is explicitly a development draft, not production-locked. This document is casting design, not evidence of recorded or approved audio.

## 2. Global performance direction

- Naturalistic cinematic drama; intimate, precise, restrained.
- Mystery comes from what a speaker notices, withholds, or cannot explain—not generic whispering or trailer-style portent.
- Preserve intelligibility at ordinary iPhone speaker volume.
- Avoid exaggerated American/British caricature, game-character delivery, melodrama, constant breathiness, and identical pacing across cast.
- Distinguish characters through intention, rhythm, articulation, emotional temperature, and conversational distance—not pitch alone.
- Maintain a stable accent per character after casting. Accent selection supports intelligibility and continuity, not morality or status.
- Silence and pauses are editorial tools. Do not synthesize long dramatic silences into every line; build them in the edit.

## 3. EP01 role applicability

The current EP01 screenplay v0.2.0 lists ARIA VOSS, UNKNOWN VOICE, and RECORDED ARIA. ELIAN ROOK is explicitly not physically seen; do not attribute the warning voice to him. NOVA and THE REGENT have no EP01 lines in this source. Do not create dialogue for them.

### NARRATOR — external observer

Dramatic function: an external witness who frames evidence, not Aria's internal monologue. The narrator must not state facts Aria has not discovered unless a creator-approved revision intentionally establishes future knowledge.

Target: composed, intelligent, intimate, quietly unsettling. Clear, grounded female or androgynous-presenting read; natural mid-register; precise articulation without robotic clipping. Calm factual opening; emotion rises from procedural observation to recognition of impossibility and personal threat. Avoid trailer-announcer projection, melodrama, horror whisper, synthetic cheer, and over-emphasis.

### ARIA VOSS — records navigator

Dramatic function: observant professional who trusts evidence but discovers evidence that should not exist.

Target: clear, grounded, intelligent, naturally supported mid-to-low female register; calm forward placement; precise consonants without clipped diction.
Rhythm: concise professional observations; measured field notes; pauses when evidence contradicts expectation.
Emotional arc: professional composure → quiet unease → protective resolve.
Reject if: overly sweet/childlike, breathy by default, relentlessly dramatic, or detached from human stakes.

### UNKNOWN VOICE — recorded warning

Dramatic function: a damaged recording warning Aria not to restore the missing minute. Identity remains unconfirmed.

Target: human and close, urgent but controlled; intelligible at low volume. The recording damage should be designed in post, not exaggerated in the synthesized performance. Do not assign a known character identity or gender unless later canon authorizes it.
Reject if: villain rasp, monster processing, theatrical panic, or unintelligible whispering.

### RECORDED ARIA — silent visual presence

The screenplay has no approved spoken line for Recorded Aria. In SQ12 her lips move but the audio is missing by design. Do not generate dialogue or assign a voice. Keep silent unless a creator-approved revision changes this.

## 4. Series roles not cast for EP01

### NOVA
Age, appearance, origin, and voice are intentionally unspecified. Do not infer or lock age from the word “girl”. If a later approved script gives her dialogue, target a human, self-possessed voice; quiet without whispering, vulnerable without sounding infantile. Avoid child imitation, ghost/monster processing, constant whisper, or exaggerated eerie effects.

### ELIAN ROOK
Do not generate dialogue or assign a final voice until an approved episode script gives him lines. Target thoughtful, technically fluent, guarded; warmth and guilt can surface under pressure. No default villain rasp.

### THE REGENT
No final voice until approved dialogue exists. Target composed institutional authority; persuasive because the protective rationale is intelligible. Avoid cartoon villain, booming monarch, or coldness without conviction.

### ARCHIVE SYSTEM
Separate non-character voice class. Neutral, concise, stable level and diction; minimal affect; no simulated emotion.

## 5. Studio-compatible exploratory shortlist

JP Narrator Studio v1.3.16 source inspected 2026-12-15 documents Kokoro English voice IDs:
- American female: af_heart, af_bella, af_nova, af_sarah
- American male: am_adam, am_michael, am_echo
- British female: bf_emma, bf_isabella, bf_alice
- British male: bm_george, bm_fable, bm_daniel

These IDs are a technical pool, not a casting decision or a claim about their audible characteristics.

- Narrator first comparison: af_sarah, af_nova, bf_emma; contrast: af_heart, bf_alice.
- Aria first comparison: af_sarah, af_nova, bf_emma; contrast: af_heart, bf_isabella.
- Unknown Voice: test a small subset only after narrator/Aria comparison; compare a contrasting register without assigning identity. Keep effects out of the TTS render.
- Elian (future only): am_michael, bm_daniel, am_echo.
- Regent (future only): bm_george, am_adam, bm_fable.
- Nova (future only): af_heart, bf_alice, af_nova, bf_emma; do not imply age from voice label.

Do not lock any voice until actual renders have been heard on iPhone and scored. Do not silently substitute a voice if an ID is missing or a model changes.

## 6. Audition protocol

1. Use the exact cue text in `production/audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r01.md`. Its source is EP01 screenplay v0.2.0, a development draft; all audition files must be labelled exploratory and not for picture edit.
2. Keep exact text, punctuation, language, speed, and synthesis settings identical across candidates. Change only voice ID during a comparison round.
3. Generate short clips only; do not synthesize all 30 lines before the role and rights checks pass.
4. Record voice ID, model/version, engine, date, settings, source line IDs, output filename, and file hash.
5. Listen on iPhone speakers and headphones if available. Score naturalness, intelligibility, emotional truth, character fit, fatigue, pronunciation, and consistency.
6. Check exact commercial-use and attribution terms for the model, voice asset, source dataset, and dependencies.
7. User listens and explicitly approves the selected take. Only approved audio enters picture edit.

### Scorecard (1–5; 5 is strongest)

| Criterion | Weight |
|---|---:|
| Character fit / dramatic truth | 25% |
| Natural English prosody | 20% |
| Intelligibility on iPhone | 15% |
| Emotional range without overacting | 15% |
| Long-form listening comfort | 10% |
| Pronunciation consistency | 10% |
| Rights / attribution evidence complete | Gate, not a score |

Reject any candidate with unresolved rights, unstable output, material pronunciation errors, or user disapproval, regardless of weighted score.

## 7. Production settings and continuity

For every locked role, record provider, model and exact version, voice ID, locale/accent, speed, pitch (if supported), style controls, pronunciation dictionary, synthesis date, license evidence URL/date, credit text, approved sample hash, and user approval reference.

Keep dry voice stems separate from BGM/SFX. Do not normalize character voices in a way that erases intended distance; maintain dialogue intelligibility and safe peak levels. If a model or asset changes, run a short regression audition against the approved reference.

## 8. Rights and free-first gates

- Kokoro-82M model licensing and individual voice/data licensing are separate checks. Review exact upstream model card, source asset notices, dependencies, and attribution obligations before commercial publication.
- JP Narrator Studio fetches browser assets from external hosting; free availability and long-term CDN availability are not guaranteed.
- No paid APIs, credits, subscriptions, upgrades, or external services without explicit user approval.
- No deployment, merge, public release, or automatic publishing is authorized by this casting plan.
- If a rights term is unclear, mark HOLD; do not infer permission from a model being open source.

## 9. Current project gates

| Gate | State | Evidence / exit condition |
|---|---|---|
| Character voice briefs | DESIGN COMPLETE | This document |
| EP01 cue map | PREPARED — DRAFT ONLY | 30 narration cues + 11 dialogue cues in cue sheet |
| Candidate pool | IDENTIFIED | Studio v1.3.16 source voice list |
| Actual audition renders | NOT RUN | Requires explicit source approval for production audition; draft-only exploratory test can be considered separately |
| Exact voice/asset rights audit | OPEN | Verify specific shortlisted voices and dependencies |
| EP01 screenplay | LOCATED — DEVELOPMENT DRAFT ONLY | v0.2.0; creator approval required |
| User voice approval | NOT STARTED | Explicit iPhone listen approval |
| Episode stems | NOT GENERATED | Only after approved wording and voice |
| Episode mix / subtitles | NOT READY | Requires approved stems and measured timing |

## 10. Immediate critical path

1. Creator approval of EP01 screenplay v0.2.0 or a newer approved revision.
2. Verify exact shortlisted voice/model/asset/dependency licenses.
3. Run a short identical comparison for Narrator and Aria, separately, using exact approved text (or clearly marked draft-only exploratory text).
4. User listens on iPhone; record the chosen voice and exact sample hash.
5. Build locked character presets and then produce approved cue stems.
6. Align Japanese subtitles to measured final audio; do not rely on estimated SRT timing.

## 11. Truthful status

As of 2026-12-15: role-specific design and cue mapping are documented. EP01 v0.2.0 is the located screenplay source but is explicitly a development draft. The complete 30-line narration and 11-line dialogue cue sheet is prepared from that draft. No voice is locked, no audition audio has been generated or approved, no rights audit is complete, no production narration is complete, and no full iPhone long-form acceptance is claimed.
