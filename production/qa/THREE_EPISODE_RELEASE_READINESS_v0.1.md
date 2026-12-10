# THE LAST MERIDIAN — Three-Episode Release Readiness
Version: 0.1.0 | Date: 2026-12-10 JST
Status: PRODUCTION PREPAREDNESS / NOT RELEASE-READY

## Purpose
This is the operational release gate for EP01–EP03. It consolidates the current repository evidence and identifies the shortest safe path to a reviewable three-episode package. It does not replace the series bible, screenplay, QA report, or creator approval.

## Verified repository baseline
- Repository: `tomatoto1977-hue/the-last-meridian`
- Working branch: `feat/ep01-production-foundation`
- Branch HEAD at this readiness review: `5150fe1bb7dc0216173e109ceab86c0a8a05cb39` (before the subsequent blueprint commit).
- Main branch was not changed. No PR, merge, deployment, GitHub Actions run, paid asset purchase, or public posting was performed in this pass.

## Episode status

| Episode | Written package | Visual package | Audio / edit | Release state |
|---|---|---|---|---|
| EP01 — THE MISSING MINUTE | Screenplay v0.2 and Japanese translation v0.2; narration ID parity 30/30; SQ09 NAR-023 corrected to “trace / 手がかり” | Existing shotlist and remediation card; no current-session source MP4 available; visual defects Q-001–Q-010 remain open | Music/SFX cue sheet: 12 sequence cues + 14 SFX intentions; actual licensed music/SFX, voice, mix and export not complete | NOT LOCKED |
| EP02 — THE GIRL OUTSIDE TIME | Screenplay v0.1 draft; Japanese translation v0.1 draft; narration 24/24, dialogue 38/38 coverage | Twelve-sequence silent structure animatic v0.6 exists (67.708 sec); sequence slots use candidate still-plate coverage, including SQ05/SQ06; all candidate assets remain unapproved and the animatic is not a full episode. Picture Edit Blueprint v0.1 now defines target coverage for all 12 sequences. | Narration/dialogue cue sheets exist; no approved voice, recorded dialogue, mix, timed subtitles, or full-length render | NOT LOCKED |
| EP03 — SEVEN CITIES | Screenplay v0.1 draft; Japanese translation v0.1 draft; narration 24/24, dialogue 37/37 coverage | 7 previs prompts; twelve unapproved candidate stills (SQ01–SQ12) and a 72-second silent SQ01→SQ12 opening animatic v0.9; all remain previs only, not approved final-cut coverage. Picture Edit Blueprint v0.1 defines target coverage for all 12 sequences; mark and seven settlements remain undefined. | Narration/dialogue cue sheets exist; no approved voice, recorded dialogue, mix, timed subtitles, or full-length render | NOT LOCKED |

## Canon and editorial controls
- Nova's age, face, appearance, origin and voice remain unspecified until creator-approved references exist. Use back views, silhouette, hands, or cropped framing only.
- The UNKNOWN VOICE remains unidentified. The Silence mechanism remains unexplained.
- The wrist gesture is a clue, not a decoded instruction.
- EP03's mark remains obscured; do not finalize its geometry, orientation, or meaning.
- The seven settlements remain unnamed and visually undefined. The blank center is a question, not proof of an eighth settlement.
- The archive system is an institutional interface, not a named antagonist.
- Do not introduce monsters, portals, factions, explanatory cosmology, settlement names, or invented geography.
- Generated stills are candidates only. Every asset needs provenance/terms review and creator approval before final cut.

