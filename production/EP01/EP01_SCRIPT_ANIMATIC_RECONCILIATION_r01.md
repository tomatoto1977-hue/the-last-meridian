# THE LAST MERIDIAN — EP01 Script / Picture-Only Animatic Reconciliation r01

Date: 2026-12-16 JST
Status: DESK AUDIT COMPLETE / VISUAL CONTENT VERIFICATION BLOCKED / NOT APPROVED FOR PRODUCTION LOCK

## Purpose
Compare the located EP01 screenplay v0.2.0 with the best-documented picture-only animatic v0.3 without changing either source. This is a source-record reconciliation, not a claim that the MP4 was watched in this session.

## Sources and confidence
- Screenplay: `docs/EPISODES/EP01_SCREENPLAY_v0.2.md`, version 0.2.0, blob SHA `3e03b860b5bb6311389b9af26fe34fad231f30f2`. Header: DRAFT / NOT PRODUCTION-LOCKED.
- Picture-only record: Notion design record, entry dated 2026-12-11, filename `THE_LAST_MERIDIAN_EP01_PICTURE_ONLY_v0.3.mp4`.
- Recorded v0.3 properties: 16:48 (1008s), 1280×720, 12fps, H.264 + AAC stereo 48kHz, 304,804,470 bytes; recorded SHA-256 `0a6885950e90a069f1ea414c38573c09bbb705fec7c75cb970581c764e24a6b1`.
- Recorded construction: 3 storyboard sheets × 12 panels = 36 panels, edited as 36 long shots of 28s each, labelled SQ01–SQ12. Slow zoom/pan, fades, series ID, sequence lower label and layered ambient BGM. No narration or dialogue.
- Historical technical QA is recorded as ffprobe PASS, full FFmpeg decode PASS, no black screen >=0.5s, no freeze >=5s, six sample frames extracted. These are historical records, not fresh tests in this session.
- The MP4 binary and QA text were not retrievable from the current GitHub working branch or current runtime during this audit. The SHA and technical facts remain historical metadata, not fresh binary verification.

## Key finding
The screenplay has 12 sequences and assigns 6–7 planned shot IDs to each sequence (EP01-SQxx-SH001–006/007). That implies 72–84 planned shot slots, whereas v0.3 is recorded as 36 long-shot panels: 3 panels per sequence. This is not automatically a story contradiction: a 28-second panel may cover multiple screenplay beats. However, no shot-by-shot mapping, source storyboard sheet images, or current MP4 frames were available to prove that each beat is visually covered. Therefore the script-to-picture match is UNVERIFIED, not PASS.

## Sequence timing reconciliation
Screenplay target ranges are approximate scene targets; the v0.3 record uses 12 equal 84-second sequence labels. The arithmetic below compares screenplay nominal targets (range start to end) against an equal 84-second v0.3 allocation. It is a diagnostic only; the actual edit may use non-uniform internal cuts.

| Sequence | Script target | Script nominal | v0.3 equal allocation | Difference |
|---|---:|---:|---:|---:|
| SQ01 THE GAP | 00:00–01:15 | 75s | 00:00–01:24 | +9s |
| SQ02 THE RECORDS NAVIGATOR | 01:15–02:40 | 85s | 01:24–02:48 | -1s |
| SQ03 THREE INDEPENDENT CLOCKS | 02:40–04:05 | 85s | 02:48–04:12 | -1s |
| SQ04 THE CAMERA THAT REMEMBERED | 04:05–05:30 | 85s | 04:12–05:36 | -1s |
| SQ05 THE OTHER ARIA | 05:30–07:00 | 90s | 05:36–07:00 | -6s |
| SQ06 THE TEST | 07:00–08:30 | 90s | 07:00–08:24 | -6s |
| SQ07 THE MARK | 08:30–10:00 | 90s | 08:24–09:48 | -6s |
| SQ08 THE WARNING | 10:00–11:30 | 90s | 09:48–11:12 | -6s |
| SQ09 THE GESTURE | 11:30–13:00 | 90s | 11:12–12:36 | -6s |
| SQ10 THE UNVISITED RECORD | 13:00–14:30 | 90s | 12:36–14:00 | -6s |
| SQ11 THE COPY | 14:30–16:00 | 90s | 14:00–15:24 | -6s |
| SQ12 THE DATE | 16:00–17:00 | 60s | 15:24–16:48 | +24s |

Total screenplay nominal target = 1020s (17:00); v0.3 = 1008s (16:48), 12s shorter overall. Equal 84s labels create a distribution mismatch: the opening is 9s longer, SQ02–SQ04 are each 1s shorter, SQ05–SQ11 are each 6s shorter, and the ending is 24s longer than the screenplay's nominal SQ12 target. If the v0.3 labels are indeed equal-duration sequence cards, their timing does not follow the screenplay's scene targets. Confirm actual label boundaries from the MP4 before editing.

