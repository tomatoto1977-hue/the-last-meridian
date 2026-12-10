# EP01 — iPhone Picture & Audio Remediation Card
Version: 0.1.0 | Date: 2026-12-10 JST
Status: EDIT PLAN / SOURCE MP4 NOT PRESENT IN THIS WORK SESSION

## Source facts
- Existing local artifacts previously recorded in `docs/EP01_QA_REMEDIATION.md`:
  - `the_last_meridian_ep01_quality_edit_v1.mp4` — approximately 18:02.
  - `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4` — same picture stream as v1 with provisional ambience adjustment; interim integrated loudness -28.9 LUFS.
- Neither MP4 is present in the current working file area and neither is committed to GitHub. No media was edited in this pass. Do not treat the previous local-file record as current file access.
- eSpeak narration sample was rejected. Do not use it.
- The Elliot HD profile is a selected candidate only; wait for JP Narrator Studio and the creator-approved voice workflow.

## Priority order
1. Correct generated text and labels (Q-001/Q-002).
2. Review the two abnormal low/silent spans in the actual MP4 (Q-003/Q-004).
3. Preserve intentional story silence; restore ambience only where picture/story requires it.
4. Add rights-cleared music/SFX only after asset intake.
5. Conform approved narration/dialogue and subtitles.
6. Export a review copy; verify on iPhone before replacing any master.

## Picture overlay replacements
| Defect | Remove | Replacement overlay | Placement / treatment |
|---|---|---|---|
| Q-001 | Generated text `00:00:60 GAP DETECTED` | `UNACCOUNTED INTERVAL` and, if a duration label is needed, `00:01:00` | Use editor-created text, not AI-generated lettering. Keep the label brief and neutral; do not imply a mechanism. |
| Q-002 | Illegible mixed-language city/station lettering | `RECORDS NAVIGATION STATION`, `SOURCE A`, `SOURCE B`, `SOURCE C` | Generic functional labels only. No settlement names, logos, invented agency names, or decorative techno-gibberish. Match one typeface, weight, size, and safe margin throughout. |

Overlay quality checks:
- Proofread every character at iPhone screen size.
- Keep text inside a 10% safe margin from all frame edges.
- Do not bake labels into the source still; use editable title/text overlays.
- Confirm the same label wording and typography in every repeated screen/insert.

## Audio anomaly review — exact locations in the recorded 18:02 v2 animatic
These are scan locations from the previous QA record, not current verified playback:
- Q-003: 787.96–830.41 seconds = 13:07.96–13:50.41 (approximately 42.45 seconds of low-level/silent audio).
- Q-004: 871.55 seconds to the end, approximately 18:02.01 = 14:31.55–18:02.01 (approximately 210.46 seconds near-silent).
- The spans are not automatically defects. The Silence is part of the story, but each absence must have a picture-supported beginning/end and an explicit editorial reason.

iPhone listening procedure:
1. Open the actual v2 MP4 in Files and play from at least 30 seconds before Q-003 through 30 seconds after it.
2. Record whether the picture depicts the missing-minute event, a deliberate transition, or ordinary activity. If it is a Silence event, retain it and document the exact shot range; if ordinary activity continues, restore only the required room tone/foley.
3. Repeat for Q-004: play from 14:00 to the end, including the final record reveal and end card/black frame.
4. Classify each interval as INTENTIONAL SILENCE, MISSING AMBIENCE, MISSING DIALOGUE/MUSIC, or SOURCE FILE ISSUE. Do not fill it with music by default.
5. If any narration/dialogue is absent, do not recreate it with a substitute voice. Leave a clearly marked HOLD until the approved recording exists.

## BGM and SFX assembly order
- Use the companion `EP01_MUSIC_SFX_CUE_SHEET_v0.1.md` for sequence-level intent.
- Import only assets with recorded source, license/terms, attribution, hash, and approval.
- Keep music and effects on separate tracks from narration/dialogue.
- Build the Silence cuts first; then add the sparse score around them. Never cover a deliberate silence with a continuous music bed.
- Do not use the interim -28.9 LUFS ambience value as a final mix target.

## iMovie / iPhone workflow
1. Save the source MP4 and a duplicate review copy in Files; never overwrite the only original.
2. Open iMovie, create a new 16:9 landscape project, and import the duplicate.
3. Split at the exact Q-001/Q-002 picture locations; cover generated text with a clean background/shape if needed, then add editable title text. If the underlying image cannot be cleanly covered, replace the affected shot with an approved clean still rather than painting over evidence.
4. For Q-003/Q-004, do not edit until the full interval has been listened to with picture. Preserve the original audio on a duplicate timeline for comparison.
5. Add only cleared BGM/SFX after the voice stems are approved. Keep voice dry and separate.
6. Export a low-resolution review copy first. Check text, transitions, silence boundaries, and full playback on iPhone.
7. Only after review, export the next candidate master and record exact filename, bytes, SHA-256, duration, dimensions, frame rate, codec, and reviewer decision.

## Acceptance checklist
- [ ] Q-001 corrected and frame-checked.
- [ ] Q-002 all generated text removed/replaced with approved overlays.
- [ ] Q-003 listened and classified with shot IDs.
- [ ] Q-004 listened and classified through the final frame.
- [ ] No substitute narration.
- [ ] Every imported music/SFX asset has rights/provenance evidence.
- [ ] Narration, dialogue, music and SFX are separate and intelligible.
- [ ] Full-length iPhone playback and seek test PASS.
- [ ] New MP4 technical metadata and SHA-256 recorded.
- [ ] Creator final approval recorded before publication.

## Current blockers
The source MP4s are not attached to this session, so Q-001/Q-002 cannot be edited and Q-003/Q-004 cannot be heard or classified here. JP Narrator Studio / approved voice assets are not yet available in this project workspace. This card is ready for the source file handoff; it is not evidence of a completed edit.
