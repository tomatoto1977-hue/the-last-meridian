# THE LAST MERIDIAN — EP01–EP03 Production Execution Checkpoint
Date: 2026-12-16 JST
Revision: r01
Status: RECOVERY / PRE-PRODUCTION CHECKPOINT — NOT A FINISHED FILM
Branch: `feat/ep01-production-foundation`
Parent branch HEAD at inspection: `903ad66b410c49436c7603997b1996af4f843a6b`

## 1. Purpose
This checkpoint consolidates the latest repository evidence and recovered Notion source indexes into one actionable production state for EP01, EP02 and EP03. It is additive. It does not replace scripts, shot ledgers, audio cue sheets, the Voice Bible, previous checkpoints, or historical masters.

## 2. Authority and non-negotiable controls
- Series foundation: `docs/SERIES_BIBLE.md`, blob `92c1da87d33dc96217dfafaad69bddfe675ee696`, v0.1.0-draft; creator review still required.
- EP02 screenplay: `docs/EPISODES/EP02_SCREENPLAY_v0.1.md`, blob `ba6e3af2699c74e681f1b08376bf44b6e9920b75`, development draft.
- EP03 screenplay: `docs/EPISODES/EP03_SCREENPLAY_v0.1.md`, blob `9fc180dcdfc847c7cf0000e50cfce16ea364d0a3`, development draft.
- EP01 screenplay source used by the current audio cue sheet: `docs/EPISODES/EP01_SCREENPLAY_v0.2.md`, blob `3e03b860b5bb6311389b9af26fe34fad231f30f2`, development draft / not production-locked.
- Voice authority: `production/audio/TLM_VOICE_BIBLE_CASTING_MATRIX_v0.2.md`, blob `3435f5a973deea07eb4f6153bb000789ebd62810`; CASTING DESIGN ONLY / NOT CAST-LOCKED.
- Elliot HD is withdrawn and must not be used or reintroduced. No final voice ID is selected. EP01 narrator direction remains natural, intimate, intelligent, restrained female or androgynous-presenting mid-register. Aria and narrator are distinct roles. UNKNOWN VOICE remains unidentified. RECORDED ARIA remains silent. No Nova, Elian or Regent EP01 dialogue may be invented.
- Never infer a voice ID from a different test package. The historical narration pack 5/6 metadata and playback record are not a casting lock, not a source-text hash, and not evidence of the voice ID.
- Preserve all prior revisions and original bytes. Do not overwrite. A text index is not a binary backup. Every new asset needs provenance, rights, exact bytes, SHA-256, technical inspection, full decode/playback as applicable, and creator approval.
- iPhone-first and free-first. No paid generation, credentials, GitHub Actions, merge, deployment, auto-posting or publication without separate explicit approval. Human approval before publication.

## 3. Current evidence snapshot

### EP01 — THE MISSING MINUTE
- 74-shot recovery matrix: `production/EP01/EP01_74SHOT_MEDIA_RECOVERY_MATRIX_v0.1.csv`, blob `474bd94ff1a934d61f853ec3bb3ccd2550d3cea2`.
- Re-read of the current matrix: 74/74 rows explicitly report no media binary in the current branch tree; 74/74 are not eligible for a master. Panel-asset markers are storyboard/concept claims, not proof of image bytes.
- Best-known historical quality edit: `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4`, approximately 18:02. The binary is not in the current GitHub tree or currently retrievable files. No fresh hash, probe, decode, loudness measurement or playback can be claimed.
- EP01 cue sheet r01 contains 30 narration cues and 11 dialogue cues as an extraction/planning artifact from the development-draft screenplay. It is not a production recording authorization.
- EP01 music/SFX cue sheet is design only; no licensed music/SFX assets are selected or approved.
- Current EP01 state: SCRIPT REVIEW + MASTER BINARY RECOVERY + VISUAL ASSET RECOVERY + CASTING/RIGHTS HOLD.

