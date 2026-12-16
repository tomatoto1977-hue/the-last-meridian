# THE LAST MERIDIAN — EP01 Production Checkpoint r02
Date: 2026-12-16 JST
Branch: feat/ep01-production-foundation
Status: DEVELOPMENT PROGRESS / NOT PRODUCTION-LOCKED / NOT READY FOR RELEASE

## 1. Canonical source and version correction
- Current EP01 screenplay: docs/EPISODES/EP01_SCREENPLAY_v0.4.1_SERIES_ALIGNED_VOICE_HOLD.md.
- Header and change-note section now both say v0.4.1. Change note explicitly records voice hold and NAR-016 clarification. Previous v0.4.0 and older revisions remain preserved.
- Voice remains NOT CAST / NO VOICE CANDIDATE APPROVED. Speechma Elliot HD is not approved for use.
- Continuity constraints retained: EP02 is Nova's first direct encounter; EP04 is THE SILENT TRAIN; no train/Nova/Elian/Regent cameo in EP01; seven settlements unnamed; damaged mark and wrist gesture unresolved; no explicit human-origin reveal before EP150.

## 2. Cue and subtitle drift corrected
- Previous cue sheet r02 was extracted from screenplay v0.3.0 and contained stale train/Nova dialogue, and NAR-016 wording that did not match v0.4.1. It must not be used for current EP01 recording.
- New cue sheet: production/audio/EP01_NARRATION_DIALOGUE_CUE_SHEET_r03_v0.4.1.md. Exact 30 narration cues + 11 dialogue cues; no Nova/train cues; current ARIA line DLG-ARIA-008 “I've never been there.” is restored; UNKNOWN VOICE remains unassigned.
- New Japanese text file: production/subtitles/EP01_JAPANESE_SUBTITLE_TEXT_v0.4.1_SERIES_ALIGNED.md. NAR-016 English source corrected to current screenplay; Japanese text retained where meaning already matched; DLG-ARIA-008 remains present.
- Subtitles remain TEXT ONLY / NOT TIMED / NOT APPROVED. No approved voice or audio stems exist; do not claim sync.

## 3. New still candidates and archive
Three PNG still candidates were decoded and SHA-256 checked; all are 1672×941:
- EP01-SQ01-SH001 r01: 2,286,644 bytes; SHA-256 722ed41ea73ec81dfd5d1f3da9b13a740636cc0ba534b534959d413deaa1c299. Wide public clock-wall / concourse.
- EP01-SQ01-SH002 r01: 1,967,359 bytes; SHA-256 dab770de04eecb4dd6883db26bca81fa164d0b85b52e97f0e1675792bd2f29a9. Clock-row close-up.
- EP01-SQ07-SH001 r01: 1,792,735 bytes; SHA-256 89d12e030ba7245157c692b154eb0048dc0dd4677cca3b8e82feb9ca1598a4bc. Generic corrupted monitor plate; no mark geometry.
- Bundle: TLM_EP01_visual_candidates_r01_2026-12-16.zip; 5,744,360 bytes; SHA-256 a901e6f4908114587b2f4e69de0a4033fbd606442392d3cdeb6737f5f701aa31. ZIP integrity and manifest verified in runtime.
- The first two clock plates differ in architecture/light and are NOT a continuity pair. SH007-001 is only a generic damaged-footage insert. All three are NOT CREATOR-APPROVED / NOT IN MASTER.
- Two unrelated generated storyboard collages contained fabricated faces, extra locations, wrong sequence structure and false “ready for release” claims. They were rejected and excluded from all production packages and inventories.

