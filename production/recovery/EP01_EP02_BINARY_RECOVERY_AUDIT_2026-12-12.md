# THE LAST MERIDIAN — Media Recovery Audit
Date: 2026-12-12 JST
Branch: `feat/ep01-production-foundation`
Pre-audit HEAD: `403b88da84fc5faec4f982d1898963fed45b3113`
Status: TEXT AUDIT COMPLETE / MEDIA BINARIES NOT RECOVERED

## Scope and method
- Read the current branch ref and recursively enumerated its Git tree.
- Tree at the pre-audit HEAD: 167 entries, 146 blobs.
- Binary extension scan for MP4, MOV, M4V, WAV, MP3, M4A, PNG, JPG/JPEG, WEBP, and ZIP: 0 matches.
- Re-read the current EP01 retrieval index, master retrieval manifest, EP01 iPhone remediation card, EP02 SQ03/SQ04 asset records, EP02 SQ03/SQ04 edit cards, and EP02 v0.5 recovery README/manifest.
- This audit is read-only with respect to existing production files. It does not change canon, approve assets, or claim a finished episode.

## EP01 — THE MISSING MINUTE
- Best-known historical edit remains `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4`, approximately 18:02.
- The v2 file is not present in the current Git tree or current working file set. No fresh SHA-256, ffprobe, full decode, loudness measurement, or playback review is available.
- Existing remediation card remains the correct work order: verify Q-001/Q-002 text overlays, listen to Q-003/Q-004 in context, preserve intentional Silence, use only approved JP Narrator Studio stems, and perform full iPhone playback.
- No replacement narration or guessed audio has been introduced.

## EP02 — THE GIRL OUTSIDE TIME
- Current binary record remains the 67.708333-second silent structural animatic v0.6, historically verified at SHA-256 `ef18ccf3d19fd495761882d92cae16c7aa48819d9634373e93604af5b6bb3c62`. The binary is not in the current Git tree.
- v0.5 recovery archive is documented as 30,178,328 bytes, 15 entries, 13 MP4 files, ZIP integrity PASS, SHA-256 `b8ab99f55e5c035e0a6dcbd33fef44285545ee0602c95caf0b7e4cb72dd42d1d`. It remains a historical local archive record, not a currently retrievable GitHub binary.
- SQ03/SQ04 derivative previews in v0.5 are excerpts re-encoded from v0.6; they are not the original standalone previews.
- SQ03 original still candidate SHA-256: `7a29e8a672a3a044e51a02df02b1e30be6def2434e7b8c5e4510013ffe99daaa`. Existing review flags the bright boundary as too emphatic and the red indicator as unnecessary. Not approved.
- SQ04 original still candidate SHA-256: `1e5ea6849ecfcfa57f18948e26b172cdf60d7c9e7b8721968eafed3023e3b4f6`. Not approved; corridor/floor/light continuity and rights review remain open.
- Current canon remains the 2026-12-11 corrected version: sealed records annex and stopped-time zone; Aria and Nova only; no train/Elian/other city insertion in EP02. Earlier contradictory train-based draft content is rejected.

## New candidate — EP02 SQ03 corridor plate r02
- A new still-image candidate was generated on 2026-12-12 as an alternate corridor establishing plate.
- Local filename: `a_cinematic_moody_industrial_corridor_archives_ha.png`
- Dimensions/format: 1672 × 941, RGB PNG
- Bytes: 1,847,712
- SHA-256: `236d827f47525155f2e57b323b618f4b2bb440f7043b78aaf00ba1cfcb63c3d5`
- No people, faces, readable text, named location, or canonical symbols are present.
- This is a visual alternative only. It is NOT a final asset, NOT approved for canon, and NOT approved for final cut or monetized publication. It must be compared against recovered/approved EP01 frames and other annex plates for architecture, lighting, color, and rights/terms before use.
- The PNG itself is not stored in this text record or committed to GitHub; the filename/hash are a retrieval reference only.

## Current blockers and next execution order
1. Recover the actual EP01 v2 MP4 and EP02 v0.6/v0.5 media bytes from a durable source; do not ask the user to re-upload if another recoverable store exists.
2. Re-run SHA-256, ffprobe, full decode, and representative visual/audio inspection on recovered files.
3. Compare EP02 SQ03/SQ04 candidates to approved EP01 frames; select/revise only after that comparison.
4. Complete JP Narrator Studio real-output, license, storage/recovery, and iPhone Safari acceptance; then record approved narration/dialogue stems.
5. Assemble picture, sound, and subtitles in sequence order; keep voice/music/SFX separate and preserve intentional Silence.
6. Full-length iPhone playback, technical QA, rights/provenance review, creator approval, then manual publication only after explicit approval.

## Release state
- EP01: NOT COMPLETE / NOT RELEASE-READY.
- EP02: NOT COMPLETE / NOT RELEASE-READY.
- Series: NOT COMPLETE / NOT RELEASE-READY.
- No merge, deployment, GitHub Actions run, paid generation, credential use, or publication was performed.
