# EP02–EP03 Script / Japanese Draft Subtitle QA
Version: 0.1.0 | Date: 2026-12-05 JST
Status: IDENTITY/COVERAGE CHECK PASSED; LANGUAGE REVIEW IN PROGRESS; NOT LOCKED

## Scope and source revisions
- EP02 screenplay: `docs/EPISODES/EP02_SCREENPLAY_v0.1.md`, SHA-1 `ba6e3af2699c74e681f1b08376bf44b6e9920b75`.
- EP03 screenplay: `docs/EPISODES/EP03_SCREENPLAY_v0.1.md`, SHA-1 `9fc180dcdfc847c7cf000e50cfce16ea364d0a3`.
- EP02 Japanese translation draft: `production/subtitles/EP02_ja_translation_v0.1.md`, current blob SHA `b23bfe0271e3d5c03e824a1f7c18cdef3ba884f8`.
- EP03 Japanese translation draft: `production/subtitles/EP03_ja_translation_v0.1.md`, current blob SHA `bb9cde30dcafafa13bfbe0c0d713227adb37aa6a` (2026-12-05 header count correction).

## Mechanical coverage audit
| Check | EP02 | EP03 |
|---|---:|---:|
| Screenplay narration IDs | 24 | 24 |
| Japanese narration lines | 24 | 24 |
| Dialogue IDs / translated lines | 38 / 38 | 37 / 37 |
| First / last narration ID | 001 / 024 | 001 / 024 |
| First / last dialogue ID | 001 / 038 | 001 / 037 |
| Sequence count in screenplay | 12 | 12 |
| Sequences covered by shotlist parent + supplement | 12/12 | 12/12 |

The IDs and counts above were extracted from the current branch files, including both narration cue sheets (24 each) and dialogue cue sheets (38 / 37). A follow-up audit found the EP03 subtitle header alone said 23 narration cues; it was corrected to 24 and read back. This verifies presence/count/order coverage, not the semantic accuracy of every translated sentence or exact audio timing.

## Language QA correction made
EP03:
- NAR-EP03-013: changed 「ありふれた説明にも、意味はあった。」 to 「ありふれた説明も、役には立った。」 to preserve “were useful” rather than shifting it to “were meaningful”.
- NAR-EP03-014: changed 「その一つ一つが、証拠の示していないものを明らかにした。」 to 「その一つ一つが、証拠が何ではないのかを示した。」 to preserve the original idea of ruling out what the evidence was not.
The updated file was read back after the GitHub write.

## Subtitle layout preflight — not final line breaks
Longest current Japanese text entries (count excludes ID/speaker labels):
- EP02 DLG-EP02-029: 47 characters.
- EP02 DLG-EP02-019 and DLG-EP02-032: 33 characters each.
- EP03 DLG-EP03-031: 43 characters.
- EP03 DLG-EP03-001: 37 characters.
- EP03 DLG-EP03-035: 36 characters.
These are candidates for manual line splitting in the final subtitle layout. Do not force line breaks or infer display duration until actual approved audio and edit timing exist.

## Canon / continuity guardrails retained
- EP02: Nova's face, appearance, age, origin, and voice remain unapproved/unspecified. The Silence mechanism remains unexplained. The wrist gesture remains a clue, not a decoded instruction. The UNKNOWN VOICE remains unidentified.
- EP03: seven settlements remain unnamed and visually undefined. The mark remains partially obscured; its exact geometry, orientation, and meaning are not finalized. The blank center is not evidence of an eighth settlement. The Archive remains an institutional system, not a named antagonist.
- Do not introduce a monster, portal, new faction, named settlement, or explanatory cosmology in generated plates or overlays.

## Production gates still open
1. Creator review and script lock for EP02 and EP03.
2. JP Narrator Studio completion and human-approved audio. No substitute voice is authorized.
3. Measure actual episode runtime; 17:00 is a target, not a verified duration.
4. Subtitle proofreading against locked script and actual audio; create timecodes/SRT only after the audio exists.
5. Shot-by-shot continuity review against approved character/location references.
6. Asset provenance and applicable usage-term review before monetized publication.
7. iPhone full-length playback and final human release approval.

## Explicitly not done
No narration/dialogue recording, no audio generation, no subtitle timecode/SRT export, no still/video generation in this QA pass, no MP4 render, no public release, no main merge, no GitHub Actions, no paid service/credit use.