## Critical path — minimum viable review package
1. **Recover and identify source media.** Obtain the exact current EP01 source MP4 and confirm its filename, duration, frame rate, dimensions, audio streams and SHA-256 before editing. The historical scan timestamps in the EP01 remediation card are leads only; they have not been re-audited against the current file.
2. **Complete JP Narrator Studio acceptance.** Confirm the approved profile/engine, real TTS output, persistent storage/recovery, licensing and iPhone Safari workflow. Do not substitute an unapproved voice. Do not expose service tokens in browser code or exported project files.
3. **Generate approved narration and dialogue.** Use the locked screenplay revisions and cue sheets; record source/profile metadata and retain separate narration/dialogue stems.
4. **Complete picture edit.** Resolve EP01 Q-001–Q-010 against the actual source. For EP02, use `production/edit-plans/EP02_picture_edit_blueprint_v0.1.md` as the editorial handoff, then build and review the actual sequence coverage; the 67.7-second v0.6 animatic is only a silent structure reference. For EP03, generate only the minimum necessary plates from existing shotlists. Use editor overlays for text rather than generated text and preserve provisional corridor continuity in EP02.
5. **Music and sound.** Select only rights-cleared assets; record provenance and permitted uses. Build separate dialogue, narration, music and SFX stems. Respect the Silence as a deliberate sound-design event; do not fill it with explanatory effects.
6. **Subtitle and runtime lock.** Proofread against the locked script and actual approved audio. Create timed SRT only after audio exists. Measure each final cut; 17:00 is a target, not a verified runtime.
7. **Technical QA.** Export 16:9 master(s), verify audio peaks/clipping, subtitle legibility, black frames, missing media, continuity, and full-length playback on iPhone.
8. **Human release gate.** Creator reviews all three complete episodes, approves assets/credits/metadata, and explicitly authorizes publication. Publishing remains manual.

## Current blockers that require source material or human acceptance
- EP01 source MP4 is not present in the current working session; no actual repair, re-listening, mix, or export can be claimed.
- JP Narrator Studio RC46 and Safari implementation have automated test evidence, but real engine output, licensing, target-container operation, persistent-volume recovery, server-to-server integration and physical iPhone acceptance are not all proven.
- No approved character reference sheets for Aria or Nova.
- No final-cut approval for existing EP02 candidate stills.
- No rights-cleared, selected music/SFX library for the final mixes.
- No creator script lock, final audio approval, timed subtitles, full-length iPhone playback, or release approval.

## Completion definition
A reviewable release candidate exists only when each episode has:
- locked screenplay and approved performance;
- complete picture edit and approved/provenance-cleared assets;
- final dialogue/narration/music/SFX mix;
- synchronized Japanese subtitles;
- measured runtime and verified 16:9 export;
- full-length iPhone playback QA;
- creator approval.

The series is **not complete** until all three episodes meet these gates. Partial completion must be labeled by episode and by deliverable; a script, cue sheet, still candidate, automated test, or edit card is not a finished MP4.

## Session evidence
- Branch state read from GitHub API on 2026-12-10 JST.
- Screenplays, subtitle drafts, previs shotlist and QA report were read from the feature branch. EP02 v0.6 animatic, SQ06 candidate record, and current EP02/EP03 shotlist supplement were independently read back; the 67.7-second file remains structural only.
- Added `production/edit-plans/EP02_picture_edit_blueprint_v0.1.md` and `production/edit-plans/EP03_picture_edit_blueprint_v0.1.md` (12-sequence timing and coverage handoffs); both readbacks confirmed. EP03 candidate still/preview coverage has since been extended through SQ04 (four unapproved candidate plates) and the silent opening previs through 24 seconds (SQ01→SQ04). Current asset, animatic, shotlist, and QA evidence is recorded below; this remains previs, not a completed episode.
- EP01 audio cue sheet and edit remediation card were read from the feature branch.
- No source MP4 was uploaded in this session. No voice was generated, no music/SFX licensed, no MP4 exported, no Actions/deploy/merge/publication performed.


## 2026-12-10 — EP02 three-shot local animatic update
- The newly uploaded MP4 was inspected and matched the previously generated 4.5-second EP02-SQ01 preview exactly (SHA-256 `519376507434a5cb3f2e0e8f981d2bdee2998e087342bf98675ba630a20b7984`); it is not the EP01 source movie.
- A further 3-shot EP02 preview was assembled locally from the existing SQ01, SQ03 and SQ04 still candidates in that order.
- Output: `TLM_EP02_SQ01-SQ03-SQ04_animatic_3shot_v0.1.mp4`; H.264, 1920×1080, 24 fps, 324 frames, 13.458333 s, 4,214,274 bytes; SHA-256 `356ad4186d1c4e8c0df3742a4fdf363d803b37f1d581260ab79e27e841947bf2`.
- No audio, narration, subtitles, titles, or new lore added. All source stills remain unapproved candidates; this is a local previs assembly, not a finished scene or episode. SQ03 boundary/red indicator and SQ04 continuity remain review holds.
- Record: `production/animatics/EP02_3shot_animatic_v0.1.md` (GitHub readback verified).
- Overall release status remains NOT RELEASE-READY. EP01 source MP4, approved JP Narrator Studio audio, rights/provenance review, remaining shots, final mix, timed subtitles, measured runtime, full-length iPhone QA, and creator approval are still required.


