# EP02 Recovery v0.4 — iPhone binary restore guide

Updated: 2026-12-11 JST
Repository: `tomatoto1977-hue/the-last-meridian`
Branch: `feat/ep01-production-foundation`
Directory: `production/recovery/EP02_MEDIA_RECOVERY_v0.4/`

## What is already stored in GitHub

- [README.md](./README.md) — recovery facts and limits.
- [QA_REPORT.json](./QA_REPORT.json) — per-file hashes and technical QA.
- Both text files were fetched back from GitHub and verified on 2026-12-11.

The 54,918,117-byte ZIP and its MP4 payloads are NOT stored in GitHub yet. The GitHub connector used for this task supports UTF-8 text file writes, not binary uploads. Do not mistake this guide or the manifests for a media backup.

## Prepared binary upload set

The archive `TLM_EP02_MEDIA_RECOVERY_v0.4_2026-12-11.zip` was split into three byte-contiguous pieces, each below 20 MiB, for manual upload using GitHub's web interface on iPhone.

| File | Bytes | SHA-256 |
|---|---:|---|
| `TLM_EP02_MEDIA_RECOVERY_v0.4_2026-12-11.zip.part00` | 18,874,368 | `d19aed943dc01e6af932505d0cdc53d2e4c719a77064a60686f6e2a648891005` |
| `TLM_EP02_MEDIA_RECOVERY_v0.4_2026-12-11.zip.part01` | 18,874,368 | `7174fb94ad1efd8046d13d7db70ef2fcb2e3d9489808190641d9f43fda041b70` |
| `TLM_EP02_MEDIA_RECOVERY_v0.4_2026-12-11.zip.part02` | 17,169,381 | `d134bbe1e288b4a288594211ad06a3137d51cdbf1a0c159d59a0851fe0861e2a` |

Original archive:
- Bytes: 54,918,117
- SHA-256: `72de21ef66f8c98914d323ddbf4a877186ec3472cb991fc33cb5c7da0a162a77`

The parts are not standalone ZIP files. They must be concatenated in exact order: part00, part01, part02. The reconstructed archive must match the original byte count and SHA-256 above before extraction.

## iPhone upload procedure

1. Save the prepared parts ZIP from the ChatGPT conversation to the iPhone Files app, preferably in iCloud Drive.
2. In Files, tap the parts ZIP once to extract it. Confirm the folder contains all three `.partNN` files, `PARTS_MANIFEST.json`, and `UPLOAD_GUIDE_IPHONE.md`.
3. In Safari, open this repository and switch to branch `feat/ep01-production-foundation`.
4. Navigate to `production/recovery/EP02_MEDIA_RECOVERY_v0.4/`.
5. Use **Add file → Upload files**. Select the three part files and `PARTS_MANIFEST.json` from Files. Upload the guide only if desired; this document already contains the instructions.
6. Commit to the same feature branch. Do not merge, deploy, run Actions, or publish.
7. After upload, verify that all four uploaded files are present and their sizes match the table/manifest. A filename-only check is insufficient.

If GitHub's mobile upload flow rejects any part, stop and retain the local archive in Files/iCloud Drive. Do not report the GitHub binary backup as complete.

## Reconstructing the ZIP

The byte parts must be joined in lexical order without separators or newline characters. Use a trusted binary concatenation method on a device with file access. After reconstruction, verify:
- file size = 54,918,117 bytes
- SHA-256 = `72de21ef66f8c98914d323ddbf4a877186ec3472cb991fc33cb5c7da0a162a77`
- ZIP integrity test passes

The iPhone Files app does not provide a universal built-in byte-concatenation action. Do not rename one part to `.zip` and try to extract it. If no trusted concatenation method is available on iPhone, preserve all parts and the original archive locally rather than claiming restoration.

## Project status

- EP02 media recovery v0.4: local archive verified; split upload set prepared and ZIP-tested.
- GitHub binary storage: PENDING manual upload and readback.
- EP02 final 17-minute episode: NOT COMPLETE.
- EP01 latest historical v2 media binary: NOT RECOVERED.
- Character/location/series visual continuity: HOLD pending approved EP01 reference frames and creator review.
