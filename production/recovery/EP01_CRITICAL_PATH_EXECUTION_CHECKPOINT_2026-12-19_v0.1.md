# THE LAST MERIDIAN — EP01 Critical-Path Execution Checkpoint
Date: 2026-12-19 JST
Revision: v0.1
Status: EXECUTION CHECKPOINT / EP01 NOT COMPLETE / NO MEDIA MASTER CREATED
Repository: tomatoto1977-hue/the-last-meridian
Branch: feat/ep01-production-foundation
Readback HEAD at start: cf5927682922d97f3022f831904de3a96f794a2b

## 1. Active authority and supersession

Current active story baseline:
- `docs/MASTER_SERIES_ARCHITECTURE_10_CHAPTERS_300_EPISODES_v0.2.md` (2026-12-16; blob `ac2935b8d03a7f0e0403d5a8d439bfd5b97a0f81`).
- `docs/CHAPTER_01_EP001_EP030_DETAILED_EPISODE_BOARD_v0.1.md` (blob `efdcdd8d34d3571b0dcb38a6280f8854dc09e987`).
- `docs/EPISODES/EP01_SCREENPLAY_v0.4.1_SERIES_ALIGNED_VOICE_HOLD.md` (blob `91fd27bb9af3778f3cb4b98341775e387f10ff07`).
- `production/audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r03_v0.4.1.md` (30 narration / 11 dialogue cues; blob `6d47492b97e4317f763b0485fd5246aca7afcebc`).
- `production/subtitles/EP01_JAPANESE_SUBTITLE_TEXT_v0.4.1_SERIES_ALIGNED.md` (text only, unsynced; blob `222d264b4bbb1e1a251776056572b6f8d736dda2`).

Authority resolution:
- Earlier 2026-12-16 train-ending EP01 / train-starting EP02 rewrite drafts are preserved as historical proposals, not active production canon.
- The later 10-chapter / 300-episode architecture v0.2 and EP01 v0.4.1 explicitly keep EP01 free of a physical Nova appearance, train sequence, and Elian/Regent cameo; EP02 remains Nova's first direct encounter. Chapter board places THE SILENT TRAIN at EP04.
- Therefore do not reintroduce the earlier train rewrite into EP01 or EP02. The EP02 train draft v0.2.0 remains historical/unapproved.
- EP01 is the sole full-production priority. EP02 and EP03 may receive preservation, inventory, and non-destructive continuity preparation only until EP01 passes creator acceptance.

## 2. Freshly verified production evidence

- Branch `feat/ep01-production-foundation` exists; current readback HEAD before this checkpoint: `cf5927682922d97f3022f831904de3a96f794a2b` (2026-12-17 commit).
- Repository is public; no publication action was taken.
- EP01 screenplay v0.4.1 is a 12-sequence development draft with 17:00 target; not locked.
- Cue sheet r03 contains 30 narration cues and 11 dialogue cues; status is pre-production only. Voice is NOT CAST; no candidate approved. Speechma Elliot HD is explicitly prohibited/withdrawn.
- Japanese subtitle v0.4.1 is aligned text only; it has no approved timing and is not a synchronized SRT/VTT.
- 74-shot render manifest v0.2 has 74 unique shot rows; every `image_path` is blank, every `approved` is `no`, and every `asset_status` is `NOT VERIFIED`.
- 74-shot coverage tracker v0.5 is a storyboard/coverage ledger. `PANEL_PRESENT_REVIEW_REQUIRED` means a concept-panel claim, not proof of a retrievable PNG or accepted shot.
- Branch tree audit at the verified HEAD contained no MP4/MOV/M4V/WAV/MP3/M4A/PNG/JPG/JPEG/WEBP/ZIP media binaries. SVG editorial graphics and text manifests are not substitutes for picture/audio source media.
- Existing FFmpeg technical test: 25.5-second test built from three unapproved stills, H.264 1080p24, full decode PASS. It proves the render path only, not story coverage or master readiness.
- Existing anonymous archive-station insert: 10 seconds, one unassigned environment candidate; not a story shot, approved visual, or episode master.
- Historical EP01 quality edit v2 (~18:02) remains a prior-session record only. The MP4 bytes are not recovered here; no current hash, probe, decode, audio check, or iPhone playback is claimed.

