# EP02 iPhone Assembly Runbook v0.4

Date: 2026-12-15 JST  
Branch: `feat/ep01-production-foundation`  
Status: CONSOLIDATED EXECUTION RUNBOOK / SOURCE MEDIA WAITING / NOT A COMPLETED EPISODE

## 1. Purpose and release boundary

This revision consolidates the 2026-12-11 EP02 Assembly Runbook v0.3 with the current 61-shot acceptance matrix and 62-cue audio crosswalk. It is an iPhone-first execution order; it does not replace the screenplay, canonical shot map, continuity lock, or creator approval.

- EP02: `THE GIRL OUTSIDE TIME`
- 12 sequences / 61 shots / 1,020 seconds target (17:00)
- Audio inventory: 24 narration + 38 dialogue = 62 cues
- Screenplay v0.1.0 is a development draft, not production-locked.
- EP02 v0.6 is a 67.708333-second silent structural animatic, not the full episode.
- No cue has approved recorded audio. No full 17-minute picture edit exists.
- EP01 v2 and EP02 v0.6 binaries are not available in the current session.

## 2. Canon and continuity lock

- EP02 remains in the sealed records annex / same corridor / stopped-time zone, with Aria and Nova.
- Do not reintroduce the rejected train/station premise, a separate library, or Elian.
- Nova's age, face, body identity, costume, voice, origin and history remain unapproved. Aria's final visual design also remains unapproved. Use back views, silhouette, hands and cropped framing until creator-approved references exist.
- Do not explain The Silence, the wrist gesture, seven clicks, the unknown voice, or the location beyond the established facts.
- Do not add monsters, portals, magic beams, new factions, new corridors, invented map geometry, city names or a completed common symbol.
- Do not lock series-wide lens, palette, lighting, grain, contrast, black level or subtitle typography until the EP01 approved visual master is recovered and compared.
- Generated images must not contain readable UI, codes, timestamps or subtitles. Add exact text later as proofread editor overlays.

## 3. Authority files

| Purpose | Canonical file |
|---|---|
| Script / story wording | `docs/EPISODES/EP02_SCREENPLAY_v0.1.md` |
| Series constraints | `docs/SERIES_BIBLE.md` |
| 61-shot target ledger | `production/shotlists/EP02_61_SHOT_ASSET_MAP_r01.md` |
| Per-shot technical/action/continuity QA | `production/qa/EP02_61_SHOT_ASSET_ACCEPTANCE_MATRIX_r01.md` |
| Picture timing and sequence editorial intent | `production/edit-plans/EP02_picture_edit_blueprint_v0.1.md` |
| Narration cue wording | `production/audio/EP02_NARRATION_CUE_SHEET_v0.1.md` |
| Dialogue cue wording | `production/audio/EP02_DIALOGUE_CUE_SHEET_v0.1.md` |
| 62-cue sequence crosswalk and track design | `production/audio/EP02_62_CUE_AUDIO_ASSEMBLY_CROSSWALK_r01.md` |
| SQ03/SQ04 physical action gate | `production/shotlists/EP02_SQ03_SQ04_PHYSICAL_ACTION_COVERAGE_PLAN_v0.1.md` |
| Historical candidate delta | `production/shotlists/EP02_ASSET_INVENTORY_DELTA_2026-12-14.md` |

## 4. 17-minute sequence target map

All windows below are targets from the screenplay and picture blueprint, not measured timecodes.

| Sequence | Target window | Duration | Editorial focus |
|---|---:|---:|---|
| SQ01 — The Unlisted Entrance | 00:00–01:20 | 80s | Closed annex / late second tick |
| SQ02 — A Fresh Trace | 01:20–02:45 | 85s | Condensation / fiber / latch |
| SQ03 — The Threshold | 02:45–04:10 | 85s | Paper edge stops at the dust boundary |
| SQ04 — The Small Test | 04:10–05:35 | 85s | Two-washer physical test |
| SQ05 — Someone Moves | 05:35–07:00 | 85s | Silhouette moves inside stopped dust |
| SQ06 — The Wrist | 07:00–08:30 | 90s | Incomplete two-finger gesture |
| SQ07 — The Zone Changes | 08:30–10:00 | 90s | Brief motion return / warning |
| SQ08 — The Offer | 10:00–11:30 | 90s | Boundary extends along wall/ceiling |
| SQ09 — The Shifting Edge | 11:30–13:00 | 90s | Dust relationship reverses / far door changes |
| SQ10 — The Copy That Stays | 13:00–14:30 | 90s | Aria refuses to send Nova's location |
| SQ11 — The Direction | 14:30–16:00 | 90s | Seven uneven clicks / no explanation |
| SQ12 — One Second Out of Place | 16:00–17:00 | 60s | Clock reversal / final record hook |

Total: 1,020 seconds. Do not stretch 5–6 second representative previews to fill these windows.

## 5. iPhone-first execution order

### Gate A — Recover exact source binaries

1. Search Notion and existing private Library for the exact package name `TLM_MASTER_RECOVERY_v0.2.2_2026-12-11.zip`.
2. Do not confuse it with `TLM_EP01_EP02_RECOVERY_SNAPSHOT_2026-12-11.zip`; they are different archives with different sizes and hashes.
3. If the v0.2.2 ZIP is found, save the original into iPhone Files and make a separate working copy. Do not overwrite or rename the original.
4. Verify archive integrity, entry count and per-file SHA manifest against the recorded index. The recorded historical values are not a substitute for checking the retrieved bytes.
5. Recover EP01 v2 and EP02 v0.6 from the archive/register only if the actual binary is present. Record which files are missing. Do not assume a filename or old `/mnt/data` path proves the file exists.
6. If the ZIP itself cannot be retrieved after Notion/Library/attachment search, request only that exact ZIP as the next required input; do not ask for unrelated screenshots or re-upload files already available.

