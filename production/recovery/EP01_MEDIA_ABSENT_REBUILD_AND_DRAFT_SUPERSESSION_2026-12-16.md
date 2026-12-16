# THE LAST MERIDIAN — EP01 Recovery Decision & Draft Supersession Notice
Date: 2026-12-16 JST
Branch: feat/ep01-production-foundation
Status: CANON RECONCILIATION / RECOVERY PLAN / NO MEDIA BINARIES RECOVERED

## 1. Trigger and confirmed constraint
The creator confirmed on 2026-12-16 that no EP01 MP4, source-image archive, or recovery ZIP is available in their iPhone Files/iCloud Drive. Do not ask the creator to re-upload a file that they have confirmed is absent.

The current GitHub repository contains text production records, shot trackers, prompts, asset registers, QA reports, and historical file metadata. The recursive tree audit recorded in `production/PRODUCTION_READINESS_AUDIT_2026-12-16_v0.1.md` found zero MP4/MOV/M4V/WAV/MP3/M4A/PNG/JPG/JPEG/WEBP/ZIP media binaries at the audited HEAD. A filename, panel marker, hash record, or prior successful QA report is not the binary itself.

## 2. Important correction to the immediately preceding assistant-created drafts
The following files were created on 2026-12-16 but are NOT authoritative and must not be used for production or canon:
- `docs/EPISODES/EP01_SCREENPLAY_v0.3.0_REBUILD_DRAFT.md`
- `production/EP01/EP01_74SHOT_STORY_REMAP_v0.1.csv`
- `production/audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r02.md`
- `production/subtitles/EP01_JAPANESE_SUBTITLE_TEXT_v0.1.md`

Reason: those drafts introduced a train/Nova ending into EP01 and thereby displaced the actual EP01 v0.2.0 ending. They also conflict with the 2026-12-11 Notion continuity lock and EP02's canonical sealed-records-annex setup. They are preserved as historical, non-authoritative work; do not delete or overwrite them. Their existence does not authorize their use. A future corrected revision must be based on the existing screenplay, shot tracker, visual continuity package, and current creator-confirmed canon.

## 3. Current EP01 story authority
- `docs/EPISODES/EP01_SCREENPLAY_v0.2.md`, blob `3e03b860b5bb6311389b9af26fe34fad231f30f2`, remains the latest located EP01 screenplay draft, not production-locked.
- It has 12 sequences and ends in SQ12 at Aria's private terminal: her identity record is dated one day in the future, the second independent clock agrees, Recorded Aria's lips move without audio, and the record status reads `RETURNED`. The final narration is “The missing minute had not ended. It had been waiting.”
- The EP01 ending is NOT a stopped-train encounter with Nova. Do not move EP04's “THE SILENT TRAIN” material into EP01 or EP02.
- The Series Bible is `docs/SERIES_BIBLE.md`, v0.1.0-draft, blob `92c1da87d33dc96217dfafaad69bddfe675ee696`.
- EP01 rules: Elian is not physically seen; UNKNOWN VOICE stays unidentified; the wrist gesture/three-one pulse/mark/future date remain unresolved; no invented city names, location codes, exact future date, or cosmological explanation.
- The 2026-12-11 Notion EP02 production packet's Section 9/10 and the Master Recovery Index v0.2.2 are higher-priority continuity evidence than earlier conflicting train-based planning text. EP02 remains the sealed records annex / same corridor / stopped-time zone story with Aria and Nova only. EP04 is “THE SILENT TRAIN”.

