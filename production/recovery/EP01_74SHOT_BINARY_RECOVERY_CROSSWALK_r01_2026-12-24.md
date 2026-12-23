# THE LAST MERIDIAN — EP01 74-shot binary recovery crosswalk
Date: 2026-12-24 JST
Repository: tomatoto1977-hue/the-last-meridian
Branch: feat/ep01-production-foundation

## Source and method
- Canonical shot rows read from `production/EP01/EP01_74SHOT_CONFORM_AND_REBUILD_MAP_v0.3_SYMBOL_HOLD.csv`, blob `9a11505e299b990e8559534818450fb3b67d62f8`.
- Confirmed 74 data rows and 74 unique shot IDs across 12 sequences (SQ01-SQ12).
- Cross-referenced the locally recovered shot-specific ZIP inventory from 2026-12-23: 28 ZIP revision records, 23 unique shot IDs, all 28 ZIP CRC checks PASS.
- This crosswalk is limited to files recovered in the current session. “Not recovered” does not prove that a historical file does not exist elsewhere.

## Result
- 74 canonical shot IDs.
- 23 shot IDs have a matching candidate ZIP in the current recovered inventory.
- 51 shot IDs have no matching shot-specific ZIP in that inventory.
- 0 rights-cleared, 0 creator-approved, 0 master-eligible shots are established by this audit.
- All recovered assets remain candidate-only. ZIP integrity does not establish visual quality, story conform, continuity, licensing, or approval.

## Candidate ZIP IDs found
```
EP01-SQ01-SH002
EP01-SQ01-SH003
EP01-SQ01-SH004
EP01-SQ01-SH005
EP01-SQ01-SH006
EP01-SQ02-SH001
EP01-SQ02-SH002
EP01-SQ02-SH003
EP01-SQ02-SH004
EP01-SQ03-SH001
EP01-SQ03-SH004
EP01-SQ03-SH005
EP01-SQ04-SH005
EP01-SQ05-SH001
EP01-SQ05-SH002
EP01-SQ07-SH002
EP01-SQ07-SH003
EP01-SQ07-SH005
EP01-SQ07-SH006
EP01-SQ08-SH006
EP01-SQ09-SH002
EP01-SQ09-SH004
EP01-SQ09-SH006
```

## Known production holds retained
- SQ01-SH001 is not recovered in this session; SQ01 visual continuity mismatch remains unresolved.
- Existing conform conflicts SQ01-SH004, SQ03 canonical alignment, and SQ05 prompt/gap-matrix mismatch remain unresolved.
- SQ05 same-Aria/Recorded-Aria identity continuity has no approved visual reference.
- Voice is not cast/approved; Japanese subtitles remain unsynchronized; music/SFX and final mix are not approved.
- EP01 remains not complete. EP02/EP03 full picture production remains downstream of EP01 creator acceptance.

## Local audit artifact
- `TLM_EP01_74SHOT_BINARY_RECOVERY_AUDIT_r01_2026-12-24.zip`
- SHA-256: `8175e5c06dd94e65f562a113d07e66039c85d31f93835767a086ef8b94e37fc4`
- Contains a 74-row CSV crosswalk and JSON summary. This artifact is a local handoff; no binary media is committed to GitHub.

## Safety
No merge, deployment, GitHub Actions, publication, paid service, credential use, or external posting was performed. Canonical screenplay and conform map were not modified.
