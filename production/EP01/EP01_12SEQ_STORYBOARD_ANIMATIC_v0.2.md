# EP01 — 12-sequence storyboard animatic v0.2 rebuild record

Date: 2026-12-12 JST
Branch: feat/ep01-production-foundation
Status: REBUILT STORYBOARD REVIEW CANDIDATE / NOT FINAL CINEMATIC EPISODE

## Recovery and correction
- Recovered the exact prior v0.1 MP4 and ZIP from the current working environment; hashes matched the earlier record.
- Re-ran ffprobe and full FFmpeg decode on v0.1: 17:00, 1280x720, H.264, 12fps, 12,240 frames; decode exit 0.
- Frame sampling and blackdetect revealed long empty/black intervals in v0.1; it was not a clean picture master.
- Rebuilt v0.2 directly from the individual storyboard stills and per-sequence timing CSVs, rather than using the black intermediate MP4s.
- Recovered 73 individual panels. The screenplay defines SQ05-SH001–SH007; the shotlist had only six SQ05 rows. Updated the shotlist to include SQ05-SH007, aligning it to the screenplay (commit 9ea96dd29163d5414e487ae6256d4fe1a7e7c88a).

## v0.2 technical properties
- Runtime 1,020.000 seconds (17:00).
- 73 storyboard panels, 12 sequences, 12,240 frames.
- H.264 1280x720 at 12fps, silent.
- Gentle center zoom on still panels; hard cuts between shot panels.
- Full FFmpeg decode PASS (exit 0).
- MP4 SHA-256: 450df19f248af557e35a18ee07f44328a4b399d14f2bf6a56e363361edad8b46.
- Review ZIP SHA-256: e69d3e4380e5de7d9574c576c0d22b2db5a0236edf69197ef46733c1ffc16a9d.

## Visual review findings
- SQ01–SQ09 have relevant concept panels present, but remain unapproved storyboard imagery, not cinematic footage.
- SQ10–SQ12 reuse the personal-travel-record / sealed-annex interface motif across multiple beats. These panels do not provide the distinct shot coverage required by the screenplay; replace them.
- Dark interface panels trigger generic blackdetect because their backgrounds are intentionally dark; visible text/interface elements are present in sampled frames. Treat blackdetect results as review flags, not proof of full-black frames for this stylized UI sequence.
- Still-panel freeze detection is not a meaningful acceptance criterion for a storyboard animatic.
- Shotlist is now 73 rows; shot-by-shot creative approval remains pending.

## Canon and audio guards
- UNKNOWN VOICE remains unidentified; Elian is not physically seen in EP01.
- NAR-023 remains exactly “It had left a trace.”
- Do not invent settlement names, location codes, exact future date, mark meaning or cosmological explanation.
- No EP02 material mixed into EP01.
- No provisional narration or eSpeak. No BGM/SFX or timed subtitles without approved assets and measured sync.
- Human approval required before public release.

## Remaining critical work
1. Replace SQ10–SQ12 panels with distinct screenplay-accurate coverage.
2. Recheck SQ01–SQ09 at shot level and approve Aria/station continuity.
3. Rebuild and run technical + editorial QA after panel replacements.
4. Add approved JP Narrator Studio audio and timed Japanese subtitles only after final picture/dialogue timing is established.
5. Complete rights/provenance and iPhone full playback.
