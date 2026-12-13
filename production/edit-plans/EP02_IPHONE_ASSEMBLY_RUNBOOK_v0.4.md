# THE LAST MERIDIAN — EP02 iPhone Assembly Execution Pack v0.4
Date: 2026-12-13 JST
Status: EDIT EXECUTION SPEC READY / PICTURE ASSET RECOVERY & APPROVAL HOLD / NOT A FINAL CUT

## 1. Version and evidence reconciliation
This v0.4 operationalizes the supplied `TLM_EP02_ASSEMBLY_RUNBOOK_v0.3_2026-12-11.md`, the supplied `TLM_MASTER_RECOVERY_INDEX_v0.2.2_2026-12-11.md`, and the supplied `TLM_EP02_MEDIA_RECOVERY_v0.4_2026-12-11.md` against current GitHub production sources.

- Current story authority: `docs/SERIES_BIBLE.md`, `docs/EPISODES/EP02_SCREENPLAY_v0.1.md` (development draft), and `production/edit-plans/EP02_picture_edit_blueprint_v0.1.md`. EP02 is the sealed records annex / stopped-time zone story with Aria and Nova only. Older train / Elian / first-city proposal text in the Notion history is superseded and must not be used.
- Runtime target: 1,020 seconds / 17:00, planning allocation only. It is not a measured runtime or locked timecode.
- Editorial coverage: 61 planned shots (SQ01–SQ11 five each, SQ12 six); 12 sequences.
- Recovery chronology: EP02 media recovery v0.4 (2026-12-11) reports 11 files (v0.6 silent master + 10 sequence previews), and SQ03/SQ04 previews absent at that checkpoint. Later coverage review r03 (2026-12-12) reports updated SQ03 r02, SQ04 r02, SQ06 r03, SQ12 r02 and 12 sequence representative candidates total. Therefore r03 supersedes the earlier SQ03/SQ04-missing status for candidate preview coverage, but it does not fill the 49 missing individual shot previews.
- r03 technical reel: 62.000 seconds, H.264, 1920×1080, 24fps, 1,488 frames, 13,465,180 bytes, SHA-256 `f1b64791c718d0673b9f68c433ede709d299bff1f66c5f97f3c01a1795320337`; historical ffprobe and full decode PASS; silent. This is a representative review reel, not the 17-minute episode.
- v0.6 master animatic: 67.708333 seconds, H.264, 1920×1080, 24fps, silent, SHA-256 `ef18ccf3d19fd495761882d92cae16c7aa48819d9634373e93604af5b6bb3c62`; historical technical checks PASS; not a finished episode.
- Current session attachment inventory includes the three Markdown index/runbook/recovery reports only. No MP4 or recovery ZIP binary is attached in this session. Do not claim the historic files were re-opened or re-tested here.

