# THE LAST MERIDIAN — 300-Episode Canonical Retrieval Index
Version: 1.0
Recorded: 2026-12-16 JST
Repository: https://github.com/tomatoto1977-hue/the-last-meridian
Branch: feat/ep01-production-foundation
Verified branch HEAD: 355c7191e5a4953f0a6769bfe5528445ae716c3f
Verified tree SHA: 6efe00363d99c207dfbb3742caba028bf8b7702f
Purpose: durable recovery map for the 10-chapter / 300-episode architecture and EP01 production handoff.

## 1. Canonical recovery rule
- GitHub is the versioned source of truth for the full architecture, episode boards, scripts, shot maps, and production logs.
- Notion stores durable project context, decisions, continuity locks, and links to the GitHub originals.
- Obsidian AI development integration log is an intended third index, but synchronization is NOT verified from this session. Do not claim it has been updated.
- Never use a filename, SHA in a note, storyboard panel marker, or prior QA claim as proof that a binary image/audio/video file exists.
- Never overwrite or delete older revisions. All revisions are additive.
- Architecture status: detailed development proposal v0.2 / chapter boards v0.1; not fully canon-locked until creator review.

## 2. Master architecture files (all fetched from GitHub at verified branch HEAD)
- [10-chapter / 300-episode architecture v0.2](../docs/MASTER_SERIES_ARCHITECTURE_10_CHAPTERS_300_EPISODES_v0.2.md) — blob ac2935b8d03a7f0e0403d5a8d439bfd5b97a0f81
- [Master 300-episode development index](../docs/MASTER_300_EPISODE_DEVELOPMENT_INDEX_v0.1.md) — blob 96fe0e4d01b13a40f4a9a84a0afe4f53c262dd77
- [World Bible & Narrative Engine](../docs/WORLD_BIBLE_AND_NARRATIVE_ENGINE_v0.1.md) — blob 63fa9d986e46ebb357e53022a1ae0a4a0709fc45
- [Ten-Chapter Twist Cascade & Reveal Design](../docs/TEN_CHAPTER_TWIST_CASCADE_AND_REVEAL_DESIGN_v0.1.md) — blob 5893d3aa6efac3c9d0190df6eabd24dd7f5cf434
- [Character Arc & Relationship Chronology](../docs/CHARACTER_ARC_AND_RELATIONSHIP_CHRONOLOGY_v0.1.md) — blob def656e6b7d3072e13ce2599e852aec77fe44366
- [Chronology & Chapter-End Proof Matrix](../docs/MASTER_CHRONOLOGY_AND_CLIFFHANGER_PROOF_MATRIX_v0.1.md) — blob ffd7bcc5453d1418299224b9262920864117df6e

## 3. Ten detailed episode boards — verified readback
Each file was fetched from the repository. A heading-level audit found exactly 30 episode headings in each chapter board, 300 total, with contiguous coverage EP001–EP300.

| Chapter | Episode range | File | Git blob SHA |
|---|---|---|---|
| 01 | EP001–EP030 | docs/CHAPTER_01_EP001_EP030_DETAILED_EPISODE_BOARD_v0.1.md | efdcdd8d34d3571b0dcb38a6280f8854dc09e987 |
| 02 | EP031–EP060 | docs/CHAPTER_02_EP031_EP060_DETAILED_EPISODE_BOARD_v0.1.md | b7339c2c77e911b8fc2e0a030faf3831e6c91376 |
| 03 | EP061–EP090 | docs/CHAPTER_03_EP061_EP090_DETAILED_EPISODE_BOARD_v0.1.md | 0eadaa412ca0761a9d794de62c790c30b511ae0d |
| 04 | EP091–EP120 | docs/CHAPTER_04_EP091_EP120_DETAILED_EPISODE_BOARD_v0.1.md | 9e5ded115c25d5659f44b001af7938d72097e2ae |
| 05 | EP121–EP150 | docs/CHAPTER_05_EP121_EP150_DETAILED_EPISODE_BOARD_v0.1.md | 8429e86c100e0fa341374bb2c16c4c2a1b8a470a |
| 06 | EP151–EP180 | docs/CHAPTER_06_EP151_EP180_DETAILED_EPISODE_BOARD_v0.1.md | 904c91e97288114af58e586c5074af37d18c9aff |
| 07 | EP181–EP210 | docs/CHAPTER_07_EP181_EP210_DETAILED_EPISODE_BOARD_v0.1.md | 2faa195fcc681a507b22b547da3376460092bd7d |
| 08 | EP211–EP240 | docs/CHAPTER_08_EP211_EP240_DETAILED_EPISODE_BOARD_v0.1.md | 9d81f819ff6b8b17904cd85ae24e2f985fe85b4f |
| 09 | EP241–EP270 | docs/CHAPTER_09_EP241_EP270_DETAILED_EPISODE_BOARD_v0.1.md | 765f4e5c616d32682a9373f5cb9a0a1d6839c0d8 |
| 10 | EP271–EP300 | docs/CHAPTER_10_EP271_EP300_DETAILED_EPISODE_BOARD_v0.1.md | d53fcd210c1f722ceb42667e1a8646756df0331e |