## 4. What the existing historical records actually prove
- Best-known historical EP01 quality-edited animatic: `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4`, approximately 18:02. Historical v1 picture retained; an interim ambience level correction is recorded. It is an animatic, not a finished film. Current bytes, checksum, ffprobe, decode, listening, and frame review are unavailable.
- Another historical EP01 picture-only v0.3 candidate is recorded as 16:48, 1280x720, 12fps, H.264/AAC, 304,804,470 bytes, SHA-256 `0a6885950e90a069f1ea414c38573c09bbb705fec7c75cb970581c764e24a6b1`. This is historical metadata only; its binary is unavailable.
- The v0.3 candidate was editorially HOLD. Its storyboard reused 36 long shots across 12 sequences and had material mismatches against the screenplay. SQ07–SQ09 and SQ12 were explicitly held. Technical decode PASS did not equal story acceptance.
- Existing 74-shot tracker v0.5 has 74 unique shot rows, all DRAFT. The “panel present” markers mean storyboard concept-panel claims only; no underlying PNG binaries are stored in the audited Git tree.
- Existing 12 concept insert pack and storyboard descriptions are metadata, not recoverable image files.
- Historical audio scans and LUFS values are not fresh verification. eSpeak narration was rejected; Elliot HD was only a selected candidate, not an approved final recording. Do not synthesize or substitute a voice without current rights and creator approval.

## 5. EP01 rebuild plan — use records, not invented assets
1. Preserve the existing v0.2.0 screenplay, 74-shot tracker v0.5, visual continuity package, conform audits, insert plan, subtitle draft, cue sheets, and all historical records.
2. Build a new additive shot-by-shot coverage/conform map from the v0.2.0 screenplay and 74-shot tracker. Identify each exact required visual beat, whether any historical evidence exists, and whether it must be recreated. Keep every asset state NOT RECOVERED / HOLD until the actual file exists.
3. Recreate only the genuinely missing visual assets as new, versioned stills using the visual continuity package. Do not invent Aria's approved face/costume or lock Nova's appearance. Use hands, profile, over-shoulder, silhouettes and non-identifying inserts where references are unapproved.
4. Replace generated screen text only with controlled, proofread editorial graphics. No invented settlement names, location codes or exact future date.
5. Rebuild the picture-only animatic from approved/recreated plates with measured screenplay timings; do not reuse unrelated motifs as fake coverage. First produce a short 30–60 second test export, then sequence-level review, then full 15–18 minute picture candidate.
6. Resolve Q-001–Q-010 only against real media: UI/timecode corrections, low/silent spans, character continuity, subtitle timing, natural narration, dialogue/music/SFX, iPhone playback, and rights/provenance.
7. Add approved audio stems only after exact voice asset rights and creator listening approval. Keep dialogue/narration/music/SFX separate. Retain deliberate silence.
8. Final acceptance requires actual MP4 bytes, SHA-256, ffprobe, full decode, representative frame review, audio listening/loudness/sync, subtitles, rights ledger, full iPhone playback/seek QA, creator sign-off, and a durable re-readable copy.

## 6. Sequence order and dependencies
- EP01 first: complete the screenplay-to-picture map, rebuild visual plates and picture candidate, then sound/subtitles/final QA.
- EP02 next: only after EP01 passes creator-approved completion gates; use the sealed annex canon and existing 61-shot/62-cue plan. Preserve its recovered historical structure records but do not call the 67.7-second silent animatic a complete episode.
- EP03 third: only after EP02; use the seven-independent-records premise, preserve the unresolved blank center, do not invent an eighth city, names or geography.
- Do not spend effort generating full EP02/EP03 media while EP01 remains the critical path. Non-destructive inventory and continuity checks may continue.

## 7. Preservation / safety
- Never treat old `/mnt/data/` paths as durable. No media bytes were found in current runtime.
- Notion is the durable index/decision record; GitHub holds source documents and text production records. Large media binaries need a real user-controlled durable storage location; a hash/index is not a backup.
- iPhone-only, free-first. No paid credits, subscriptions, credentials, GitHub Actions, merge, deploy, auto-post, or publication. Human approval remains mandatory.
- No historical files deleted or overwritten in this correction.

## 8. Current status
EP01: story source and 74-shot tracker recovered as text; media binaries absent; rebuild required. NOT COMPLETE.
EP02: text plans and historical recovery metadata exist; current binaries absent in repository audit; NOT COMPLETE.
EP03: text plans and previs metadata exist; current binaries absent in repository audit; NOT COMPLETE.
