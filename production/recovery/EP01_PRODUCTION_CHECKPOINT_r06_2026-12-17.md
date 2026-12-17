# EP01 Production Checkpoint r06 — 2026-12-17

## FFmpeg assembly helper smoke test
- The repository helper `production/tools/build_ep01_animatic.py` was mirrored into the chat runtime and executed against a one-row test manifest.
- Input: one unapproved archive-station candidate, 2.0 seconds; review-only override explicitly enabled.
- Output: `TLM_EP01_helper_smoke_test.mp4`, 2.000 seconds, H.264, 1920×1080, 24fps, 593,372 bytes.
- SHA-256: `1686e8aed16ec2453cdcec9195f252a0f9c2ebc0f7c1f3ec5ddb527d18f81b80`.
- Full FFmpeg decode PASS; FFprobe PASS.
- This verifies the helper's basic single-shot path only. It does not verify multi-shot continuity, final audio mix, subtitle timing, or full-length master assembly.

## Existing verified state
- FFmpeg/FFprobe 7.1.5 available.
- 10-second anonymous archive-station review insert: 1920×1080/24fps/H.264, full decode PASS, candidate not assigned or approved.
- Canonical 74-shot render manifest template created from matrix v0.2; 74 unique shot rows; image_path blank and approved=no for all.
- GitHub handoff, candidate record, helper, checkpoint r05, 74-shot manifest and 300-episode retrieval index are preserved and readback-verified.

## Hard blockers
- No current binary for historical 18:02 quality-edit v2 in this runtime.
- 74 verified individual shot assets not yet assembled.
- No approved voice cast or narration/dialogue recordings.
- Japanese subtitle text is not timed.
- Music/SFX mix and full 17-minute master are not complete.
- iPhone full-playback QA and creator approval are not complete.

## Safety
No paid services, credentials, merge, deployment, GitHub Actions, public publishing or automatic posting.