## Story-beat coverage checklist (source-driven; visual evidence not available)
| Sequence | Required visual beats from screenplay | Script cues/dialogue to place against picture | Status |
|---|---|---|---|
| SQ01 | Clock wall; seven synchronized displays; crowd continues through missing minute; case/transit discrepancy; clock settles | NAR-001–004 | Visual proof unavailable |
| SQ02 | Aria at records station; three independent records; paper timestamps with blank minute | NAR-005–008; ARIA DLG-001 | Visual proof unavailable |
| SQ03 | Integrity checks; matching gap; no anomaly result; transient search result vanishes; paper identifiers remain | NAR-009–011; ARIA DLG-002–003 | Visual proof unavailable |
| SQ04 | Camera archive gap; unavailable raw segment; cached thumbnail with dark vertical shape; isolated export | NAR-012–013; ARIA DLG-004 | Visual proof unavailable |
| SQ05 | Empty concourse; second Aria appears; wrist gesture; clip ends; live view empty | NAR-014–015; ARIA DLG-005 | Visual proof unavailable |
| SQ06 | Hash/signature/calibration checks; room geometry comparison; printed still; badge record says Aria stayed at station | NAR-016–018; ARIA DLG-006 | Visual proof unavailable |
| SQ07 | Three-stroke crossed mark; unsuccessful symbol searches; untitled locked file; access denied; review request | NAR-019–020 | Visual proof unavailable |
| SQ08 | Damaged audio channel; waveform/audio separation; warning heard; unknown identity remains unresolved | NAR-021; UNKNOWN DLG-001–003; ARIA DLG-007 | Visual proof unavailable |
| SQ09 | Two fingers touch left wrist; three-short/one-long pulse; relationship not proven; Aria records observation | NAR-022–023 | Visual proof unavailable |
| SQ10 | Untitled record metadata; sealed annex location; no visit in travel record; subject field ARIA VOSS | NAR-024–025; ARIA DLG-008 | Visual proof unavailable |
| SQ11 | Central archive auto-correction request; paper/still/audio evidence; encrypted local copy; envelope sealed; review status | NAR-026–028 | Visual proof unavailable |
| SQ12 | Future date; independent clock check; recorded Aria mouths words with no audio; RETURNED status; black screen | NAR-029–030 | Visual proof unavailable |

## Audio and subtitle compatibility
- v0.3 is explicitly picture-only: no narration or dialogue. The 30 narration cues and 11 dialogue cues in the current cue sheet are not embedded in the animatic.
- Japanese subtitles are not yet aligned to recorded speech; no approved voice takes exist.
- Recorded Aria must remain silent; do not invent the missing line.
- UNKNOWN VOICE must remain unidentified; do not attribute it to Elian.
- Any final subtitle timing must be measured against approved final audio, not estimated from the picture-only timeline.

## Required remediation before production-lock
1. Recover the exact v0.3 MP4 binary (or provide the newest export) and independently verify SHA-256, ffprobe, full decode, and representative frames/audio.
2. Extract/inspect all 36 panels and create a 36-row shot map with columns: panel ID, sequence, visual description, screenplay SH IDs covered, required prop/UI/evidence, continuity notes, source asset/license, and pass/hold.
3. Confirm actual SQ label boundaries. Retiming target should follow screenplay scene targets unless a deliberate editorial timing change is approved.
4. Verify all essential story beats in the checklist above, especially the three independent records, the other Aria, the warning, the wrist gesture, the annex subject record, and the future date/RETURNED reveal.
5. Resolve Aria visual identity/wardrobe and continuity; build evidence UI with legible, internally consistent timestamps and source labels.
6. Add approved English narration/dialogue stems only after creator approval of wording and voice; keep dry stems separate from BGM/SFX.
7. Create Japanese subtitles from the final approved script and align them to measured audio.
8. Listen to BGM and all voices on iPhone; clear exact asset rights and attribution; complete full-length iPhone playback/sync QA.
9. Obtain explicit creator creative approval before marking production-locked or publishing.

## Current decision
- EP01 screenplay v0.2.0: suitable as a DEVELOPMENT BASE for reconciliation; NOT approved as production-locked by this audit.
- Picture-only animatic v0.3: historical technical QA reported PASS; creative/script alignment NOT VERIFIED; not a final film.
- Production lock: HOLD.
- No source screenplay or MP4 was modified. No audio generated. No merge, Actions, deploy, publication, paid service, or credential use.

## Next best action
Recover the exact MP4 or attach the newest export. Once the binary is available, complete frame-by-frame visual mapping and decide whether v0.2.0 can be approved unchanged or needs a narrowly scoped revision.
