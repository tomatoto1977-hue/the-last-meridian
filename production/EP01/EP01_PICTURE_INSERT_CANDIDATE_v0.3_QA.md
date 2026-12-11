# EP01 Picture Insert Candidate v0.3

Date: 2026-12-11 JST  
Status: TECHNICALLY VERIFIED REVIEW CANDIDATE — NOT FINAL MASTER

## Inputs
- Base picture: `THE_LAST_MERIDIAN_EP01_PICTURE_ONLY_v0.2.mp4`
- Base duration: 1008.000 sec (16:48), 1280×720, H.264, 12 fps.
- Base audio: AAC stereo 48 kHz; retained without replacement.
- Inserts: 12 labelled concept clips from the v0.1 integration handoff.

## Assembly
A 7-second labelled insert was placed at the start of each of the 12 screenplay sequence positions. Since the base picture is 16:48 while screenplay v0.2.0 targets 17:00, screenplay target boundaries were proportionally mapped to the 1008-second base. The remaining base footage was retained between insert slots.

This is a provisional mathematical mapping, not editorially verified scene-boundary detection. The inserts are concept imagery and not canon-locked final footage.

## Technical QA
- ffprobe duration: 1008.000 sec — PASS
- Video: H.264, 1280×720, 12 fps — PASS
- Audio: AAC, stereo, 48 kHz — PASS
- Full FFmpeg decode: PASS, exit code 0, no decode errors
- Black-frame scan (threshold duration ≥0.5 sec): 0 detections
- Freeze scan (duration ≥5 sec): 0 detections
- Output size: 214,965,475 bytes
- Output SHA-256: `a52da19014993c8890ad270ea1906cfffe2a91d85f98fa24994f6eb689b8de75` (replace with local QA value before production lock)

## Open creative / release gates
- Verify each insertion against actual scene cuts at normal speed.
- Aria / Recorded Aria identity and costume continuity are not approved.
- Final BGM / SFX mix is not approved; base audio is retained.
- No approved narration is embedded; no temporary narration was used.
- Japanese subtitle timing/SRT/VTT is incomplete.
- Full iPhone playback and human creative approval have not been performed.
- Rights / provenance review is incomplete.

## Canon safety
- UNKNOWN VOICE remains unidentified.
- Elian is not physically shown in EP01.
- Wrist gesture, mark, three-one pulse and future date remain unresolved.
- NAR-023: “It had left a trace.”
- No invented settlement names, location codes or exact future date.
- No EP02 train or Elian material added.

## Decision
The render is technically complete as a provisional insert assembly, but it is not an approved episode master and must not be published or represented as final.
