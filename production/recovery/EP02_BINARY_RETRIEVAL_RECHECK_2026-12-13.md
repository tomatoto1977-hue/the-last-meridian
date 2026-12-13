# THE LAST MERIDIAN — Binary Retrieval Recheck
Date: 2026-12-13 JST
Repository: tomatoto1977-hue/the-last-meridian
Branch: feat/ep01-production-foundation
Status: RECHECK COMPLETE / HISTORICAL MEDIA NOT RETRIEVABLE FROM CONNECTED SOURCES

## Fresh checks performed
- Read the live branch ref: HEAD `2912f0a5aa115548ea0c3e6acff38ccb8db2f3d9`.
- Read the recursive Git tree at that exact HEAD: 224 entries.
- Scanned the complete tree for MP4, MOV, M4V, WAV, MP3, M4A, PNG, JPG/JPEG, WEBP and ZIP: 0 matching binary files.
- Read GitHub Actions artifact inventory: `total_count=0`; there is no workflow artifact archive available to download. No workflow was run.
- Read recovery v0.4 README, iPhone restore guide and QA report; read recovery v0.5 README and derived-preview manifest.
- Searched the available Notion workspace for the exact v0.4/v0.5 archive filenames and searched available conversation/Library files for the named ZIPs and historical EP01/EP02 MP4s. No matching binary archive or media file was returned. Search results that did not match were not treated as evidence.
- Re-read the existing AI開発統合ログ. It remains the durable Notion destination.

## Historical records (not revalidated media)
- EP02 v0.4 archive: 54,918,117 bytes; SHA-256 `72de21ef66f8c98914d323ddbf4a877186ec3472cb991fc33cb5c7da0a162a77`; historical report records 11 MP4s and ZIP/ffprobe/full-decode PASS.
- EP02 v0.5 archive: 30,178,328 bytes; SHA-256 `b8ab99f55e5c035e0a6dcbd33fef44285545ee0602c95caf0b7e4cb72dd42d1d`; historical report records 13 MP4s (master + 10 available originals + 2 derived SQ03/SQ04 excerpts) and ZIP integrity PASS.
- The v0.5 SQ03/SQ04 clips are derived excerpts from the 67.708-second silent v0.6 master, not recovered original previews.
- EP01 v2 quality edit was historically described as approximately 18:02 but its binary remains unrecovered.
- The recovery README explicitly says the ZIP binaries were not stored in GitHub. The iPhone restore guide describes split parts for manual upload, but those parts are absent from the current Git tree.

## Production decision
- Do not fabricate or regenerate the historical archive from its manifests; hashes are identifiers, not media bytes.
- Do not treat the 67.708-second silent structural animatic or 4.5-second SQ03/SQ04 derivatives as completed shots or a 17-minute episode.
- The 49-shot prompt pack remains a valid production handoff, but its prompts have not been rendered into assets.
- Next practical media gate: obtain the actual archive bytes from the user's existing Files/iCloud Drive location or another original storage location, then verify archive size and SHA-256 before extraction. If the archive is unavailable, create new media only as clearly labelled draft candidates after creator review; preserve EP01-look and canon holds.
- No request is made to re-upload files already present in an accessible source; the connected sources searched in this recheck did not expose the binaries.

## Safety
Read-only source inspection only before this report. No paid generation, credential use, GitHub Actions, merge, deployment, auto-posting or publication. No creator approval is inferred.
