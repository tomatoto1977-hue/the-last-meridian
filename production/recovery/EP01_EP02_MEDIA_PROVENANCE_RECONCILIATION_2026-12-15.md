# EP01 / EP02 media provenance reconciliation

Date: 2026-12-15 JST  
Branch: `feat/ep01-production-foundation`  
Status: EVIDENCE RECONCILIATION / MEDIA BINARIES NOT RECOVERED IN CURRENT SESSION

## Purpose

Reconcile conflicting historical descriptions of the 2026-12-11 EP01/EP02 recovery snapshot and distinguish text records, historical byte-verification reports, and media binaries currently available for fresh inspection.

## Sources freshly read on 2026-12-15

1. Notion Agent Operating Guide v0.0.6, read before project work.
2. Notion EP02 production packet and attached text files:
   - `TLM_EP02_MEDIA_RECOVERY_v0.4_2026-12-11.md`
   - `TLM_EP02_ASSEMBLY_RUNBOOK_v0.3_2026-12-11.md`
   - `TLM_MASTER_RECOVERY_INDEX_2026-12-11.md`
   - `TLM_MASTER_RECOVERY_INDEX_v0.2.2_2026-12-11.md`
3. GitHub feature-branch readbacks:
   - `production/EP01/EP01_ASSET_RETRIEVAL_INDEX.md`, blob `e23b75159f8a4edd0cf3c766b364346261a040c4`
   - `production/EP01-EP02/MASTER_RETRIEVAL_AND_BACKUP_MANIFEST_v1.0.md`, blob `826b4ce25d63c47c52cd13a2ed02a77c99742bf7`
   - `production/recovery/EP02_EP03_PREVISUALIZATION_COVERAGE_AUDIT_2026-12-12.md`, blob `c8a911f58936a925a64cf8911a2a61fc3eeae441`
   - `production/shotlists/EP02_61_SHOT_ASSET_MAP_r01.md`, blob `7c017d696e6ad64d2d42fcfae8f8fe42bbee2f7e`
4. Exact-name search of current conversation files and personal Library for the recovery ZIP and the named EP01/EP02 MP4s. No matching media binary result was returned.
5. GitHub branch tree audit recorded in the 2026-12-12 coverage audit: no media-extension binaries in the three audited branches; no releases.

## Provenance correction — 2026-12-11 ZIP

The Notion file `TLM_EP02_MEDIA_RECOVERY_v0.4_2026-12-11.md` calls `TLM_EP01_EP02_RECOVERY_SNAPSHOT_2026-12-11.zip` a "User-provided archive".

That attribution conflicts with the contemporaneous GitHub master manifest and recovery index, which state that the ZIP was created in the assistant's 2026-12-11 session and had:
- 27,307,921 bytes
- historical SHA-256 `cea5e64a4c2499a82008c7d290f4e991fd97c5f0e46278537f42bc4a29cb7eee`
- EP02 v0.6 master + ten SQ previews (SQ01, SQ02, SQ05–SQ12), README and JSON manifest
- no EP01 video bytes

**Corrected attribution:** treat the archive as an assistant-generated session artifact, not a user-provided upload. The v0.4 source attribution is erroneous and must not be repeated as fact.

The v0.4 file's recorded historical checks (ZIP integrity, 11 matching hashes, ffprobe and full decode) are historical reports. The source ZIP itself is not available in the current session for fresh re-verification. Its `TODO_SOURCE_SHA` field is unresolved. Do not treat the recorded ZIP hash as freshly rechecked today.

## Current binary availability

| Asset | Best-known historical state | Current session state |
|---|---|---|
| EP01 `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4` | Approx. 18:02 quality-edited animatic; v2 audio-level revision; historical LUFS -28.9 | Binary absent from current files/Library search; SHA, probe, decode, loudness and playback NOT RUN |
| EP02 `TLM_EP02_12sequence_structure_animatic_v0.6.mp4` | 67.708333s, 1920×1080, 24fps, silent; historical SHA `ef18ccf3d19fd495761882d92cae16c7aa48819d9634373e93604af5b6bb3c62` | Binary absent from current files/Library search; fresh probe/decode NOT RUN |
| EP02 SQ01, SQ02, SQ05–SQ12 previews | Ten preview MP4s historically recorded in the recovery snapshot | Binaries absent from current files/Library search; fresh checks NOT RUN |
| EP02 SQ03/SQ04 standalone previews | Not present in v0.4 recovery report | Not found; do not claim they exist |
| 2026-12-11 recovery ZIP | Historical assistant-generated artifact; 27,307,921 bytes | No matching binary in current files/Library search; current ZIP integrity/hash NOT RUN |

The four Notion files retrieved in this session are text documents, not media. Their successful retrieval does not mean the media referenced by them was recovered.

## Correct status interpretation

- EP01: latest historical quality-edit revision identified; binary recovery OPEN.
- EP02: historical v0.6 silent structural animatic and ten preview files were reported as verified in the 2026-12-11 session; current binary recovery is NOT REPRODUCED in this session.
- EP02 17-minute final assembly: absent.
- EP02 61-shot ledger: coverage plan only; 61 individual finished shots are not present.
- Narration 24 + dialogue 38: NOT_RECORDED / NOT_APPROVED per the runbook.
- EP01 visual reference frames, series look lock, JP Narrator Studio approved stems, final subtitles, full-length iPhone playback and creator approval remain outstanding.
- EP01, EP02 and the series are NOT COMPLETE / NOT RELEASE-READY.

## Retrieval route — do not make re-upload the first assumption

1. Search the existing Notion design record and project packet for the exact archive and MP4 filenames; inspect actual file blocks, not just text mentions.
2. Search the existing private Library by exact filename and relevant prior artifact names.
3. Inspect current conversation attachments and their actual mounted files; never infer a path from a filename.
4. Inspect the existing GitHub branch and release assets; do not add large MP4s to GitHub without a separately approved storage design.
5. Only if no retrievable binary exists after these checks, ask the creator for the single missing source file or an iPhone Files share. Preserve the original and verify the exact bytes after receipt.

## Change control

This is an additive correction record. It does not alter the screenplay, continuity lock, shot map, media, or existing recovery reports. Historical records are retained; the conflicting attribution is explicitly corrected here.

No merge, PR, GitHub Actions, deployment, publication, payment, credential use, or external sharing was performed. Obsidian synchronization is unverified.

## Verification record

- Created: 2026-12-15 JST from fresh Notion, GitHub and Files readbacks.
- GitHub commit: to be recorded after creation.
- Binary media checks: NOT RUN because source binaries were not available.
