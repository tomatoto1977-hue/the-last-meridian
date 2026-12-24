# EP01 74-shot canonical-timing still assembly r01 — 2026-12-24

## Result
Created a full-length 17:00 review assembly using one existing still-image candidate for each of the 74 canonical shot IDs, with shot boundaries derived from the active conform map v0.3 on branch `feat/ep01-production-foundation`.

- Duration: 1,020.000 seconds.
- Format: H.264, 640×360, 24 fps.
- Shot coverage: 74/74 IDs represented.
- FFmpeg full decode: PASS.
- Recovery ZIP integrity: PASS.
- MP4 SHA-256: `2678c1cebaecacddd8688bd4aeb2c3f9cc4e259dc93447cd98f141e5c8ee3611`.
- ZIP SHA-256: `beb9fe3f2c6a8b5cf75a6ce02f3584f0567402707ed82d5ce5744fb9a9db08d0`.

## Important status
This is a conform-timed still-image assembly review, NOT a finished picture master. The source audit r02 records 0 rights-cleared, 0 creator-approved and 0 master-eligible shots. One candidate archive was selected per shot; no claim is made that the candidate imagery is visually approved or fully story-conformant. No camera animation, transitions, BGM, SFX, narration or synchronized subtitles are included. No iPhone playback/seek acceptance or creator approval has occurred.

## Timing correction
The active screenplay v0.4.1 and conform map show SQ05 as 05:30–07:00 and SQ06 as 07:00–08:30. The prior full-length proxy incorrectly inserted a 10-second gap because it used a 70-second SQ05 review segment and a separate 10-second slate. This 74-shot assembly instead follows the canonical shot-level timing pattern and totals exactly 17:00. The prior proxy remains unchanged as historical evidence.

## Next gates
1. Creator/editor visual review of all 74 shots; replace any unsuitable candidate.
2. Rights/provenance clearance and explicit creator approval for every retained asset.
3. Complete camera movement, transitions and controlled graphics.
4. Add BGM/SFX after picture design.
5. Export and verify the silent picture master.
6. Last, generate English narration in JP Narrator Studio; synchronize Japanese subtitles after narration.

No merge, deployment, GitHub Actions, publishing or paid service was used.
