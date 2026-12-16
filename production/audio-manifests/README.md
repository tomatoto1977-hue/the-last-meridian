# Audio asset intake

This directory stores immutable provenance and review metadata. **Historical Elliot HD manifests are retained for audit only; Elliot HD was withdrawn by creator direction on 2026-12-15 and is not an active candidate or approved voice for current THE LAST MERIDIAN production.** Their historical `review_status` fields describe the earlier 2026-12-05 review only and do not override the later withdrawal.

## Intake requirements
- Keep each original audio file byte-for-byte in a durable user-controlled file store until redistribution/publication rights are verified.
- Assign a unique asset_id and immutable revision.
- Record project_id, speaker_id, provider, voice_variant, language, script_id, script SHA-256, exact file name, MIME type, byte size, measured duration, freshly computed audio SHA-256, rights source and check date, current casting status, review status, creation date, and approval reference.
- Never include credentials, account identifiers, private URLs, or secrets.
- Unknown rights or unreviewed audio = HOLD.
- Do not mark audio quality approved without human listening review.
- Subtitle timing must be derived from the actual approved audio.
- A later creator withdrawal supersedes an earlier voice approval for current casting; preserve both dates and never revive a withdrawn candidate by relying on an old manifest.