## 4. Controlled screen graphics
- Created 12 editable transparent SVG text overlays, based only on exact strings in production/graphics/EP01_CONTROLLED_SCREEN_GRAPHICS_MASTER_v0.3_SYMBOL_HOLD.md.
- GitHub folder: production/graphics/EP01/ (GFX-001 through GFX-011 and GFX-013) plus README_v0.1.md.
- Companion archive: TLM_EP01_controlled_graphics_SVG_v0.1_2026-12-16.zip; 6,764 bytes; SHA-256 aba5f89492092ace561221dbd14cc7790f82dafba142cf59c7ee06e1d0bead55.
- GFX-012 omitted intentionally because “[DATE: ONE DAY IN THE FUTURE]” is an editorial instruction, not visible text. No literal calendar date was invented.
- SVGs are editable overlays only; placement, timing, compositing and iPhone crop QA remain open. Not creator-approved / not in master.

## 5. Remaining hard blockers
1. Original approved EP01 character reference / Aria face and Recorded Aria match are still unavailable. Do not generate face-identifying P0 shots.
2. Public-concourse environment continuity is not approved; rebuild SH001/SH002 only after selecting a single reference.
3. Exact damaged symbol geometry remains intentionally unapproved. SQ07-SH001 candidate does not fulfil the later symbol-reveal shots.
4. 74-shot matrix remains 74 planned rows with actual binary/SHA/rights/review/creator acceptance not verified for most shots. Storyboard panel markers are not source images.
5. Audio r03 is a cue map only. No approved narration/dialogue audio, music or SFX assets; rights and iPhone listening review not complete.
6. Japanese subtitles are not timecoded. Need approved audio/picture edit before SRT/VTT alignment.
7. No current 17-minute MP4 master has been assembled or freshly probed/decoded in this session.
8. User must preserve the supplied ZIPs to iCloud Drive/Files for user-controlled durable binary backup. GitHub records metadata/text; the image and SVG binaries are not stored in the repository.

## 6. Next execution order
- Retrieve original EP01 quality edit v2 and any creator-supplied inventory binaries if available; rehash/ffprobe/decode before reuse.
- Establish approved concourse and Aria reference plates.
- Rebuild SQ01 continuity set; then create safe, non-identity P0 and P1 assets in shot order.
- Create controlled UI composites and sound design only from approved cue map; do not synthesize a voice until rights and creator listening approval.
- Rebuild the 74-shot animatic, then approved narration, music/SFX, subtitle timing, 17-minute render and full iPhone playback/QA.
- Maintain 300-episode canonical retrieval index and versioned recovery logs.

## 7. Safety and publication
No merge, deploy, GitHub Actions, paid service, credential use, public release, auto-post, or destructive operation. All new assets remain candidate-only. Creator approval is mandatory before final master acceptance and publication.

## 8. 74-shot director coverage map
- Added production/EP01/EP01_74SHOT_DIRECTOR_COVERAGE_MAP_v0.1.md.
- CSV parser audit: canonical gap matrix 74 rows / 74 unique shot IDs; prompt ledger 74 rows / 74 unique shot IDs; all 74 matched by shot ID.
- Map consolidates existing screenplay coverage, time windows, asset family, must-show / must-not-show constraints, framing/camera, reference dependency, recovery state, priority and acceptance gate.
- It is a director-facing working aid, not a new canon source or production approval. Source matrix/prompt lineage predates screenplay v0.4.1 and must be reconciled at production lock.

## 9. Combined user archive and rejected generated collages
- Combined archive: TLM_EP01_production_assets_bundle_r02_2026-12-16.zip; 5,752,350 bytes; SHA-256 155677286e0afdcdddc74437e9447c8b80002b5e5011e61aea08f0c09aed6561.
- ZIP test PASS; contains exactly 3 PNG still candidates and 12 SVG overlays, with inner manifests and README.
- Four unrelated storyboard/completion collage images generated during this session were rejected and excluded. They contain unapproved faces/locations/marks, incorrect sequence counts or fabricated “complete/ready” status. None is an EP01 asset.
- The combined ZIP is a downloadable conversation artifact; the user's iCloud Drive/Files retention remains unconfirmed.