### EP02 — THE GIRL OUTSIDE TIME
- Canon: sealed records annex and one stopped-time corridor; Aria and Nova only. No train, Elian, station, city arrival, extra character, monster, portal or explanatory Silence mechanism. Nova's face, age, body, costume, origin and voice remain unapproved.
- 61-shot asset acceptance matrix r01: blob `8fb641dfb745b79712c1e9de7c7460289cc151d4`; 61/61 planned shot IDs, 12/12 historical representative candidate preview names, 49/61 without individual preview verification. All candidates remain unapproved; no provenance/rights clearance or creator approval inferred.
- iPhone assembly execution pack v0.5: blob `5c13cc9b7d49517233da12b5cc0cad941448231d`; prompt handoff ready, picture generation/approval/final edit HOLD. 24 narration + 38 dialogue cue IDs = 62 sequence-level cues; none are approved recordings or shot-level timing.
- Historical v0.6 silent structural animatic: 67.708333 sec, 1920x1080, 24fps, H.264, 14,870,856 bytes, historical SHA-256 `ef18ccf3d19fd495761882d92cae16c7aa48819d9634373e93604af5b6bb3c62`. The binary is not currently retrievable, and no fresh probe/decode was run.
- The 49-shot missing-coverage prompt pack is text-only prompt handoff, not generated image/video assets.
- Current EP02 state: SHOT PROMPT HANDOFF READY / ALL PICTURE ASSETS AND AUDIO APPROVAL HOLD / NOT A FINISHED FILM.

### EP03 — SEVEN CITIES
- Canon: seven independent source records/settlements remain unnamed and visually undefined; repeated mark stays partially obscured/incomplete; comparison-board center remains blank; no eighth city, coordinates, map, or inferred geometry.
- EP03 48-shot acceptance matrix r01: blob `b6be6eb01a0f05a93745d4f228ea565904c7805f`; 48 planned shot IDs; all 48 currently NOT RECEIVED / HOLD.
- EP03 48-shot still prompt pack r01: blob `c5844a6eb7c9d889147508a0ecfcf647c6b8ed4e`; text prompt package only, no generated images, no references approved.
- 61-shot audio conform map is draft planning only. 24 narration + 37 dialogue cues remain unrecorded/unapproved; no final subtitles, mix or full-length render.
- Historical 72-second silent opening animatic is a previs reference only; binary not available for fresh inspection in this session.
- Current EP03 state: PROMPT/SHOT PLANNING READY / ALL MEDIA, RIGHTS, AUDIO AND CREATOR APPROVAL HOLD.

## 4. Recovery evidence and corrections
- Notion EP02 production packet has been re-read. It contains text attachments for historical recovery indexes/runbooks and signed Notion file links. These are source documents, not the MP4/ZIP bytes they describe.
- Recovered historical Master Recovery v0.2.2 index states a locally verified ZIP named `TLM_MASTER_RECOVERY_v0.2.2_2026-12-11.zip`, 6,615,774 bytes, SHA-256 `d827addc6f286630ae69de1089b89a8cb055e7259f111894f24f4144ee41670e`, 36 entries. Its own record says the ZIP is not attached to Notion and does not contain EP01/EP02 master MP4 binaries. The ZIP bytes themselves are not currently available for re-verification.
- Recovered historical Master Recovery Index 2026-12-11 identifies EP01 v2 and EP02 v0.6 as best-known historical revisions but explicitly says current master bytes are not recovered.
- The 2026-12-11 snapshot attribution was corrected in `production/recovery/EP01_EP02_MEDIA_PROVENANCE_RECONCILIATION_2026-12-15.md`: it was assistant-generated, not user-provided. Do not repeat the erroneous attribution.
- Narration pack 5/6 prior-session inspections and iPhone playback were documented in `production/recovery/MASTER_RECOVERY_AND_READBACK_PROTOCOL_2026-12-16.md`. Actual binaries are not currently retrievable; exact voice ID/source text hash/audio hash/EP01 cue mapping remain unknown. Do not reconstruct or infer them.
- No source media has been recovered in this checkpoint. No media generation, re-encode, audio regeneration or final edit was performed.

## 5. Critical path — execute in this order

### Gate A — Recover immutable source masters and references
1. Recover EP01 v2 audio-level MP4 and its closest source/revision package from the original user-controlled storage or existing Notion/GitHub binary attachment, if one exists.
2. Recover EP02 v0.6 master and its historical sequence preview set; separately locate the 2026-12-11 v0.2.2 ZIP bytes if available.
3. For every recovered file: record original filename, actual byte size, SHA-256, container/codec, dimensions, FPS, duration, streams, full decode, representative frames, audio listen/loudness and rights/provenance. Preserve source bytes unchanged.
4. Do not treat old sandbox paths, filenames, manifests or text attachment links as present binary files.