## 3. Character continuity gate

Historical concept descriptions recovered 2026-12-04 (NOT approved final designs):
- ARIA VOSS: dark brown/black tousled hair, thin scar below left eye, dark long coat.
- NOVA: girl, simple pale clothing; later silver-hair/grey-hood images remain candidates only.
- ELIAN ROOK: middle-aged/older man, short dark hair, rugged dark jacket, old researcher ID.
- RECORDED / OTHER ARIA: same face, hair, scar and coat as Aria; black ring is the sole documented distinction.

The original four-panel lineup image bytes and a formally approved character sheet were not recovered. Do not invent faces, lock hair/wardrobe, or promote a historical image candidate. For EP01, keep human presence anonymous or use non-identifying hands, rear views, silhouette, and editorial inserts where required. EP01's current story contains Aria and Recorded Aria; no physical Nova/Elian/Regent.

## 4. EP01 completion work order

1. Reconcile all 74 shot IDs against screenplay v0.4.1 and the current 74-shot coverage / conform / sound maps. Resolve known SQ01-SH004, SQ03, and SQ05 conflicts before generation.
2. For every shot, distinguish (a) prompt, (b) storyboard concept, (c) actual binary, (d) rights/provenance, (e) continuity review, and (f) creator approval. Do not mark a shot ready from a prompt or tracker flag.
3. Recover actual historical source assets only where bytes can be read. If absent, generate a new versioned candidate from the canonical shot brief; retain original source/terms and SHA-256. No face lock before approval.
4. Produce a short 30–60 second story-conformed picture test using approved/reviewed assets. Run FFprobe and full decode; inspect each cut for location, prop, screen direction, and identity continuity.
5. Extend only after the test passes: sequence-level picture candidates, then full 15–18 minute picture edit. Preserve deliberate silence and exact story evidence.
6. Voice/casting: no voice candidate is currently approved. Do not use Speechma Elliot HD or an unapproved substitute. Test only free/no-charge options; preserve dry stems and rights/source metadata. Creator listening approval is required before recording is promoted.
7. Time Japanese subtitles only after the approved audio and final picture timing exist. The current v0.4.1 translation is text-only.
8. Add only verified free-use music/SFX; keep narration, dialogue, music, ambience and SFX separate.
9. Final acceptance: actual MP4 bytes; SHA-256; ffprobe; full decode; sampled frame/audio review; complete audio listening; subtitle sync/readability; rights/provenance ledger; full iPhone playback/seek QA; creator approval; and a durable, retrievable copy.

## 5. Current blockers and truthful status

| Deliverable | Status | Evidence / blocker |
|---|---|---|
| EP01 screenplay | DEVELOPMENT MASTER | v0.4.1 fetched; not production-locked |
| 74-shot plan | PLANNED | 74 IDs; render manifest paths blank |
| Actual 74 shot images | NOT VERIFIED | No image binaries in branch tree |
| Character visual reference | HOLD | Historical text only; original lineup bytes absent |
| Narration / dialogue | NOT RECORDED / NOT CAST | 30 + 11 cues only; Elliot HD withdrawn |
| Japanese subtitles | TEXT ONLY | No approved audio timing |
| BGM / SFX final mix | NOT DONE | Cue plans are not audio masters |
| 17-minute MP4 | NOT BUILT / NOT VERIFIED | No current episode master binary |
| iPhone full playback | NOT RUN | No final MP4 to test |
| Creator approval | NOT RECEIVED | Required before completion/publication |

## 6. Safety and preservation

- iPhone-first, free-first, additional spend 0.
- No credentials, paid credits, subscriptions, API spend, merge, deploy, GitHub Actions, auto-post, or public release.
- Preserve every prior revision; no deletion or destructive overwrite.
- Keep code and source records in GitHub; keep durable project decisions and links in private Notion.
- A filename, hash note, storyboard panel marker, or old sandbox path is not a media backup.
- Obsidian sync is not verified.

## 7. Next checkpoint

The next valid completion checkpoint must contain at least one real, shot-ID-assigned visual binary with source/provenance, SHA-256, continuity review, and creator review state, plus a verified 30–60 second picture test. Do not report the episode complete before the full acceptance gate above passes.