Verification: all 10 files returned successfully; each contains 30 episode headings. The repository tree was not truncated. This verifies the episode-board structure and retrievability, not production-ready dialogue scripts for all 300 episodes.

## 4. EP01 current working references (all fetched at same branch)
- Current screenplay draft: docs/EPISODES/EP01_SCREENPLAY_v0.4.1_SERIES_ALIGNED_VOICE_HOLD.md — blob cf7ebce7f947a900e77a09ac7f1d5de127b6d417. Status remains development / not production-locked. Voice is explicitly NOT CAST; Speechma Elliot HD is not approved for use.
- Previous screenplay v0.4.0 remains preserved: docs/EPISODES/EP01_SCREENPLAY_v0.4.0_SERIES_ALIGNED.md — blob 8eb7cda70ef44c6877263f556e8775a88248b1c3.
- 74-shot gap matrix v0.2 canonical: production/EP01/EP01_74SHOT_REQUIRED_VISUAL_ASSET_GAP_MATRIX_v0.2_CANONICAL.csv — blob 150c1aaf10b94e2c62fa6be63516b9752b7d897d.
- 74-shot conform/rebuild map v0.3: production/EP01/EP01_74SHOT_CONFORM_AND_REBUILD_MAP_v0.3_SYMBOL_HOLD.csv — blob 9a11505e299b990e8559534818450fb3b67d62f8.
- 74-shot generation prompts v0.4: production/EP01/EP01_74SHOT_VISUAL_GENERATION_PROMPTS_v0.4_SYMBOL_HOLD.csv — blob 3bdfe7babbff2c032db8588f9fdb1de8ea953b77.
- Coverage tracker v0.5: production/EP01/EP01_74SHOT_COVERAGE_REVIEW_TRACKER_v0.5.csv — blob 76708e460b8c07abbb34d8e5e03074285b47e9ee.
- Script/animatic reconciliation r01: production/EP01/EP01_SCRIPT_ANIMATIC_RECONCILIATION_r01.md — blob e448e6f5a36f84a3ada14037742aae3ef89c688a.
- Sequence screenplay coverage audit v0.1: production/EP01/EP01_SEQUENCE_SCREENPLAY_COVERAGE_AUDIT_v0.1.md — blob db7a3f25b4f801cebdcb086061c6b0f6f84d4297.
- Media readiness audit v0.1: production/EP01/EP01_FINAL_ALIGNMENT_AND_MEDIA_READINESS_AUDIT_v0.1.md — blob a7707c8f6d4373317a8001520f6303433576d201.
- Music/ambience plan: docs/EP01_MUSIC_AMBIENCE_INSERT_PLAN_v0.1.md — blob 31c5de736630b398d0271216f803fb1b2691b57a.

## 5. Current EP01 production truth
- 74 shot IDs exist as planning rows; tracker status is DRAFT / creator review. A row or panel marker is not an actual image.
- Historical storyboard/animatic records and prior MP4 QA metadata are not the corresponding binary files. The currently inspected GitHub tree contains no recovered MP4/PNG/WAV/ZIP media binaries.
- A fresh EP01-SQ01-SH001 still candidate was generated in the current ChatGPT session on 2026-12-16. Its binary remains only in the active generation/session workspace, not committed to GitHub. A text asset record is present at production/assets/EP01-SQ01-SH001_r01_asset_record.md. Do not count it as durable binary backup.
- A prior assistant-created draft accidentally contained the stale voice candidate; v0.4.1 corrects the header to NOT CAST / NO VOICE CANDIDATE APPROVED. Do not use Speechma Elliot HD without new explicit approval.
- The 300-episode architecture v0.2 proposes a major EP150 reveal; EP01 must not disclose that reveal early.
- EP02 remains the first direct Nova encounter; EP04 remains THE SILENT TRAIN. EP01 does not add Nova, Elian, Regent, a train scene, settlement names, an exact future date, or an interpretation of UNKNOWN VOICE / the mark / wrist gesture.