## 2026-12-11 — EP03 SQ03 candidate coverage
- Generated one SQ03 archival-record workstation candidate still and a six-second silent still-plate preview for the screenplay beat “THE FIRST MATCH”. Source PNG: 1672×941 RGB, 2,013,756 bytes, SHA-256 `c9df2389d328504e5acf737e25ce4a34b6ae2b815ae9132c1138daf93786b049`. Preview: H.264 1920×1080, 24fps, 144 frames, 6.000 sec, 1,209,032 bytes, SHA-256 `094256babf417275a96a19ad2bca99e3aecceed0c01b0b247551d499e2329d87`; ffprobe readback confirmed.
- The monitor document remains blurred/unreadable; no date, location, issuer, source identifier, settlement name, or canonical mark geometry was invented. Preview contains only a subtle still-plate push-in, with no audio or performance.
- Added asset record `production/assets/EP03-SQ03-SH001_r01_asset_record.md`; shotlist supplement updated. Asset/preview remain unapproved candidates pending creator approval, provenance/usage terms, continuity and editorial review.
- EP03 now has four unapproved candidate still/preview beats recorded (SQ01–SQ04) and a 24-second SQ01–SQ04 opening animatic; this is incremental silent still-plate previs, not an episode cut. All three episodes remain NOT RELEASE-READY. No source MP4 recovery, narration, music/SFX licensing, timed subtitle, full-length render, deployment, merge, Actions, or publication occurred.


## 2026-12-11 — EP03 opening previs extended through SQ03
- Assembled the existing six-second SQ01 and SQ02 still-plate previews with the new six-second SQ03 preview in screenplay order. Output `TLM_EP03_SQ01-SQ03_opening_animatic_v0.2.mp4`: H.264 1920×1080, 24fps, 432 frames, 18.000 sec, 4,780,985 bytes, SHA-256 `847c32b8bfd80e40b82b4666a143f03671e13e70d0052671e0239504631ed242`; ffprobe readback confirmed.
- Updated EP03 visual status from three to four unapproved candidate stills and from 18 to 24 seconds of silent opening previs through SQ04. This is not an episode cut; no audio, performance, subtitles, final-cut approval, or rights clearance is included. Overall release state remains NOT RELEASE-READY.


## 2026-12-11 — EP03 SQ04 and 24-second opening previs
- Added SQ04 “DIFFERENT CLOCKS” candidate still/preview. Source PNG 1672×941 RGB, 2,411,440 bytes, SHA-256 `91eeab15a9a1391089b41cf47cbf7d343b716bef66c3352d9777b6f24878ea57`. Six-second H.264 preview 1920×1080, 24fps, 144 frames, 2,795,627 bytes, SHA-256 `507a290d1f4b241abb0e0c98dd3c7ba716b73458fa6833e3845de57295ecacf3`; ffprobe readback confirmed.
- Assembled v0.3 opening previs through SQ04: 24.000 sec, 576 frames, H.264 1920×1080 24fps, 8,049,663 bytes, SHA-256 `988f0d85c8ac76ae77f7d5913511660a650facf2b6c81ac9000b7b15c796de13`; ffprobe readback confirmed.
- EP03 visual coverage now has four unapproved candidate stills (SQ01–SQ04) and 24 seconds of silent opening previs. No readable date/time/source data or canonical mark geometry was introduced. All plates are still-image push-ins; no audio, subtitles, actual performances, creator approval or rights clearance. Not an episode cut. Overall three-episode state remains NOT RELEASE-READY.