### Gate B — Lock production source text and visual identity
1. Obtain creator approval for the exact EP01 screenplay wording (or an explicitly approved revision) before using any audition or narration for picture.
2. Recover EP01 approved reference frames before locking palette, lens, grain, architecture, costumes or series-wide look.
3. Resolve EP01 Q-001–Q-010 against the actual picture source. Review all 74 shot concepts; only promote assets after exact-file visual and rights review.
4. Keep EP02 and EP03 prompts provisional until Gate B references exist. Do not invent or lock Nova identity.

### Gate C — Voice and audio
1. Run the JP Narrator Studio pilot only from exact approved source text. Record displayed studio version, exact voice/model ID, engine, locale, settings, text hash, audio hash, WAV properties, license/credit evidence and iPhone listening decision.
2. Keep narrator and Aria separate. Keep UNKNOWN VOICE unidentified and RECORDED ARIA silent.
3. Do not batch-generate remaining cues until the short pilot has a documented PASS and creator approval. Keep NAR/DLG/MUS/SFX stems separate.
4. Reconcile historical narration pack 5/6 only from the actual original binaries and their embedded manifests; never infer identity or mapping.

### Gate D — EP02 picture build
1. Reconcile the 12 representative candidates against recovered EP01 reference frames and EP02's same-annex/corridor continuity.
2. Generate/recover missing individual shots from the 49-shot prompt pack only after creator review of each prompt batch and permitted free tool use.
3. Physical-action shots SQ03/SQ04 require visible before/action/after evidence; a still or optical zoom cannot pass.
4. Verify all 61 shots, exact action, adjacent continuity, rights, hash, and creator approval. Assemble against measured footage, not the 17:00 planning target.

### Gate E — EP03 picture build
1. Use the 48-shot prompt pack and acceptance matrix as draft work orders only.
2. Generate/recover assets in sequence order after visual identity and prompt review; retain anonymous hands/back/silhouette framing until character references are approved.
3. Preserve seven outer evidence positions and blank center; keep the mark incomplete and each source's damage distinct.
4. Require shot-level technical, provenance, continuity and creator review before edit inclusion.

### Gate F — Final episode masters
For each episode separately: measured picture edit; approved narration/dialogue; rights-cleared music/SFX; exact Japanese subtitles after audio lock; measured cue conform; mix/loudness/true peak; export; full decode; full iPhone playback; checksum; binary readback from durable storage; creator approval. Publication approval is separate and remains NOT GRANTED.

## 6. Durable artifact rule
- GitHub remains the canonical home for code, text plans, shot ledgers, checksums and provenance manifests.
- The actual master media bytes must also live in a durable binary store that can return the original file. Notion indexes and text files are not a substitute.
- Each export is a new revision. Keep original and all prior revisions; never overwrite.
- After storage, read back the exact file and recompute SHA-256. Record the verified iPhone Files/iCloud Drive path only after the user has saved and tested it.
- No binary archive is considered safely backed up until the bytes are downloaded/re-opened and hash-verified.

## 7. Current completion verdict
- EP01: NOT COMPLETE / MASTER BINARY RECOVERY OPEN.
- EP02: NOT COMPLETE / 61-SHOT PICTURE AND AUDIO HOLD.
- EP03: NOT COMPLETE / 48-SHOT MEDIA INTAKE HOLD.
- Three-episode package: NOT RELEASE-READY.
- Confirmed in this pass: current branch text readbacks, shot inventory counts and gate states, Notion text index retrieval, prior recovery-record corrections.
- Not run in this pass: binary media hash/probe/decode, frame review, audio regeneration, voice casting, final mix, full episode export, iPhone full-playback, publication.

## 8. Next checkpoint trigger
The next production pass should begin with exact-file recovery from the durable Notion file references and any original user-controlled storage, then proceed to the EP01 script approval/visual-reference gate. Do not re-request already inspected metadata; ask for a file only after the exact existing binary locations have been exhausted.