## 6. Recovery workflow
1. Start from this index, then fetch the master architecture, development index, world bible, chronology matrix, and the appropriate chapter board(s).
2. Check branch HEAD and compare blob SHAs. If changed, re-run coverage validation before relying on the prior index.
3. For EP01, read screenplay v0.4.1 together with continuity rules, all 74-shot ledgers, subtitle and audio cue sheets, and the latest recovery notice.
4. Reconcile the actual image binaries by bytes and SHA-256. Keep duplicates, collages, storyboard composites, and approved individual stills separate.
5. Create only genuinely missing shot assets. Every new asset needs a shot ID, revision, prompt/provenance, rights status, dimensions, byte size, SHA-256, continuity review, creator review, and durable binary storage.
6. Never call EP01 complete until an actual 15–18 minute MP4, SHA-256, fresh media probe/full decode, audio/subtitle synchronization, rights ledger, and full iPhone playback are verified and the creator approves.
7. Keep publication manual and gated by explicit creator approval.

## 7. Durable locations
- GitHub repository (versioned source and logs): https://github.com/tomatoto1977-hue/the-last-meridian/tree/feat/ep01-production-foundation
- This retrieval index: production/recovery/TLM_300_EPISODE_CANONICAL_RETRIEVAL_INDEX_v1.0_2026-12-16.md
- Notion full-series plan: https://app.notion.com/p/4387868c8f6f814091a1da637a490adb
- Notion long-form iPhone production system: https://app.notion.com/p/42c7868c8f6f810dbdc5e6419643b622
- Notion AI development integration log: https://app.notion.com/p/42b7868c8f6f819eb884eef46236b6f8
- Obsidian AI development integration log: intended destination; this session did not verify a write/sync.

## 8. Safety boundary
No merge, deploy, GitHub Actions, paid service, credential use, public release, auto-post, or destructive file operation was performed for this index.

## 9. 2026-12-16 EP01 review and first new still candidates
- EP01 screenplay/direction review: [EP01_SCREENPLAY_AND_DIRECTION_REVIEW_v0.1_2026-12-16.md](EP01_SCREENPLAY_AND_DIRECTION_REVIEW_v0.1_2026-12-16.md).
- EP01-SQ01-SH001 r01 asset record: [EP01-SQ01-SH001_r01_asset_record.md](../assets/EP01-SQ01-SH001_r01_asset_record.md); metadata only, original PNG not stored in GitHub.
- EP01-SQ01-SH002 r01 asset record: [EP01-SQ01-SH002_r01_asset_record.md](../assets/EP01-SQ01-SH002_r01_asset_record.md); metadata only, original PNG not stored in GitHub.
- Both candidates are not creator-approved and not in master. The wide concourse and close-up clock-wall environments currently differ; continuity is HOLD.
- 74-shot gap matrix audit: 74 rows, 74 unique IDs; P0=17, P1=43, P2=14. All 74 are still unverified for actual binary, rights/provenance, and creator approval.
- This index remains a versioned retrieval map; its historical verified HEAD is the snapshot recorded in Section 1. Subsequent commits add the review and candidate records without changing the ten 30-episode boards.