## 2026-12-11 — EP03 SQ05 and 30-second opening previs
- Added SQ05 “THE CORRECTION” candidate still/preview. Source PNG 1672×941 RGB, 1,765,726 bytes, SHA-256 `f60af7b6bc6867e81d06d38fd244316e26b0ff8b5a039c191abd67b3a419a2e1`. Six-second H.264 preview 1920×1080, 24fps, 144 frames, 1,144,599 bytes, SHA-256 `e609b5afa8560d833ba69849e5b75b920eb91960e68cbc68e6ca4250648ee065`; ffprobe readback confirmed.
- Assembled v0.4 opening previs through SQ05: 30.000 sec, 720 frames, H.264 1920×1080 24fps, 9,267,024 bytes, SHA-256 `babd31c5ff44d97ff28c9371378de672de1d84657613e1a15450fbbf19d01d40`; ffprobe readback confirmed.
- EP03 visual coverage now has five unapproved candidate stills (SQ01–SQ05) and 30 seconds of silent opening previs. All plates are still-image push-ins; no audio, subtitles, actual UI/character performance, creator approval or rights clearance. Not an episode cut. Overall three-episode state remains NOT RELEASE-READY.


## 2026-12-11 — EP03 SQ06 candidate and 36-second opening previs
- Added EP03-SQ06-SH001 r01 anonymous cropped-hand/condensation tabletop candidate. No face or identifying Nova design; no canonical mark geometry or completed drawing. PNG 1671×941 RGB, 1,812,924 bytes, SHA-256 `d1a8ebe78becce50da037933aaf3badbfd943af65336ed24dc4aa165be91b314`.
- SQ06 six-second silent still-plate preview: H.264 1920×1080, 24fps, 144 frames, 6.000 sec, 1,307,332 bytes, SHA-256 `1ea37d0b65fa9cbd7aa3a2f0e0ce3a0ccf1dbfaecc7729bdc16bb2b15e5a0c80`.
- Combined existing SQ01–SQ05 v0.4 with SQ06 to create SQ01–SQ06 opening animatic v0.5: H.264 1920×1080, 24fps, 864 frames, 36.000 sec, 10,573,738 bytes, SHA-256 `a14cca6f7be7138e830fbac034d3507e08c5fe776fa85f7615178c1bb6d33bce`. FFprobe readback confirmed. Silent still-plate push-ins only; no acting, animated drawing, audio, subtitles, or final transitions.
- Added asset record, animatic record, and SQ06 shotlist addendum; individual GitHub readbacks confirmed. All six EP03 plates remain unapproved candidates. This is not a completed scene, 17-minute episode, or release candidate. Provenance/usage terms, creator approval, continuity, approved JP Narrator Studio audio, final sound, timed subtitles, full-length edit, iPhone QA, and human release approval remain outstanding.
- No main/PR/merge/deploy/Actions, paid asset purchase, credentials, or publication. Obsidian sync not verified.
- Evidence: local PNG/MP4 hashes and FFprobe; GitHub feature-branch file readbacks. Confirmed 2026-12-11 JST.


## 2026-12-11 — EP03 SQ07 candidate and 42-second opening previs
- Added EP03-SQ07-SH001 r01 ordinary-research-desk candidate. Generic maintenance/inspection/routing/power-grid reference motifs only; no real issuer, organization mark, canonical EP01 mark, readable label, date, source ID, settlement name, or new geography. PNG 1672×941 RGB, 2,142,049 bytes, SHA-256 `b2902aef5de9c22b801a84faa4c9a336df570f0b52c077485d3f891e6a947253`.
- SQ07 six-second silent still-plate preview: H.264 1920×1080, 24fps, 144 frames, 6.000 sec, 1,012,772 bytes, SHA-256 `827bea1a7d28218c64a4b839767ca0b01729c5bc5ede4d0f33363b3534a071c4`.
- Combined existing SQ01–SQ06 v0.5 with SQ07 to create SQ01–SQ07 opening animatic v0.6: H.264 1920×1080, 24fps, 1008 frames, 42.000 sec, 11,585,711 bytes, SHA-256 `181ccb417539563afa0357db38109b5634ee2a519c7ccd8a0821ef38856134fc`. FFprobe readback confirmed. Silent still-plate push-ins only; no acting, animated interface, audio, or subtitle timing.
- Added SQ07 asset record and animatic record; shotlist addendum updated. GitHub readbacks confirmed each changed file and expected hash. Seven candidate plates remain unapproved; this is not a completed scene, 17-minute episode, or release candidate. Provenance/usage terms, creator approval, continuity, approved JP Narrator Studio audio, final sound, timed subtitles, full-length edit, iPhone QA, and human release approval remain outstanding.
- No main/PR/merge/deploy/Actions, paid asset purchase, credentials, or publication. Obsidian sync not verified. Overall three episodes remain NOT RELEASE-READY.
- Evidence: local PNG/MP4 SHA-256 and FFprobe; GitHub feature-branch file readbacks. Confirmed 2026-12-11 JST.


