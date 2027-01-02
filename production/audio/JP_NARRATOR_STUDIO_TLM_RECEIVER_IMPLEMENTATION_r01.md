# JP Narrator Studio to THE LAST MERIDIAN receiver implementation r01

Date: 2027-01-02 JST
Status: IMPLEMENTED OFFLINE ZIP RECEIVER / NOT DEPLOYED / NO LIVE ROUND-TRIP

## Scope
TLM has no published application URL or verified receiving service. This change therefore implements an offline local ZIP-ingest boundary, not a public HTTP endpoint. It does not guess a service, accept arbitrary internet uploads, or change Studio Production.

## Implementation
- src/studio_handoff.py validates Studio ZIP packages and imports each into a unique immutable batch directory.
- tests/test_studio_handoff.py contains seven tests: valid package, wrong voice, fallback, source mismatch, hash mismatch, path traversal and overwrite prevention.
- Exact allowlist: Phonon 31M model revision 92741c5b07d085ff840e26fea8ce43110b87852f; phonon-tts@0.10.2; voice catalogue revision 0ee17205f254b5abc43b266c8a0f215565c352f7; Bryony ID gfP44RlHwr2kEwk7; rights state COMMERCIAL_USE_CLEARED.
- Exactly NAR-001 through NAR-030 in canonical order; source cue sheet blob pinned to 4912539236713f106312d9c079da72e37965c45f.
- Validates ZIP CRC, entry count, path traversal, symlinks, manifest schema, project/episode, exact model/runtime/catalogue/voice, no fallback, per-cue SHA-256, mono 16-bit PCM 24kHz WAV duration and CREDIT.txt presence.
- Unique batch import never overwrites existing takes. Receipt remains PENDING_REVIEW.

## Run
python -m src.studio_handoff /path/to/EP01_Bryony_take01.zip --destination production/incoming_audio

ZIP contract: manifest.json, CREDIT.txt, and audio/NAR-001_Bryony_take01.wav through audio/NAR-030_Bryony_take01.wav. Manifest schema is tlm.studio-handoff.v1 with batch_id, source cue sheet blob SHA, exact engine/model/runtime/catalogue/voice identifiers, rights status, fallback_used=false and per-cue audio path, audio SHA, source text SHA and measured duration.

## Limits / non-claims
No public endpoint, Studio API, network job, audio generation or audio reception has been executed. Studio is unchanged. No iPhone round-trip. CREDIT.txt presence is checked, but notice contents are not legally certified. Source text hashes are format-checked; a later source adapter must compare each hash to the canonical cue text before creative approval. Receipt is technical acceptance only, not creator approval.

No GitHub Actions, merge, deploy, paid service, credentials or publication.