### Gate B — Establish visual/audio reference

1. Inspect EP01 v2 first. Compare corridor architecture, practical lighting, camera axis, color, grain, black level, clock/tick motif, wrist gesture and any approved marks.
2. Keep all series-look values provisional until creator review. Historical LUFS and codec values are not re-measured facts.
3. Inspect EP02 v0.6 as a structural reference only. Its old lantern/shelving imagery is provisional, not canon.
4. Do not use candidate storyboards as approved final art without creator review, provenance and rights checks.

### Gate C — Build picture in shot-ID order

1. Open the 61-shot asset map and work sequence by sequence, starting SQ01.
2. For every shot, identify exact source binary, source revision, provenance, rights state and SHA-256.
3. Complete technical integrity, action proof, continuity review and human review independently in the 61-shot acceptance matrix.
4. A representative preview, still, slow zoom or dissolve does not count as required physical motion.
5. SQ03-SH005 must visibly show the paper leading edge reaching and stopping at the same boundary coordinate while the trailing section continues slight movement.
6. SQ04 must show the first washer's continuous roll/partial crossing/angled stop and the second washer remaining near-side; no hidden groove, magnet, support or cut may conceal the result.
7. Only after all required shots for a sequence pass review, assemble its picture and preserve a new revision. Keep prior versions.

### Gate D — Record and conform audio

1. Wait for JP Narrator Studio's approved recording workflow and creator-approved voice/performance assignments.
2. Use the 62-cue crosswalk: 24 NAR IDs and 38 DLG IDs, in sequence order.
3. Keep DX, VO, SFX, ROOM, MUS and SUB on separate tracks. No eSpeak or unapproved substitute voices.
4. Record one file per cue/take; retain exact cue ID, take number, source wording, format, duration, measured levels, SHA-256 and approval status.
5. Do not invent cue timecodes. Measure them from actual approved audio after picture timing is stable.
6. Preserve silence and ambiguity. Seven uneven clicks belong in SQ11, not SQ09. Do not use a sound cue to explain The Silence or decode the wrist gesture.
7. Japanese subtitles are conformed only after script and actual approved English audio are locked.

### Gate E — Export, verify and human approval

1. Export a new revision; never overwrite a prior candidate.
2. Verify file size, duration, resolution, frame rate, codecs, stream count, full decode, SHA-256 and representative picture/audio.
3. Play the entire episode on iPhone; check cuts, black frames, sync, dialogue intelligibility, silence, click pattern, UI text and Japanese subtitles.
4. Record creator approval against the exact export hash.
5. Publication is manual and requires explicit creator approval.

## 6. Audio cue acceptance summary

| Category | Expected | Current state |
|---|---:|---|
| Narration IDs | 24 | Inventory verified; no audio recorded |
| Dialogue IDs | 38 | Inventory verified; no audio recorded |
| Combined cues | 62 | Crosswalk complete; timing not measured |
| Approved voice assignments | — | Not approved |
| JP Narrator Studio stems | — | Not verified in this project workspace |
| Japanese subtitles | — | Blocked until audio/script lock |
| Final mix / full-length listening | — | Not run |

## 7. Recovery archive identity — do not mix packages

| Archive | Recorded size | Recorded SHA-256 | Current availability |
|---|---:|---|---|
| `TLM_MASTER_RECOVERY_v0.2.2_2026-12-11.zip` | 6,615,774 bytes | `d827addc6f286630ae69de1089b89a8cb055e7259f111894f24f4144ee41670e` | Index recovered; ZIP binary not located in current session |
| `TLM_EP01_EP02_RECOVERY_SNAPSHOT_2026-12-11.zip` | 27,307,921 bytes | `cea5e64a4c2499a82008c7d290f4e991fd97c5f0e46278537f42bc4a29cb7eee` | Historical record only; ZIP binary not located in current session |

The v0.2.2 index reports 36 ZIP entries and a 35-file SHA manifest, with EP01 historical register (17 records) and EP02 historical register (19 records). These are historical verification records until the exact archive bytes are recovered and rechecked.

## 8. Release gates and present disposition

- EP01 master binary: NOT RECOVERED.
- EP02 v0.6 binary: NOT RECOVERED in current session.
- EP02 61-shot picture assets: not complete; acceptance matrix is HOLD pending actual files and review.
- EP02 62-cue audio: 0 approved recordings.
- 17-minute assembly: NOT BUILT / runtime not measured.
- Japanese subtitle conform: BLOCKED.
- Full-length iPhone QA: NOT RUN.
- Creator approval / release: NOT GRANTED.

**Overall: EP02 is NOT COMPLETE / NOT RELEASE-READY.**

## 9. Change log

2026-12-15 — Consolidated v0.3 runbook, canonical 61-shot ledger, acceptance matrix, cue sheets and 62-cue crosswalk. Added explicit distinction between the two 2026-12-11 recovery ZIPs. No media binaries generated, no audio recorded, no approval state changed.
