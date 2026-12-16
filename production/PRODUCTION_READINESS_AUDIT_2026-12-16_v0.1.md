# THE LAST MERIDIAN — Cross-Episode Production Readiness Audit v0.1

Date: 2026-12-16 JST  
Branch: `feat/ep01-production-foundation`  
Prior verified branch HEAD: `943da9c755944c635a50e8f8fee8f2254f3103b2`  
Scope: EP01 / EP02 / EP03 media retrieval, candidate assets, sequence coverage, and next production gates.  
Status: AUDIT + RECOVERY MATRIX ADDED / MEDIA BINARIES NOT RECOVERED / NO EPISODE COMPLETE.

## Executive finding

The source repository currently contains production instructions and metadata, but no retrievable media binaries. A recursive Git tree read at HEAD `943da9c755944c635a50e8f8fee8f2254f3103b2` returned 254 entries and zero files with media extensions (MP4, MOV, M4V, WAV, MP3, M4A, PNG, JPG/JPEG, WEBP, ZIP). The newly added EP01 recovery CSV is text only and does not change this media state.

Do not confuse:
- a tracker row marked `panel_asset=YES` with an image file;
- an asset record containing filename/byte count/SHA-256 with the corresponding binary being stored in GitHub;
- a silent still-plate animatic with a completed episode;
- a prompt pack with generated or approved images.

## EP01 — THE MISSING MINUTE

### Current source-of-truth state
- Current screenplay: `docs/EPISODES/EP01_SCREENPLAY_v0.2.md`, blob `3e03b860b5bb6311389b9af26fe34fad231f30f2`, development draft.
- Current shot inventory: `production/EP01/EP01_74SHOT_COVERAGE_REVIEW_TRACKER_v0.5.csv`, blob `76708e460b8c07abbb34e4e8f6e1d077d48d3e`? No: tracker blob is `76708e460b8c07abbb34d8e5e03074285b47e9ee`. It contains 74 unique shots across 12 sequences.
- Tracker state: 74/74 DRAFT; 74/74 have a panel marker; 55 marked `PANEL_PRESENT_REVIEW_REQUIRED`, 19 marked `PANEL_PRESENT_CREATOR_APPROVAL_PENDING`.
- Prior 2026-12-12 audit states that panel markers are concept-panel claims only. It also reports no image/video/audio/archive binaries in the then-current repository tree.
- Best-known historical cut: `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4`, approximately 18:02, an audio-level revision of a quality-edited animatic. It is NOT a finished film. Actual bytes, current SHA-256, ffprobe, full decode, audio loudness, and playback are not available in this session.
- A separate EP01 v0.7 17:00 silent storyboard animatic is described in historical QA, but its MP4 binary is likewise absent from the current repository tree.

### New recovery matrix
- Added `production/EP01/EP01_74SHOT_MEDIA_RECOVERY_MATRIX_v0.1.csv`.
- It carries all 74 shot IDs forward and explicitly distinguishes tracker marker, repository binary state, creative acceptance, rights/provenance, master eligibility, and required recovery action.
- All 74 remain HOLD. No shot is promoted to PASS.

### Next EP01 work
1. Reattach the actual latest EP01 quality-edit v2 (or the latest available MP4) and any panel source archive.
2. Verify exact bytes: SHA-256, ffprobe, full decode, duration/frame rate/streams, loudness, representative frames, and complete audio review.
3. Retrieve the 74 panel binaries and match each to the exact shot ID; the tracker is not sufficient evidence.
4. Review screenplay v0.2.0 conformity, Aria/Recorded Aria continuity, location/props/UI, provenance, and creator approval.
5. Only after the actual media are recovered, repair mismatches and build a new picture revision. Do not rebuild from scratch or overwrite older versions.

## EP02 — THE GIRL OUTSIDE TIME

### Current source-of-truth state
- Screenplay: `docs/EPISODES/EP02_SCREENPLAY_v0.1.md`, blob `ba6e3af2699c74e681f1b08376bf44b6e9920b75`, development draft.
- Canon: sealed records annex and its one continuous corridor/time-stop zone; Aria and Nova only. No train, two-passenger roster, Elian appearance, station, or city arrival.
- Existing structural animatic record: `production/animatics/EP02_twelve_sequence_structure_animatic_v0.6.md`, 67.708333s, silent H.264 still-plate structure. The MP4 itself is not in the current repository tree.
- 25 EP02 asset record documents are present in `production/assets/`. They record candidate stills and previews, including SHA-256/byte metadata for some. The underlying PNG/MP4 binaries are not stored in the current Git tree. Candidate status is NOT APPROVED; visual/canon/rights review remains HOLD.
- SQ03/SQ04 standalone previews were historically reported missing in the 2026-12-11 manifest; their presence must not be inferred from the still-image records.

### New production preparation
- Added `production/EP02/EP02_VISUAL_PREVIS_PROMPT_PACK_v0.2.md`, 12 sequence anchors. It is a prompt package only, not generated artwork.
- It must remain subordinate to the exact screenplay beats. The corridor remains provisional; no series LUT, character face, or unexplained visual effect is locked.

