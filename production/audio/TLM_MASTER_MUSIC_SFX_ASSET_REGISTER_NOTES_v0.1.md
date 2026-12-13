# THE LAST MERIDIAN — Master Music & SFX Asset Register
Version: 0.1.0 | Created: 2026-12-13 JST
Status: INTAKE REGISTER / NO MUSIC OR SFX ASSETS APPROVED

## Scope
This register consolidates the cue-level music and sound-effects requirements from the current EP01, EP02, and EP03 cue sheets. It is an intake and acceptance-control document, not a sound library and not a completed mix.

## Reconciliation
- EP01: 12 music cues + 14 SFX cues.
- EP02: 12 music cues + 25 SFX cues.
- EP03: 12 music cues + 26 SFX cues.
- Total: 101 unique episode-scoped cue records (36 music; 65 SFX).
- Cue IDs are episode-scoped (for example EP01-MUS-01 and EP02-MUS-01) to prevent accidental cross-episode collisions.
- Every row is initialized NOT_SOURCED / HOLD_NOT_ASSESSED / NOT_REVIEWED / NOT_CONFORMED. Empty provenance fields are intentional; no provider, license, attribution, hash, file metadata, or timing is invented.

## Mandatory intake gate
A candidate cannot move from HOLD until all applicable fields are filled and independently checked:
1. Exact provider/creator and source URL.
2. Exact license/terms URL, commercial-use permission, redistribution limits, attribution requirement, and date checked.
3. Original filename, MIME type, byte size, measured duration, and SHA-256.
4. Creator review and iPhone listening review; record approved/rejected and reviewer/date.
5. Cue-specific picture in/out measured from the approved edit. Sequence guide windows are not final timecodes.
6. Separate dry narration/dialogue/music/SFX stems. Never print music into voice stems.

Unknown rights, missing provenance, unverified file integrity, or absent human review = HOLD. No asset is approved by the presence of a cue design alone.

## Continuity locks
- EP01: preserve the missing-minute full sound vacuum; UNKNOWN VOICE remains unidentified; wrist gesture remains unresolved; source pulse is not decoded.
- EP02: sealed annex / Aria and Nova only; no train, Elian, invented city, or supernatural voice identity; two washer tests remain distinct; seven clicks only, no eighth.
- EP03: seven settlements remain unnamed; board is not a map; center stays blank; EP01 pulse may be reused only from the exact recovered, hash-verified, creator-approved original. If absent or unapproved, omit it; never recreate it.
- Silence is intentional content. Do not fill it with generic risers, reverse impacts, sub-bass hits, or tails.

## Narration inventory exception (not a music/SFX cue)
- EP01 NAR-005–010: manifest records one approved Elliot HD narration segment, 21,816 ms / 130,896 bytes, SHA-256 e4a04bdc75ca9a776c828cb935bbf2c24297e1b1c81969236f2e3ae364af6005. The original MP3 is outside this public repository. Approval covers the specified six-line narration asset only; it does not certify placement, subtitle sync, mix, or final episode QA.
- EP01 NAR-001–004 manifest is explicitly a test recording; do not treat it as a final production stem.
- EP02 and EP03 cue sheets list 24 narration cues each and 38 / 37 dialogue cues respectively, but currently verify zero approved production recordings in their cue-sheet status statements.
- The JP Narrator Studio remains the designated workflow dependency for subsequent voice work; do not substitute an unapproved voice.

## Verification boundaries
This register was derived from the three current GitHub cue sheets and their exact blob SHAs. It does not verify any audio binary because no corresponding music/SFX binaries were supplied in the repository. Do not infer that the user's iPhone/iCloud storage is empty.
