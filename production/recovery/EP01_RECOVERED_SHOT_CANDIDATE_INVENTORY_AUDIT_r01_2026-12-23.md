# EP01 recovered shot-candidate inventory audit r01

Date: 2026-12-23 JST
Repository: tomatoto1977-hue/the-last-meridian
Branch: feat/ep01-production-foundation
Audited branch HEAD before this record: e6a6f6a3138185d683b5ab67167b9c5f82701342

## Scope and method
Inspected the candidate ZIP files currently mounted in the working session. Excluded contact-sheet-only, continuity-review, and review-reel packages. Each shot-specific ZIP was opened and its CRC tested; ZIP SHA-256 and byte size were recorded in the accompanying local CSV. This is a recovered-file inventory, not a complete 74-shot conform audit.

## Results
- Shot-specific candidate ZIP revision records: 28
- Unique shot IDs represented: 23
- ZIP CRC checks: 28 PASS / 0 FAIL
- Unique IDs found: EP01-SQ01-SH002, SH003, SH004, SH005, SH006; SQ02-SH001, SH002, SH003, SH004; SQ03-SH001, SH004, SH005; SQ04-SH005; SQ05-SH001, SH002; SQ07-SH002, SH003, SH005, SH006; SQ08-SH006; SQ09-SH002, SH004, SH006.
- SQ01-SH001 was not present among the mounted shot-specific ZIPs.
- No shot is promoted to approved or master-eligible by this audit.

## Local recovery package
- Bundle: TLM_EP01_RECOVERED_SHOT_CANDIDATE_ZIPS_r01_2026-12-23.zip
- SHA-256: 2c6ff70d8f0b3504b8d40070e024ef222121d9fb06fb2c8615616f4f6be59d9d
- Size: 50,220,195 bytes
- ZIP integrity: PASS
- Contents: 28 shot-specific ZIP revision records plus CSV inventory and JSON summary.
- The binary bundle is a local conversation deliverable; it is not stored in GitHub or attached to Notion by this record.

## Limitations and disposition
- This inventory does not establish exact mapping of every asset to the active 74-shot conform map, visual continuity, story correctness, rights/model/source clearance, creator approval, or inclusion in an edit.
- Several SQ02/SQ03 graphics are separate editorial inserts and remain uncomposited into approved environment plates.
- Previously documented SQ01 continuity mismatch and conform conflicts (SQ01-SH004, SQ03, SQ05) remain open; do not mark them resolved.
- Candidate PNGs are not approved footage. No character face/wardrobe lock, voice approval, synchronized subtitles, music/SFX master, full episode edit, or creator acceptance is established.
- EP02/EP03 full picture production remains on hold until EP01 is accepted.

## Next critical path
1. Reconcile all 74 conform-map rows against the exact recovered binaries and mark each as missing / candidate / editorial insert / continuity reviewed / approved.
2. Resolve SQ01 environment continuity and the known conform conflicts before creating a story-conformed test.
3. Composite editorial UI plates into their matched environment shots only after canonical UI and screen-perspective review.
4. Build a 30–60 second story-conformed test only from creator-approved assets; otherwise keep it explicitly watermarked as an unapproved internal review.
5. Complete audio, synchronized subtitles, rights/provenance, final MP4 verification, iPhone full playback/seek QA, and creator acceptance.

No merge, deploy, GitHub Actions, publishing, credential use, or paid service use was performed.
