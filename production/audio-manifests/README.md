# Audio asset intake
This directory stores metadata only until a supplied audio file has been inspected and its rights reviewed. Do not commit Elliot HD audio to this public repository unless redistribution/publication rights are confirmed.

## Intake requirements
- Store audio originals outside the public repository until permission to publish is verified.
- Assign a unique asset_id and immutable revision.
- Record project_id, speaker_id, provider, voice_variant, language, script_id, script SHA-256, file name, MIME type, byte size, measured duration, audio SHA-256, rights source and check date, review status, creation date.
- Never include credentials, account identifiers, private URLs, or secrets.
- Unknown rights or unreviewed audio = HOLD.
- Do not mark audio quality approved without human listening review.
- Subtitle timing must be derived from the actual approved audio.