### Next EP02 work
1. Recover existing stills/previews by their recorded filenames and SHA-256; do not regenerate before checking source files.
2. Compare SQ01–SQ12 assets to screenplay actions. Prioritize the missing standalone SQ03/SQ04 preview binaries if not recoverable.
3. Keep the corridor geometry and physical dust/washer/indicator/clock behavior consistent.
4. Use approved JP Narrator Studio output only after the exact narration/dialogue cue IDs, language, speaker, and rights are confirmed. No substitute voice.
5. Build the 17-minute cut from approved picture and actual audio; 67.7s is only a structure animatic.

## EP03 — SEVEN CITIES

### Current source-of-truth state
- Screenplay: `docs/EPISODES/EP03_SCREENPLAY_v0.1.md`, blob `9fc180dcdfc847c7cf0000e50cfce16ea364d0a3`, development draft.
- Canon: seven independent records, one repeated but incomplete/obscured mark, blank center remains unresolved; no named city/geography or eighth settlement.
- Existing opening animatic record: `production/animatics/EP03_opening_SQ01-SQ12_animatic_v0.9.md`, 72 seconds, silent still-plate previs, not a full episode. The MP4 binary is not in the current repository tree.
- 12 EP03 asset record documents are present in `production/assets/`. Their source stills/previews are described by metadata and hashes but their binaries are not stored in the current Git tree. All are candidates, not approved master assets.

### New production preparation
- Added `production/EP03/EP03_VISUAL_PREVIS_PROMPT_PACK_v0.2.md`, 12 sequence anchors. It is a prompt package only, not generated artwork.

### Next EP03 work
1. Recover all existing SQ01–SQ12 stills/previews from their original workspace or durable attachment, matching each recorded SHA-256.
2. Compare the 12 existing candidate assets with the screenplay and the 72-second v0.9 previs before generating replacements.
3. Keep the seven settlements unnamed and the center empty; do not reconstruct the mark or create an eighth city.
4. Build complete shot coverage and sound design only after the visual plates are recovered and reviewed.

## Shared sound / narration gate

- JP Narrator Studio is a separately developed production system. The latest project records must be retrieved before assuming the Last Meridian project has the corresponding final voice files.
- Historical EP01 notes contain several voice-candidate changes and test clips; these do not constitute approved full-episode stems.
- The user-reported successful narration studio listening test is not a substitute for importing the exact approved audio pack into this project workspace.
- No audio files are present in the current Git tree. Do not fabricate audio, speaker identity, duration, or completed synchronization.
- When approved stems are available, preserve separate narration/dialogue/music/SFX tracks and retain intentional silence.

## Critical path (in order)

1. **Media recovery from durable sources**: EP01 v2 MP4 + panel archive; EP02 25 candidate records' associated binaries + v0.6 MP4; EP03 12 candidate records' associated binaries + v0.9 MP4.
2. **Integrity verification**: compare every recovered binary with recorded SHA-256/byte count; rerun ffprobe/full decode for video; PNG decode for stills; record mismatches rather than silently replacing them.
3. **Canon/continuity review**: approve or reject each asset against the correct screenplay and prior episode; EP01 remains the visual reference authority.
4. **Missing-shot repair**: regenerate only assets that are truly missing or rejected, using the approved visual reference.
5. **Narration and sound integration**: retrieve approved JP Narrator Studio stems and cue sheets; no substitute voices.
6. **Picture assembly**: sequence-level cuts, subtitles/graphics, BGM/SFX, and measured actual runtime.
7. **Final QA**: full decode, audio/video sync, loudness, black/freeze scan, full-length iPhone playback, rights/provenance review, creator sign-off.
8. **Release**: manual only after explicit human approval.

## Safety and execution record

- No merge, deployment, GitHub Actions run, paid generation, credential use, public upload, or publication.
- Existing source scripts, screenplay, trackers, and older revisions were not overwritten.
- This report and the recovery matrix are text-only documentation; they do not make any episode complete.
- Obsidian synchronization is not verified.

## Verification sources

- GitHub branch: `feat/ep01-production-foundation`
- EP01 tracker: `production/EP01/EP01_74SHOT_COVERAGE_REVIEW_TRACKER_v0.5.csv`
- EP01 prior audit: `production/EP01/EP01_74SHOT_TRACKER_AUDIT_2026-12-12.md`
- EP01 retrieval index: `production/EP01/EP01_ASSET_RETRIEVAL_INDEX.md`
- EP02/EP03 manifest: `production/EP01-EP02/MASTER_RETRIEVAL_AND_BACKUP_MANIFEST_v1.0.md`
- EP02/EP03 scripts and animatic records listed above.
- Recursive Git tree verified at HEAD `943da9c755944c635a50e8f8fee8f2254f3103b2`: 254 entries, no media binaries.
