# EP02 asset inventory delta — 2026-12-14

Date: 2026-12-14 JST
Applies to: production/shotlists/EP02_61_SHOT_ASSET_MAP_r01.md
Status: ADDITIVE RECOVERY NOTE — does not replace r01, does not approve any asset, and does not claim binary recovery in this session.

## Why this delta exists

The 61-shot asset map r01 is the canonical coverage ledger. Later Notion records document additional still-image candidates and still-plate previews for several IDs that were not individually listed in r01. This delta preserves those discoveries without rewriting the original ledger or upgrading still plates into action-complete shots.

Evidence basis: Notion AI開発統合ログ entries dated 2026-12-14 and the EP02 production packet. The referenced PNG/MP4 binaries were not available in the current execution session; the values below are historical recorded metadata, not fresh binary verification.

## Candidate inventory

| Shot ID | Recorded candidate | Historical technical record | What it proves | Current classification |
|---|---|---|---|---|
| SQ02-SH002 | a_hyper_realistic_cinematic_close_up_macro_of_a.png | PNG RGB 1672×941, 1,871,551 bytes; SHA-256 d44a99335d9762704201304b178a08cc5e6dc701998b99934c5ef95421ba03db; generator ref 1547e4a8-c2d2-4d4d-a230-f20bef8c97cd | Wet industrial latch and condensation as a macro still. | STILL CANDIDATE / latch motion, click, continuity, rights and creator approval not proven. |
| SQ02-SH003 | a_highly_detailed_macro_close_up_still_life_a_dar.png | PNG RGB 1672×941, 1,917,941 bytes; SHA-256 00195e3a19c71752880dd4b3a3bf75d58df2c4e0269ae2b4cc6774b7a4f86b4b; generator ref 67064ace-add2-4d5e-a09c-c8c122acc97e | Macro still of paper fiber being handled with precision tweezers. | STILL CANDIDATE. Fiber recovery action, sound, and 17-second shot not proven. |
| SQ02-SH003 | TLM_EP02_SQ02_SH003_r01_stillplate_preview.mp4 | H.264, 1920×1080, 24fps, 144 frames, 6.000s, silent, 568,621 bytes; SHA-256 77c50f19d10e5794fcb17155c10a9a80ab19a028245a48a38cddd1e5cfeb7206 | Historical ffprobe and full-frame decode passed; the preview is an optical push-in on a still image. | STILL-PLATE PREVIEW / not fiber-recovery motion and not a finished 17-second shot. |
| SQ02-SH005 | a_cinematic_ultra_detailed_close_up_macro_shot_of.png | PNG RGB 1672×941, 1,879,154 bytes; SHA-256 106a390a407986be61755196018e2999aaaa4c856395a50ffa29a75c38736720; generator ref 9c35a958-7c05-43c3-b0d3-9cdb7ba0e56a | Cropped hand touching a wet industrial latch. | STILL CANDIDATE / latch movement, click, completed entry attempt and 17-second action not proven. |
| SQ02-SH005 | TLM_EP02_SQ02_SH005_r01_stillplate_preview.mp4 | H.264, 1920×1080, 24fps, 144 frames, 6.000s, silent, 797,455 bytes; SHA-256 5234f5f1598dee3bc71ece7d771d22034c5044c02555df51d016d81349b56da4 | Historical ffprobe and full-frame decode passed; optical push-in on still image only. | STILL-PLATE PREVIEW / not latch motion or completed action. |
| SQ03-SH005 | a_cinematic_close_up_macro_scene_a_worn_slightly.png | PNG RGB 1672×941, 1,960,617 bytes; SHA-256 50d15ade5c89173cb00c62a1d13f38a2449f39d6b03eb7d726d0ed0adb46ce13; generator ref 31fca42e-32da-42dc-8dee-a03593845451 | Still showing paper leading edge apparently stopped near a floor seam. | STILL CANDIDATE / seam is placeholder, not canon; paper movement and physical stop not proven. |
| SQ03-SH005 | TLM_EP02_SQ03_SH005_r01_stillplate_preview.mp4 | H.264, 1920×1080, 24fps, 144 frames, 6.000s, silent, 721,508 bytes; SHA-256 40d99ec49e5b38bc54b32c839f4001bf54deae7127fae3c72aaf7390eb5a1844 | Historical ffprobe and full-frame decode passed; optical push-in on still image only. | STILL-PLATE PREVIEW / fails required moving-paper boundary test; retain HOLD. |
| SQ04-SH001 | r03 washer/pencil macro still candidate | PNG RGB 1672×941, 1,992,962 bytes; SHA-256 3a0056ad777b0b513b9e0415747bea343c4d306201469b4d5307fef5deba0cd5 | Two washers and pencil tip appear in one still; one washer is partly out of focus. | STILL CANDIDATE / does not prove either washer's motion, boundary crossing, angled stop, or second-washer contrast. |

## Asset-record references

- SQ02-SH002: production/assets/EP02-SQ02-SH002_r01_asset_record.md (Notion-recorded commit 158527e5cac8ce374b03d7ed5e9a10dc73b17eb3).
- SQ02-SH003: production/assets/EP02-SQ02-SH003_r01_asset_record.md (Notion-recorded commit b48281fdcf619c97adbb247043dd6a95cf539cbd).
- SQ02-SH005: production/assets/EP02-SQ02-SH005_r01_asset_record.md (Notion-recorded commit 8cc69630b53cc8eb4c9845edc0f13a8d00e3959c).
- SQ03-SH005: production/assets/EP02-SQ03-SH005_r01_asset_record.md (Notion-recorded commit 28fe80056a1adde2f6a6915851ca2def6fc6c98c).
- SQ04-SH001 r03: production/assets/EP02-SQ04-SH001_r03_asset_record.md (Notion-recorded commit 9ed5d708cbc8a738ae4edf327129235b04bf2698).

These historical commit references and hashes were read from Notion. The corresponding asset-record files and media binaries were not independently re-fetched in this session, so no current GitHub file readback or binary hash revalidation is claimed for them.

## Continuity and rights holds

- EP01 approved master/reference frames remain unrecovered. Do not lock the annex corridor, latch shape, paper/fiber material, floor, lighting, color, lens, grain, or hand/glove as series-canonical.
- SQ02 latch and fiber candidates must match the same vestibule/entrance geometry and prop state; no added door layout or readable signage.
- SQ03 paper candidate's visible seam must not become the explanation for the boundary. Required movement remains: near-side paper moves, leading edge stops at the same inferred boundary, trailing portion retains slight motion.
- SQ04 r03 is still imagery only. Use the physical-action coverage plan for the five-shot washer test; do not mark the sequence complete from a two-washer still.
- Every candidate remains unapproved pending source recovery, visual continuity review, provenance/usage verification, and creator approval.

## Ledger interpretation

- Keep r01 unchanged as the original 61-ID coverage ledger.
- Use this delta as an additive record of later still candidates only.
- The historical 12 representative previews in r01 remain distinct from the newly logged still-plate previews.
- No additional shot ID is PASS or action-complete because of this delta.
- No media binary was added to GitHub by this note; no MP4 was generated or re-encoded in this session.