## 10. EP01 production checkpoint r02 — 2026-12-16
- [EP01 Production Checkpoint r02](EP01_PRODUCTION_CHECKPOINT_r02_2026-12-16.md) — current development state, corrected cue/subtitle lineage, asset and graphics archive hashes, hard blockers, next execution order.
- [EP01 narration/dialogue cue sheet r03 for screenplay v0.4.1](../audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r03_v0.4.1.md) — 30 narration cues / 11 dialogue cues; NOT CAST, no recording approval.
- [EP01 Japanese subtitle text v0.4.1](../subtitles/EP01_JAPANESE_SUBTITLE_TEXT_v0.4.1_SERIES_ALIGNED.md) — text aligned to screenplay v0.4.1; NOT TIMED / NOT APPROVED.
- [EP01-SQ07-SH001 r01 damaged monitor candidate record](../assets/EP01-SQ07-SH001_r01_asset_record.md) — candidate only; no exact mark geometry.
- [12 controlled editable SVG overlays](../graphics/EP01/README_v0.1.md) — GFX-001–011 and GFX-013; GFX-012 intentionally omitted.
- User archive: TLM_EP01_visual_candidates_r01_2026-12-16.zip, 5,744,360 bytes, SHA-256 a901e6f4908114587b2f4e69de0a4033fbd606442392d3cdeb6737f5f701aa31.
- User archive: TLM_EP01_controlled_graphics_SVG_v0.1_2026-12-16.zip, 6,764 bytes, SHA-256 aba5f89492092ace561221dbd14cc7790f82dafba142cf59c7ee06e1d0bead55.
- All candidate images and graphics remain NOT CREATOR-APPROVED / NOT IN MASTER. User-controlled iCloud/Files backup is still required; GitHub stores text/vector sources, not PNG/ZIP binaries.
- Previous r02 narration cue sheet and v0.3 subtitle text are historical; use r03/v0.4.1 files for current screenplay. Do not use the stale v0.3.0 train/Nova cue sheet.

## 11. Latest verified production state — 2026-12-16 22:xx JST
- Branch HEAD was d72c85ab955e89690bd74c7b8f1c90bc81d8f74d immediately before this index update; the subsequent commit is visible in GitHub history. For current HEAD, use the live branch reference rather than treating this historical snapshot as current.
- Current screenplay v0.4.1 was read back after correction; change-note header now also says v0.4.1.
- Current cue sheet r03 (30 narration + 11 dialogue cues) and Japanese subtitle text v0.4.1 were created and read back. They are text-only and not timed/approved. Do not use stale cue sheet r02 for current production because it references v0.3.0 train/Nova content.
- [EP01 visual candidate manifest r01](../assets/EP01_VISUAL_CANDIDATE_MANIFEST_r01.csv) records three still candidate hashes, 12 SVG Git blob SHAs, and both archive hashes.
- [EP01 production checkpoint r02](EP01_PRODUCTION_CHECKPOINT_r02_2026-12-16.md) is the concise handoff for the latest production work.
- [EP01 controlled SVG graphics README](../graphics/EP01/README_v0.1.md) indexes 12 transparent editable overlays.
- The 3-still ZIP and 12-SVG ZIP are user-facing artifacts, not repository binary assets. Preserve them in iCloud Drive/Files. Candidate status remains NOT CREATOR-APPROVED / NOT IN MASTER.

## 12. EP01 director coverage map
- [74-shot Director Coverage & Conform Map v0.1](../EP01/EP01_74SHOT_DIRECTOR_COVERAGE_MAP_v0.1.md) consolidates all 74 unique shot IDs from the canonical gap matrix and matches all 74 prompt rows, including time windows, visual coverage, framing/camera guidance, reference dependencies, priorities and acceptance gates.
- This is a working map based on the existing matrix/prompt lineage; it does not replace the screenplay or constitute approval. All shots remain subject to actual asset, rights, continuity, SHA and creator-review gates.
- The current screenplay source blob referenced by the cue sheet, subtitle file and director map is 91fd27bb9af3778f3cb4b98341775e387f10ff07.

## 13. Combined EP01 production asset bundle
- [EP01 production assets bundle r02](TLM_EP01_production_assets_bundle_r02_2026-12-16.zip) is provided as a conversation download artifact, not committed as a binary to GitHub.
- Size 5,752,350 bytes; SHA-256 155677286e0afdcdddc74437e9447c8b80002b5e5011e61aea08f0c09aed6561; ZIP CRC test PASS; contains exactly 3 PNG still candidates and 12 SVG overlays.
- Four unrelated storyboard/completion collages generated during the session were rejected and excluded; they are not production assets and must not be reused.
- User iCloud Drive/Files retention is not confirmed. The archive must be saved by the user to a durable location and re-hash checked after copy.

