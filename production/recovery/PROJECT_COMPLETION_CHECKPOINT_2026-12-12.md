# THE LAST MERIDIAN — Project completion checkpoint
Date: 2026-12-12 JST
Status: PRODUCTION IN PROGRESS / NOT RELEASE-READY
Repository: tomatoto1977-hue/the-last-meridian
Active working branch readback: feat/ep01-production-foundation
Branch HEAD readback: a324d938120cec285fdaee141bf0314e115f253e
Main HEAD readback: 7f65f5e57135bf8f30f40ab1efe90e4897eef3e8

## Scope and preservation
This checkpoint reconciles the current GitHub branch, the existing Notion production packet, and prior QA records. It does not replace any screenplay, storyboard, edit card, media revision, or historical QA report. Existing revisions remain preserved. No binary media is promoted to approved status by this document.

## Source-of-truth reconciliation
- Current feature-branch HEAD is a324d938120cec285fdaee141bf0314e115f253e (2026-12-12; includes the EP03 61-shot breakdown and asset-map additions).
- The Notion AI development log records a later EP01 v0.6/v0.7 reconciliation commit 5a2b3899810555adb07aa42ce87aab2331abc2bb. That SHA is not the current branch HEAD. Its ancestry/membership in the current branch was not established in this checkpoint. Do not assume its records are present in the current branch without reapplying or independently reading them.
- Prior recursive-tree scan at the earlier audited HEAD 0947d7b found 197 entries, 176 blobs, and zero MP4/MOV/M4V/WAV/MP3/M4A/PNG/JPG/JPEG/WEBP/ZIP files. The later additions in this checkpoint are text-only; no new media binaries were added.
- The repository main branch currently contains only README.md (1 tree entry). The audit branch contains QA documentation only. No release artifact is present in the repository branches inspected.
- This is a repository-scope finding only. A separate current-conversation attachment search returned zero files, and exact-name Library searches returned no TLM media (only unrelated Research Hub documents). This still does not prove that user iPhone Files/iCloud Drive or external storage contain no media.

## EP01 — THE MISSING MINUTE
- Current inventory is EP01_74SHOT_COVERAGE_REVIEW_TRACKER_v0.5.csv: 74 unique shot IDs across 12 sequences. All 74 are DRAFT; 55 panel markers require review and 19 await creator approval.
- Tracker YES markers are not evidence that the corresponding image files are in the current repository. The current branch has no image/video binaries.
- Prior Notion/QA record states a creator-supplied EP01 v0.6 independent-QA package (1,212,086 bytes; SHA-256 2bdbb599907f99f6527c725e9e578d578b628eee756ca2eaa439787aa6e52ad6) contained a report/contact sheet/sampled JPGs, but not the source MP4. Prior session notes say 15 reference frames were extracted. This is a carried-forward prior-session result, not a fresh binary read in this checkpoint.
- Existing v0.7 storyboard QA record reports a 17:00, 1280x720, H.264, 12fps silent animatic, full decode PASS, and reported MP4 SHA-256 1d59d64e28969d53d4e451b99ab6fe01cdab3d52a2c615257b67e99ec9f59bca. The MP4 itself is absent from the current Git tree and was not independently decoded here.
- The v0.6 SH006 clock-close-up issue is historical. The v0.7 record says only SH006 (62.5–75.0s) was replaced by the public information-screen close-up. Do not regenerate SH006 from stale v0.6 evidence; verify the actual v0.7 binary when recovered.
- The best-known later EP01 quality-edit history is v2 audio-level, approximately 18:02, but that binary is also unrecovered. It is not a finished feature film or release master.
- Next: recover v0.7 or the latest approved source binary; independently hash/probe/decode/listen; complete the 74-shot screenplay-to-picture review against v0.5 tracker; verify provenance/rights and creator acceptance. Keep EP01 NOT COMPLETE until the master and acceptance evidence are retrievable.