## 2026-12-11 — EP03 SQ08 candidate and 48-second opening previs
- Added EP03-SQ08-SH001 r01 candidate showing four independent, differently oriented paper records and a translucent comparison sheet. Record surfaces remain unreadable; no canonical mark, final geometry/orientation/stroke count, source ownership, date, identifier, settlement name, or geography introduced. The screenplay-required “hypothesis only” label remains an editor overlay task, not generated text. PNG 1672×941 RGB, 2,298,461 bytes, SHA-256 `d507912f6a0073b49c095ac2a0627b99db19f4811ddd3befcb29de1ede3dc0fa`.
- SQ08 six-second silent still-plate preview: H.264 1920×1080, 24fps, 144 frames, 6.000 sec, 1,264,818 bytes, SHA-256 `c1b9b0d9b126e26fc1b0a8edf52bf93a6269d6afe50f2bcb101ffe2958a56fa4`.
- Combined existing SQ01–SQ07 v0.6 with SQ08 to create SQ01–SQ08 opening animatic v0.7: H.264 1920×1080, 24fps, 1152 frames, 48.000 sec, 12,849,714 bytes, SHA-256 `9496a93d24b258df026e13b30f038de789039428cd77ba1b98569946e9c9d649`. FFprobe readback confirmed. Silent still-plate push-ins only; no actual overlay animation, performance, audio, or timed subtitles.
- Added SQ08 asset record and animatic record; shotlist addendum updated. GitHub readbacks confirmed all changes and expected hashes. Eight candidate plates remain unapproved; this is not a completed scene, 17-minute episode, or release candidate. Provenance/usage terms, creator approval, continuity, proofread “hypothesis only” overlay, approved JP Narrator Studio audio, final sound, timed subtitles, full-length edit, iPhone QA, and human release approval remain outstanding.
- No main/PR/merge/deploy/Actions, paid asset purchase, credentials, or publication. Obsidian sync not verified. Overall three episodes remain NOT RELEASE-READY.
- Evidence: local PNG/MP4 SHA-256 and FFprobe; GitHub feature-branch file readbacks. Confirmed 2026-12-11 JST.


## 2026-12-11 — EP03 SQ09 candidate and 54-second opening previs
- Added EP03-SQ09-SH001 r01 candidate: rugged sealed/offline terminal, unreadable index rows, seven source cards in soft focus, separate seventh card. No readable source IDs, network logs, paths, dates, issuer, labels, settlement names, geography, canonical mark geometry, or device provenance. The cropped hand is anonymous/Aria insert, not Nova. PNG 1672×941 RGB, 1,898,913 bytes, SHA-256 `8b905a7a0092225be9d1d8b140ff901196aa038ff66781e3026abb0a62601d72`.
- SQ09 six-second silent still-plate preview: H.264 1920×1080, 24fps, 144 frames, 6.000 sec, 929,466 bytes, SHA-256 `8275b0d4af32fd09c52240b1a654834a5e1b440ba7c5dc2f70dcb5cdde4825f2`.
- Combined SQ01–SQ08 v0.7 with SQ09 to create SQ01–SQ09 opening animatic v0.8: H.264 1920×1080, 24fps, 1296 frames, 54.000 sec, 42,896,891 bytes, SHA-256 `8d15952216d11c9c95530da33b4eb719d3466c398b644fa25e8e1cc97187f805`. FFprobe readback confirmed. Nine six-second silent still-plate previs shots only.
- Added SQ09 asset record and animatic record; shotlist addendum updated. QA EP03 row updated to nine unapproved stills and 54-second previs. GitHub readbacks confirm all modified files and expected hashes.
- This is not a completed scene, 17-minute episode, or release candidate. Creator approval, provenance/usage terms, continuity, approved JP Narrator Studio audio, final sound, timed subtitles, full-length edit, iPhone QA, and human release approval remain outstanding. Three episodes remain NOT RELEASE-READY.
- No main/PR/merge/deploy/Actions, paid asset purchase, credentials, or publication. Obsidian sync not verified.
- Evidence: local PNG/MP4 SHA-256 and FFprobe; GitHub feature-branch readbacks. Confirmed 2026-12-11 JST.