## 10. 2026-12-16 EP01 checkpoint r03
- [EP01_PRODUCTION_CHECKPOINT_r03_2026-12-16.md](EP01_PRODUCTION_CHECKPOINT_r03_2026-12-16.md) records the latest verified production state and blockers.
- [EP01_UNASSIGNED_CORRUPTED_MONITOR_r01_asset_record.md](../assets/EP01_UNASSIGNED_CORRUPTED_MONITOR_r01_asset_record.md) records one additional 1672×941 PNG still candidate. It is deliberately UNASSIGNED; it does not establish a specific screenplay beat or symbol.
- User archive: TLM_EP01_visual_candidates_r03_2026-12-16.zip; 7,446,431 bytes; SHA-256 2aed67607b0ecb4569e75ccc9aff2d2948080cc0b8fbddf3d515bdc3248c5acb. Contains four PNG candidates, none creator-approved or in master. iCloud Drive/Files save is not confirmed.
- Current hard blockers remain: approved Aria reference, approved damaged-symbol reference, matched concourse continuity, 74-shot binary/provenance/rights/creator review, approved narration/audio/music/SFX, timed subtitles, actual 17-minute MP4, and full iPhone playback QA.
- The 300 episode boards remain 10×30 and recoverable; they are episode development cards, not 300 finished dialogue scripts.

## 14. 2026-12-17 FFmpeg pipeline verification
- [EP01 production checkpoint r04](EP01_PRODUCTION_CHECKPOINT_r04_2026-12-17.md) — FFmpeg/FFprobe 7.1.5 availability and current blockers.
- [FFmpeg technical render test r01](EP01_FFMPEG_TECHNICAL_RENDER_TEST_r01_2026-12-17.md) — 25.5-second silent 1080p/24fps H.264/AAC test from three candidate stills.
- Output MP4: 6,215,988 bytes; SHA-256 9b521108c9adbdc4afc42f0328557830757949c52b6c8a3edf907623a574f5bb.
- FFprobe stream inspection PASS; full decode PASS.
- This proves the local render pipeline works. It is NOT a screenplay-conformed animatic, NOT a 17-minute master, and NOT creator-approved. Source stills remain unapproved candidates and SQ01 SH001/SH002 remain continuity-mismatched.

## 15. 2026-12-17 archive-station candidate and FFmpeg handoff
- [EP01 production checkpoint r05](EP01_PRODUCTION_CHECKPOINT_r05_2026-12-17.md) — current blockers and next steps.
- [Archive-station candidate record](../assets/EP01_ARCHIVE_STATION_UNASSIGNED_r01_asset_record.md) — one new anonymous archive-room environment candidate; UNASSIGNED, not creator-approved, not in master.
- [FFmpeg assembly handoff](EP01_FFMPEG_ASSEMBLY_HANDOFF_r01_2026-12-17.md) — 10-second silent 1080p/24fps review insert; FFprobe and full decode PASS.
- [Offline FFmpeg assembly helper](../tools/build_ep01_animatic.py) — local-only helper, refuses unapproved assets by default, no synthetic audio or subtitles.
- User ZIP: `TLM_EP01_FFmpeg_assembly_handoff_r01_2026-12-17.zip`, 3,478,124 bytes, SHA-256 `6da26f864ae53a76f4753e04433eb050d1523996ab0db213f03c15f857b6f6b6`; contains one candidate PNG, its 10-second review MP4, manifest, helper and README. Not a master.
- New candidate PNG SHA-256: `0ee3600428086fca99a6f9cd490faee2f9d671299f65e6a5cd04b19286a11f1a`.
- Review MP4 SHA-256: `61e8c06828960330db5ad4b6c813669b71a23c3fd6d2a6ccd1bcc07df465fe77`.
- Current voice remains NOT CAST; subtitle remains NOT TIMED; 74 individual shots are not all recovered/approved; historical 18:02 v2 binary remains absent in this runtime. EP01 master is NOT COMPLETE.


## 16. 2026-12-17 FFmpeg helper smoke test
- [EP01 production checkpoint r06](EP01_PRODUCTION_CHECKPOINT_r06_2026-12-17.md) records a one-shot helper smoke test: 2.000s H.264, 1920×1080/24fps, full decode PASS. Review-only unapproved input was explicitly enabled.
- Output SHA-256: `1686e8aed16ec2453cdcec9195f252a0f9c2ebc0f7c1f3ec5ddb527d18f81b80`.
- This is a helper smoke test, not multi-shot continuity or a full episode master.
