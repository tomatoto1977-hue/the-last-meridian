# THE LAST MERIDIAN — Voice Bible & Casting Matrix
Version: 0.1.0
Date: 2026-12-15 JST
Status: CASTING DESIGN / NOT CAST-LOCKED

## 1. Purpose and canon boundary
Create a consistent, emotionally credible English-language voice identity for THE LAST MERIDIAN. This document replaces all earlier candidate-first assumptions. Elliot HD is not a candidate and must not be reintroduced by default.

Series premise: In 2189, fragments of time disappear from memory and records across seven megasettlements. Records navigator Aria Voss investigates footage of herself in a minute the world says never happened. Genre: original science-fiction mystery, adventure, human drama. Core question: Can truth be revealed without sacrificing the people it may destroy?

Narration and dialogue are in English; Japanese subtitles are derived from the final approved script and synchronized only to measured final audio. This document is a production design, not evidence of recorded or approved audio.

## 2. Global performance direction
- Naturalistic cinematic drama; intimate, precise, restrained.
- Mystery comes from what a speaker notices, withholds, or cannot explain—not from generic whispering or trailer-style portent.
- Preserve intelligibility at ordinary phone-speaker volume.
- Avoid exaggerated American/British caricature, game-character delivery, melodrama, constant breathiness, and identical pacing across cast.
- Distinguish characters through intention, rhythm, articulation, emotional temperature, and conversational distance—not pitch alone.
- Maintain a stable accent per character after casting. Accent selection must support intelligibility and continuity, not imply character morality or status.
- Silence and pauses are editorial tools. Do not synthesize long dramatic silences into every line; build them in the edit.

## 3. Character voice briefs (direction only; no voice IDs locked)

### ARIA VOSS — primary point-of-view / possible narrator
Dramatic function: observant records navigator; controlled under pressure; carries a gap in her own past.
Target: clear, grounded, intelligent, mid-to-low female register where the selected performer naturally supports it; calm forward placement; precise consonants without clipped robotic diction.
Rhythm: measured observation; short clean clauses; pauses occur when evidence contradicts expectation.
Emotional arc: professional composure → quiet unease → protective resolve. The warmth should emerge selectively, especially when choosing not to expose Nova.
Narration distinction: slightly more reflective and connected than dialogue, but never omniscient or grandiose. Narration reports what Aria can know at that moment.
Reject if: overly sweet/childlike, breathy by default, relentlessly dramatic, or sounds detached from human stakes.

### NOVA — person found inside the Silence
Canon boundary: age, appearance, origin, and voice are intentionally unspecified. Do not infer or lock age from the word “girl”.
Target: human, present, self-possessed; stillness without supernatural cliché. A voice that can be quiet without whispering and vulnerable without sounding infantile.
Rhythm: economical; occasional unusual pause as if choosing which part of a thought can safely be spoken. Keep language comprehensible.
Emotional arc: guarded recognition → fear when the zone shifts → cautious trust. Do not play her as an oracle or magical device.
Reject if: explicit child imitation, ghost/monster processing, constant whisper, or exaggerated eerie effects.

### ELIAN ROOK — former temporal-research engineer
Casting gate: do not generate dialogue or assign a final voice until an approved episode script gives him lines.
Target: thoughtful, technically fluent, guarded; warmth and guilt can surface under pressure. Mid-range adult voice with natural conversational texture; no default villain rasp.
Rhythm: precise explanations with occasional self-correction or withheld endings when a secret is near.
Reject if: generic action-trailer authority or sinister affect in every line.

### THE REGENT — authority over the settlements
Casting gate: no final voice until approved dialogue exists.
Target: composed institutional authority; persuasive because the protective rationale is intelligible. Calm control, not theatrical menace.
Rhythm: complete, deliberate phrases; restrained emphasis on responsibility, stability, and consequence.
Reject if: cartoon villain, booming monarch, or coldness without conviction.

### ARCHIVE SYSTEM — non-human system prompts
Separate non-character voice class. Neutral, concise, stable level and diction; minimal affect; no simulated emotion. Prefer a clean, intelligible system treatment over a human character performance.

## 4. Studio-compatible exploratory shortlist
JP Narrator Studio v1.3.16 source inspected 2026-12-15 documents these Kokoro English voice IDs:
- American female: af_heart, af_bella, af_nova, af_sarah
- American male: am_adam, am_michael, am_echo
- British female: bf_emma, bf_isabella, bf_alice
- British male: bm_george, bm_fable, bm_daniel