## 2. Sequence readiness summary
| Sequence | Target | Shots | Representative candidate | Missing individual previews | Narration | Dialogue | State |
|---|---:|---:|---|---:|---:|---:|---|
| SQ01 The Unlisted Entrance | 00:00–01:20 | 5 | TLM_EP02_SQ01_SH001_r01_preview.mp4 | 4 | 4 | 1 | HOLD |
| SQ02 A Fresh Trace | 01:20–02:45 | 5 | TLM_EP02_SQ02_SH001_r01_preview.mp4 | 4 | 2 | 2 | HOLD |
| SQ03 The Threshold | 02:45–04:10 | 5 | TLM_EP02_SQ03_SH001_r02_threshold_preview.mp4 | 4 | 2 | 1 | HOLD |
| SQ04 The Small Test | 04:10–05:35 | 5 | TLM_EP02_SQ04_SH001_r02_washer_preview.mp4 | 4 | 2 | 0 | HOLD |
| SQ05 Someone Moves | 05:35–07:00 | 5 | TLM_EP02_SQ05_SH001_r01_preview.mp4 | 4 | 2 | 4 | HOLD |
| SQ06 The Wrist | 07:00–08:30 | 5 | TLM_EP02_SQ06_SH001_r03_matched_hands_preview.mp4 | 4 | 2 | 6 | HOLD |
| SQ07 The Zone Changes | 08:30–10:00 | 5 | TLM_EP02_SQ07_SH001_r01_preview.mp4 | 4 | 2 | 4 | HOLD |
| SQ08 The Offer | 10:00–11:30 | 5 | TLM_EP02_SQ08_SH001_r01_preview.mp4 | 4 | 2 | 6 | HOLD |
| SQ09 The Shifting Edge | 11:30–13:00 | 5 | TLM_EP02_SQ09_SH001_r01_preview.mp4 | 4 | 0 | 4 | HOLD |
| SQ10 The Copy That Stays | 13:00–14:30 | 5 | TLM_EP02_SQ10_SH001_r01_preview.mp4 | 4 | 2 | 4 | HOLD |
| SQ11 The Direction | 14:30–16:00 | 5 | TLM_EP02_SQ11_SH001_r01_preview.mp4 | 4 | 2 | 4 | HOLD |
| SQ12 One Second Out of Place | 16:00–17:00 | 6 | TLM_EP02_SQ12_SH001_r02_clock_preview.mp4 | 5 | 2 | 2 | HOLD |

- Total: 61 editorial shot IDs; 12 representative candidates; 49 individual shot previews unverified; 24 narration cues; 38 dialogue cues; 62 voice cues total.
- Voice recording status remains NOT DONE / NOT APPROVED. No cue timestamps may be fabricated.
- All 61 picture shots remain editorial plans, not approved shot assets. Representative candidate does not approve all five/six planned shots in its sequence.

## 3. Shot-level execution ledger
Use `EP02_61SHOT_IPHONE_ASSEMBLY_EXECUTION_LEDGER_v0.4.csv` as the per-shot source of truth for target windows, picture beat, candidate preview, current-session availability, sequence-level NAR/DLG cue inventory, MUS/SFX cue references, sync design, canon guards, and next action. The NAR/DLG IDs are repeated at sequence scope for editing reference only; they are NOT assigned to individual shots, timed, recorded, or conformed. Do not treat the CSV as a shot-level dialogue timing sheet. Do not overwrite the earlier shot map or cue map.