## EP02 — THE GIRL OUTSIDE TIME
- Canon priority in the 2026-12-11 Notion packet: sealed records annex and stopped-time zone; Aria and Nova only; no train, no Elian, no invented city setting. The packet contains earlier contradictory draft material; its explicit later correction and the current GitHub screenplay/blueprint govern. Do not reuse the superseded train/Elian proposal.
- Current GitHub screenplay is docs/EPISODES/EP02_SCREENPLAY_v0.1.md (development draft, not locked). Current picture edit blueprint is production/edit-plans/EP02_picture_edit_blueprint_v0.1.md (plan, not a cut).
- 61 editorial IDs are defined. The r03 coverage QA documents a 62-second silent reel with one representative preview per sequence, technical ffprobe/full-decode PASS in the prior production runtime. It is not 61 finished shots or a 17-minute episode.
- The r03 QA states 49/61 shot IDs have no individual MP4 preview verified; SQ03 paper-strip boundary behavior and SQ04 two-washer movement/outcome remain unresolved. All previews are silent; narration/dialogue, BGM/SFX, subtitles, final UI, measured 17-minute cut, iPhone full playback and creator sign-off remain open.
- SQ03/SQ04 edit cards v0.2 and still candidates r02/r03 are candidates only. Their binaries are not in the current Git tree and the stills are not canon-locked, rights-cleared, or creator-approved.
- Next: use the corrected canon and screenplay/blueprint as source; complete physical-action coverage for SQ03/SQ04; map all 61 IDs to actual retrievable files; create missing shots only after checking each ID and parent assets. Do not treat sequence representatives as full shot coverage.

## EP03 — SEVEN CITIES
- Current known media record is production/animatics/EP03_opening_SQ01-SQ12_animatic_v0.9.md: 72-second, 1920x1080, 24fps silent still-plate previs. Its QA record reports SHA-256 34c363b5fe85f707aead056e61e2cf61f1c53502336532fbf72301abf2a999cc.
- New text-only production artifacts were added and read back on 2026-12-12:
  - production/shotlists/EP03_61_SHOT_BREAKDOWN_v0.1.md: 61 editorial shots across 12 sequences, 1,020-second / 17:00 planning allocation. This is a shot plan, not media coverage or a measured cut.
  - production/shotlists/EP03_61_SHOT_ASSET_MAP_r01.csv: 61 data rows; 12 historical six-second still-plate representatives (one per sequence) and 49 shots with no individual preview verified. All candidates remain unapproved.
- All 12 plates remain unapproved candidates. No full 17-minute edit, performance, sound, narration, subtitles, rights review, iPhone QA, or creator approval is evidenced.
- Next: recover EP01 master/pulse, compare and approve the series look, then reconcile/produce the 49 unverified EP03 shot assets without treating still-plate representatives as completed motion shots.

## Cross-episode completion gates
1. Retrieve the actual media binaries from user-controlled durable storage; repository indexes and old sandbox paths are not backups.
2. Verify every recovered file by exact filename, size, SHA-256, ffprobe, full decode, representative frame inspection and audio listening where applicable.
3. Reconcile story canon and visual continuity before promoting any still/shot; preserve rejected candidates and revision history.
4. Use only approved JP Narrator Studio stems when they are actually delivered and verified. Do not substitute unapproved voice output.
5. Build BGM/SFX around intentional silence; use rights-cleared free assets and record provenance.
6. Time Japanese subtitles against approved final audio, not draft cue sheets.
7. Export separate episode masters and run full iPhone playback/seek, audio, subtitle, black-frame/freeze, and final creator review.
8. Require explicit human approval before any public release. Publishing remains manual.

## Safety / execution record
- This checkpoint is a text-only GitHub record on the existing feature branch.
- No binary files were uploaded; no media generation, paid service, credential use, merge, deployment, GitHub Actions, automatic posting, or public release was performed.
- Notion write and Obsidian synchronization are not claimed by this file.