## 2026-12-11 — EP03 SQ10–SQ12 editorial handoff prepared
- Added `production/shotlists/EP03_SQ10-SQ12_shotlist_editorial_handoff_v0.1.md`, grounded in screenplay v0.1. Defines board negative-space treatment for SQ10, exact request text and offline terminal checks for SQ11, and EP01 pulse / expected-interval / terminal-flash requirements for SQ12.
- Explicitly blocks invented maps, coordinates, names, source IDs, issuer/protocol metadata, timestamps, canonical mark geometry, Nova face/origin reveal, unapproved audio substitutes, and supernatural/antagonist explanations.
- File was read back from feature branch; content checks confirmed SQ10, SQ11, SQ12 and exact terminal text. This is a pre-production handoff only: no SQ10–SQ12 visual candidate plates or full sequence edits have been created. Existing nine unapproved stills and 54-second silent opening previs remain unchanged. EP03 remains NOT LOCKED and all three episodes NOT RELEASE-READY.
- Evidence: GitHub feature branch file create/readback. Confirmed 2026-12-11 JST.


## 2026-12-11 — EP03 SQ10–SQ12 candidate plates and 72-second opening previs v0.9
- Created original neutral candidate plates for SQ10 blank-center comparison board, SQ11 offline archive request, and SQ12 missing-interval note/terminal. Exact scripted text only; no invented names, coordinates, source identifiers, issuer, protocol, timestamps, canonical mark, or recovered audio substitute.
- Three individual six-second H.264 previews: SQ10 1920×1080/24fps/144 frames/6.000 sec/5,782,675 bytes/SHA-256 daca92a009500fbee274b4b9bdbe1aac222b5cff0c47fa39e11d4aad29250cbb; SQ11 1920×1080/24fps/144 frames/6.000 sec/5,494,488 bytes/SHA-256 bfc92ffecdd818977b7c3bea95f4d9509e14e516db91d7fe97336ef2819efc02; SQ12 1920×1080/24fps/144 frames/6.000 sec/6,390,404 bytes/SHA-256 f9bc858430545c67f0546ac2db5e924b5a8d8ae3ec8029d5682eeda7d74e19f9.
- Extended existing SQ01–SQ09 v0.8 with SQ10–SQ12 to create TLM_EP03_SQ01-SQ12_opening_animatic_v0.9.mp4: H.264 1920×1080, 24fps, 1728 frames, 72.000 sec, 60,562,311 bytes, SHA-256 34c363b5fe85f707aead056e61e2cf61f1c53502336532fbf72301abf2a999cc. FFprobe readback confirmed.
- All twelve plates remain unapproved still candidates; the preview is silent still-plate push-ins only. No performance, approved narration/dialogue, recovered EP01 pulse, music/SFX, timed subtitles, 17-minute full edit, runtime lock, iPhone playback QA, or human release approval. EP03 remains NOT LOCKED; all three episodes remain NOT RELEASE-READY.
- Evidence: local PNG/MP4 SHA-256, FFprobe, GitHub feature-branch file readbacks. No main/PR/merge/deploy/Actions, paid asset purchase, credentials, or publication. Confirmed 2026-12-11 JST.