## 4. iPhone editing procedure
1. In iPhone Files, save the recovery ZIP as a new working copy. Preserve the source archive and original MP4s; never overwrite them. The uploaded Markdown index is not the ZIP itself.
2. Restore the matching v0.6 master, all 12 representative preview MP4s, and per-file manifest. Compare exact filename, byte size and SHA-256 with the historical recovery manifest. If a file is absent or hash-mismatched, quarantine it; do not substitute a similarly named file.
3. In VLLO (or the user's available free iPhone editor), create a new project at 1920×1080 / 24fps only if the editor supports it without paid export. If not, preserve source files and record the editor's actual output settings; do not silently change project specs.
4. Assemble in sequence order SQ01→SQ12 using the 61-shot ledger. The 12 SH001 candidates are reference plates only. Do not stretch them to fill 17:00, duplicate them to impersonate missing shots, or treat the 62-second review reel as the episode.
5. For each shot, verify location/axis/props/character framing and predecessor/successor state. Hold series-wide palette, lens, contrast, grain, and black level until EP01 approved master/reference frames are recovered.
6. Keep NAR, DLG, MUS, SFX as separate tracks. Use only approved JP Narrator Studio stems. Current 24 NAR + 38 DLG cues are recording prep only; all 62 remain unrecorded/unapproved. Do not import EP01 narration as an EP02 substitute.
7. Add terminal UI, exact text, location codes, clock text and Japanese subtitles in post only after script/audio lock and proofreading. Do not use generated text in image assets.
8. Preserve intentional silence and canon constraints: same annex corridor, no train/Elian, no Nova face/age/origin/voice invention, wrist gesture unexplained, no monster/portal, SQ11 exactly seven uneven clicks, and no eighth click.
9. Export a new revision, never over the source. Re-import the exported file into iPhone Files/player; verify full playback, metadata, duration, audio/subtitle streams, file size and SHA-256 before marking technical PASS.
10. Record creator review separately from technical PASS. Human approval is required before any public release; posting remains manual.

## 5. Sequence-specific hard gates
- SQ01: same sealed annex exterior and door; first two ticks with the late interval; no readable invented signage.
- SQ02: latch condensation, paper fiber, clean screw heads, evidence sleeve; preserve the adjacent service recess.
- SQ03: paper strip visibly stops at the dust boundary; current r03 candidate does not fully show this action — missing shot coverage required.
- SQ04: first washer unstable stop and second washer near-side outcome are distinct; current r03 candidate is only a washer/pencil plate and does not prove both tests.
- SQ05: distant silhouette only; face remains obscured.
- SQ06: wrist gesture remains incomplete and unexplained.
- SQ07: small indicator/particle movement only; no full collapse or invented threat.
- SQ08: boundary continues along wall and ceiling in the same corridor.
- SQ09: dust behavior reverses; seven-click motif is reserved for SQ11.
- SQ10: archive prompt is neutral system UI; Aria withholds Nova's location; post overlay only.
- SQ11: seven uneven clicks exactly; do not quantize or add an eighth.
- SQ12: clock advances once then jumps backward; final terminal hook must match locked screenplay; clean cut to black and silence.

## 6. Completion gates
- [ ] Actual recovery ZIP and its source manifest are present in the current iPhone Files workspace and hash-verified.
- [ ] EP01 v2 approved visual master/reference frames recovered and compared before series look lock.
- [ ] All 61 shots have actual source media, provenance, version, SHA-256, technical decode and creator approval.
- [ ] All 24 narration + 38 dialogue cues have approved recordings, human listening and measured timing.
- [ ] All 12 sequences pass location/axis/prop/character/continuity and sound-motif review.
- [ ] Music/SFX assets pass rights and source checks; all stems remain separate.
- [ ] Japanese subtitles and UI overlays are proofread and conformed to approved audio.
- [ ] 15–18 minute actual assembly is measured (17:00 target); no artificial stretch or duplicated placeholder coverage.
- [ ] Full decode, audio, subtitles, loudness/true peak and full iPhone playback QA pass.
- [ ] Creator sign-off is recorded before manual publication.

## 7. Current decision
The assembly plan and per-shot execution ledger are ready. Picture editing itself remains blocked by the missing current-session media binaries and 49 individual shot previews, plus unrecorded/unapproved voice cues. The next production action is source ZIP/media restoration and verification, followed by missing-shot production in screenplay order. This package does not claim EP02 complete.

## 8. Source fingerprints
- EP02 screenplay blob: `ba6e3af2699c74e681f1b08376bf44b6e9920b75`.
- Picture edit blueprint blob: `071869d36b522dfe8d5a8e4cb0ebc0bc63fdcbf0`.
- 61-shot breakdown blob: `aa0e6aced0723d342a687cda01a7fce13c988134`.
- 61-shot asset map blob: `99cc8e6a162c55cca8afaccf833449e53bf8a684`.
- 61-shot sound cue map blob: `b1768ac9112b5580aab8ddddaf6c61bebb6f7b0d`.
- Narration cue sheet blob: `90f4727899b5c3da7c7184292e099c779763edf2`.
- Dialogue cue sheet blob: `97190202c0064afa6c846ecad80bd72b9008fba0`.
- r03 coverage QA blob: `a200165303c0db07b5d3c8f30972bb56efc04d64`.
- v0.4 recovery README blob: `c73ab5ee717830698c7d546d7053e3e178d0e583`.
