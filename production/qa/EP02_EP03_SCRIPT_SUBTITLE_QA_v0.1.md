# EP02–EP03 Script / Japanese Draft Subtitle QA
Version: 0.1.0 | Date: 2026-12-05 JST
Status: IDENTITY/COVERAGE CHECK PASSED; LANGUAGE REVIEW IN PROGRESS; NOT LOCKED

## Scope and source revisions
- EP02 screenplay: `docs/EPISODES/EP02_SCREENPLAY_v0.1.md`, SHA-1 `ba6e3af2699c74e681f1b08376bf44b6e9920b75`.
- EP03 screenplay: `docs/EPISODES/EP03_SCREENPLAY_v0.1.md`, SHA-1 `9fc180dcdfc847c7cf000e50cfce16ea364d0a3`.
- EP02 Japanese translation draft: `production/subtitles/EP02_ja_translation_v0.1.md`, current blob SHA `cc5d530b2d9de79213e797f662d27d8fe70aeb2c`.
- EP03 Japanese translation draft: `production/subtitles/EP03_ja_translation_v0.1.md`, current blob SHA `e145f082f089806df2ebfde89ef5cce8351712bd` (2026-12-05 header count and translation corrections).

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

Additional line-level proofreading (2026-12-05):
- EP02 NAR-EP02-010: 「二つの答え」→「二つの観測結果」, preserving the scene's two observations rather than implying two answers.
- EP02 DLG-EP02-012: 「見られる場所じゃないところ」→「彼らに見られる場所じゃない」 for clearer, more natural dialogue while keeping the observers unidentified.
- EP03 NAR-EP03-011: 「その印の何かを見覚えていた」→「その印に何か見覚えがあるようだった」 to correct unnatural Japanese without defining what Nova recognizes.
- EP03 NAR-EP03-012: 「名前を与えようとはしなかった」→「名を与える準備ができていなかった」 to preserve “was not ready” rather than implying a deliberate refusal.
- Both subtitle files were fetched again after update and the exact replacements were verified. These are draft translation corrections; full creator proofread and audio sync remain open.

## Subtitle layout preflight — not final line breaks
Longest current Japanese text entries (count excludes ID/speaker labels):
- EP02 DLG-EP02-029: 47 characters.
- EP02 DLG-EP02-019 and DLG-EP02-032: 33 characters each.
- EP03 DLG-EP03-031: 43 characters.
- EP03 DLG-EP03-001: 37 characters.
- EP03 DLG-EP03-035: 36 characters.
These are candidates for manual line splitting in the final subtitle layout. Do not force line breaks or infer display duration until actual approved audio and edit timing exist.

## Visual prompt canon correction
- The parent EP02/EP03 previs shotlist described Nova in EP02-SQ05 as a “child-sized silhouette”, which introduced an unapproved age/body-size cue. Replaced it with “distant human silhouette” and explicitly prohibited age/body-size cues. Updated shotlist blob SHA: `9fc3b5664587af8fa2dac455bb01b2fb101704cc`; readback verified.
- EP02 annex continuity audit (2026-12-05): found that the SQ03 candidate's industrial corridor details were not carried consistently into the SQ07–SQ11 supplement prompts. Updated the parent and supplement shotlists with a provisional shared corridor anchor: narrow industrial corridor, archive racks against metal framing, grooved hard floor, restrained warm practical lamps, cool slate shadows, and consistent practical-light direction. The anchor is a production proposal, not locked world canon.
- The SQ03 r01 image remains an unapproved candidate. Its red sensor is optional/non-canonical, and its horizontal dust boundary may be too strong; later plates should keep the boundary subtle and should not invent additional doors, branches, or definitive floor-plan geometry.
- Updated parent shotlist blob SHA: `75ac636a42475be3b564e3c0aadae24a2f84f64d`; updated supplement blob SHA: `cf4666e655628d4673999d513082826581fe916b`. Both files were fetched after write and the continuity additions were verified.
- SQ03 r01 framing preflight: inspected the actual 1672 × 941 PNG. Its ratio is effectively 16:9, so no meaningful landscape crop is required; 2–3% editorial push-in appears compositionally feasible. 720p downscale is supported by source dimensions; 1080p requires modest upscaling and iPhone-timeline review. The near-frame-wide bright dust boundary is stronger than the screenplay's restrained effect, and the red indicator is visually prominent but non-canonical. Asset record updated; image remains unapproved and rights review remains open.
- No image was generated in this pass. Candidate crop review, creator approval, and applicable terms review remain open.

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


## EP02-SQ04 visual candidate intake — 2026-12-10
- Generated one macro insert candidate for EP02-SQ04-SH001, showing a gloved hand and pencil nudging a metal washer on a hard floor in an industrial archive corridor. No face, readable text, settlement name, logo, or explicit Silence mechanism is depicted.
- Local PNG: `a_cinematic_photorealistic_close_up_macro_scene_i.png`, 1672×941 RGB, 2,073,366 bytes, SHA-256 `1e5ea6849ecfcfa57f18948e26b172cdf60d7c9e7b8721968eafed3023e3b4f6`.
- Asset manifest: `production/assets/EP02-SQ04-SH001_r01_asset_record.md`; iPhone edit card: `production/edit-cards/EP02-SQ04-SH001_iPhone_edit_card_v0.1.md`. Both files added to the feature branch.
- Status remains GENERATED CANDIDATE / NOT APPROVED FOR FINAL CUT. Compare floor/light direction with SQ03 candidate; creator approval and current applicable terms review are still required. Binary PNG remains local to the current session and is not in the GitHub repository.
- A separate generated promotional composite from this pass was excluded from production because it introduced unapproved character/location/city visuals and inaccurate episode/runtime text. It is not part of the asset library.
- No video clip, audio, or MP4 was generated/exported.