These IDs are a technical audition pool, not a casting decision. The following are balanced starting comparisons, not claims about their sound:
- Aria comparison set: af_sarah, af_nova, bf_emma, af_heart.
- Nova comparison set: af_heart, bf_alice, af_nova, bf_emma. Do not interpret the voice label as an age instruction.
- Elian comparison set (future only): am_michael, bm_daniel, am_echo.
- Regent comparison set (future only): bm_george, am_adam, bm_fable.
- Archive system: first test whether a clean neutral system delivery is achievable with a candidate voice and restrained post-processing. Do not assign a character voice to the system by convenience.

No candidate is selected until actual rendered samples have been heard on iPhone and scored. Do not silently substitute a voice if an ID is missing or a model changes.

## 5. Audition protocol
1. Use one identical, short, creator-approved passage per role once its canonical script source is located. Never invent dialogue and present it as canonical.
2. For exploratory engine checks only, a clearly labelled development-draft excerpt may be used; it must not be exported into the episode edit or treated as performance approval.
3. Keep text, punctuation, language, speed, and synthesis settings identical across candidates. Change only the voice ID during a comparison round.
4. Generate short clips, not the full episode. Record voice ID, model/version, engine, date, settings, source line IDs, output filename, and file hash.
5. Listen on iPhone speakers and headphones if available. Score naturalness, intelligibility, emotional truth, character fit, fatigue, pronunciation, and consistency.
6. Check actual commercial-use and attribution terms for the exact model, voice asset, and distribution use. Model-level license alone does not prove every bundled voice or dependency is cleared.
7. User listens and explicitly approves the chosen take. Only approved audio enters the picture edit.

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

## 6. Production settings and continuity
For every locked character, record: provider, model and exact version, voice ID, locale/accent, speed, pitch (if supported), style controls, pronunciation dictionary, synthesis date, license evidence URL/date, credit text, approved sample hash, and user approval reference.

Do not normalize characters to the same loudness in a way that erases intended distance; do maintain dialogue intelligibility and safe peak levels in the final mix. Do not bake BGM/SFX into dialogue stems. Keep dry voice stems and edit ambience/music separately.

If a model or voice asset changes, run a short regression audition against the approved reference before use.

## 7. Rights and free-first gates
- Kokoro-82M model licensing and individual voice/data licensing are separate checks. Review the exact upstream model card, source asset notices, dependencies, and any applicable attribution obligations before commercial publication.
- JP Narrator Studio fetches browser assets from external hosting; free availability and long-term CDN availability are not guaranteed.
- No paid APIs, credits, subscriptions, upgrades, or external services without explicit user approval.
- No deployment, merge, public release, or automatic publishing is authorized by this casting plan.
- If a rights term is unclear, mark HOLD; do not infer permission from a model being open source.

## 8. Current project gates
| Gate | State | Evidence / exit condition |
|---|---|---|
| Character voice briefs | DESIGN COMPLETE | This document; creator may revise |
| Candidate pool | IDENTIFIED | Studio v1.3.16 source voice list |
| Actual audition renders | NOT RUN | Requires canonical sample text and iPhone listen |
| Exact voice/asset rights audit | OPEN | Verify per voice/model/dependency |
| EP01 script source | LOCATED — DEVELOPMENT DRAFT ONLY | `docs/EPISODES/EP01_SCREENPLAY_v0.2.md` v0.2.0 explicitly says DRAFT / NOT PRODUCTION-LOCKED; creator approval still required |
| User voice approval | NOT STARTED | Explicit listen approval required |
| Episode stems | NOT GENERATED | Only after approval |
| Episode mix / subtitles | NOT READY | Requires approved stems and measured timing |

## 9. Immediate critical path
1. Obtain creator approval of the located EP01 screenplay wording or a newer approved revision; current v0.2.0 is draft-only. Do not use unapproved wording as production narration.
2. Re-read the deployed Studio source and its current voice list/asset notices before each audition round.
3. Verify the licenses for the specific shortlisted voices and their source datasets.
4. Prepare a short, identical Aria audition using the approved EP01 text; only then render the comparison set.
5. Have the user listen on iPhone; record the chosen voice and exact sample hash.
6. Build locked character presets and continue to EP02/EP03 only after the EP01 audio gate passes.

## 10. Truthful status
As of 2026-12-15: casting direction and audition method are documented; the current EP01 screenplay v0.2.0 and its four opening narration lines have been located, but the screenplay is explicitly a development draft. An exploratory-only audition source card is prepared from those exact lines. No character voice is locked, no audition audio is generated or approved, no production narration is complete, and no full iPhone long-form acceptance is claimed.
