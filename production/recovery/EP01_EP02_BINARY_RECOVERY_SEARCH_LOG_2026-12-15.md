# EP01 / EP02 binary recovery search log — 2026-12-15

Date: 2026-12-15 JST  
Branch: `feat/ep01-production-foundation`  
Status: SEARCH COMPLETE FOR CURRENT CONNECTED SOURCES / BINARY NOT LOCATED

## Objective

Locate the actual bytes of the best-known EP01 master, EP02 v0.6 structural animatic, the two historical recovery ZIPs, and the missing SQ03/SQ04 preview binaries without asking the creator to re-upload assets already available.

## Exact targets

| Target | Historical identity | Search result in this session |
|---|---|---|
| `TLM_MASTER_RECOVERY_v0.2.2_2026-12-11.zip` | 6,615,774 bytes; SHA-256 `d827addc6f286630ae69de1089b89a8cb055e7259f111894f24f4144ee41670e`; 36 entries; 35-file manifest | NOT LOCATED |
| `TLM_EP01_EP02_RECOVERY_SNAPSHOT_2026-12-11.zip` | 27,307,921 bytes; SHA-256 `cea5e64a4c2499a82008c7d290f4e991fd97c5f0e46278537f42bc4a29cb7eee`; historical package of EP02 v0.6 + ten SQ previews | NOT LOCATED |
| `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4` | Approximately 18:02; historical audio revision -28.9 LUFS, not remeasured | NOT LOCATED |
| `TLM_EP02_12sequence_structure_animatic_v0.6.mp4` | 67.708333s, 1920×1080, 24fps, silent; historical SHA-256 `ef18ccf3d19fd495761882d92cae16c7aa48819d9634373e93604af5b6bb3c62` | NOT LOCATED |
| SQ03 / SQ04 individual preview MP4s | Separate files historically absent from the 11-MP4 snapshot | NOT LOCATED |

## Searches performed

1. Read Agent Operating Guide v0.0.6 before project work.
2. Re-fetched Notion EP02 production packet and project design/history page.
   - The EP02 packet contains exactly four file blocks: master recovery index, v0.2.2 master recovery index, EP02 media recovery v0.4, and EP02 assembly runbook v0.3. These are Markdown text documents, not ZIP or MP4 binaries.
   - The design/history page contains historical filenames and QA notes for prior EP01 review reels/ZIPs, but no `notion-file-block://` attachment references and no direct file URLs for those binaries.
   - Notion search for the exact archive and EP01 review ZIP names returns the EP02 production packet as a text match, not a downloadable binary attachment.
3. Resolved all four actual file-block references in the EP02 packet to signed Notion download URLs. All four resolved as Markdown attachments only; no binary archive block was present to resolve.
4. Searched current conversation files and personal Library by exact archive and MP4 filenames, including the two ZIP names, EP01 v2 MP4, EP02 v0.6 MP4 and SQ03/SQ04 candidate previews. No matching media file was returned. Unrelated Library inventory files were excluded.
5. Searched GitHub code in `tomatoto1977-hue/the-last-meridian` for the exact v0.2.2 ZIP, EP01 v2 MP4, EP02 v0.6 MP4 and SQ03 preview filenames. No repository code/file result was returned. No media binary is to be inferred from the Markdown indexes.
6. Re-read GitHub retrieval index, master manifest, 61-shot map and asset inventory delta. They confirm historical identity and prior checks, not current binary availability.

## Important package distinction

- The **6.62 MB Master Recovery v0.2.2** is an index/register/manifest recovery package. The Notion index says it contains earlier text handoff packages, EP01 historical asset register (17 records), EP02 historical asset register (19 records), and a 35-file SHA manifest. Do not assume it contains EP01 or EP02 master MP4 bytes.
- The **27.3 MB Recovery Snapshot** is a separate historical package that did contain EP02 v0.6 plus ten sequence previews, according to the 2026-12-11 manifest. It did not contain EP01 v2.
- Neither archive binary is attached to the current Notion production packet, available in the current conversation/Library search, or found by GitHub code search.

## Evidence boundary and corrected status

- Historical ZIP integrity, SHA, ffprobe and full-decode results remain historical results from 2026-12-11; they were not repeated because neither archive's bytes were available.
- EP01 v2: historical version identified, current binary NOT RECOVERED.
- EP02 v0.6 and ten representative previews: historical package contents/QA identified, current binaries NOT RECOVERED.
- SQ03/SQ04 individual previews: NOT FOUND in the historical snapshot and NOT LOCATED now.
- 61-shot coverage map and 62-cue crosswalk are text production plans; they are not video/audio deliverables.
- No image/video/audio was generated or recorded in this search. No existing media was altered.
- EP01/EP02 remain NOT COMPLETE / NOT RELEASE-READY.

## Next action

The connected-source search is exhausted for the exact binary targets. To proceed with actual edit, only the missing binary source is required:
1. Best option: the 27.3 MB `TLM_EP01_EP02_RECOVERY_SNAPSHOT_2026-12-11.zip` to restore EP02 v0.6 and its ten representative previews.
2. Separately, `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4` (or a later approved EP01 export) for the EP01 look/sound reference.
3. The 6.62 MB v0.2.2 ZIP is useful for historical registers and SHA manifest but is not a substitute for the two media files above.

If the creator shares the exact ZIP/MP4 once, preserve the original, verify byte count and SHA-256 against the historical records, then run ZIP integrity, ffprobe, full decode, and playback. Do not request all 61 shots or all 62 audio files again at this stage.

## Change control

Additive evidence log only. No edits to screenplay, continuity, shot map, acceptance matrix, or historical reports. No merge, PR, GitHub Actions, deployment, publishing, payment, credentials, or external sharing.
