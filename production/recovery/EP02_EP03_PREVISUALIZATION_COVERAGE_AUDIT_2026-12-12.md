# THE LAST MERIDIAN — EP02/EP03 Previsualization Coverage Audit

Date: 2026-12-12 JST
Branch: `feat/ep01-production-foundation`
Status: COVERAGE AUDIT / NOT A FINAL CUT / NOT A RELEASE APPROVAL

## Authority and scope
- Canon/story authority: `docs/SERIES_BIBLE.md`, `docs/EPISODES/EP02_SCREENPLAY_v0.1.md`, `production/edit-plans/EP02_picture_edit_blueprint_v0.1.md`, and `production/shotlists/EP02_EP03_previs_shotlist_v0.1.md`.
- This audit counts only the 7 EP02 and 7 EP03 shot prompts explicitly present in the v0.1 previs shotlist. It does not claim to be the full 61-shot EP02 edit/continuity sheet.
- The 17:00 EP02 duration remains a screenplay target, not an assembled or measured runtime.

## EP02 prompt coverage

| Shot | Purpose | Current verified state | Next gate |
|---|---|---|---|
| EP02-SQ01-SH001 | Unlisted annex exterior | No approved/generated plate located in current GitHub branches | Generate exterior candidate without signage/city identity; compare with canon |
| EP02-SQ02-SH001 | Fresh trace at sealed door | No approved/generated plate located in current GitHub branches | Generate latch/condensation insert; keep vestibule adjacent to corridor |
| EP02-SQ03-SH001 | Silence boundary corridor | Multiple still candidates exist: original r01 plus alternate r02; none approved | Recover EP01 master, compare architecture/light/color; revise subtle dust boundary |
| EP02-SQ04-SH001 | Washer/pencil test | r01 original plus alternate macro r02 and two-washer macro r03; none approved | Compare floor/light continuity to SQ03/EP01; storyboard boundary behavior separately |
| EP02-SQ05-SH001 | Distant moving silhouette | No approved/generated shot located in current GitHub branches | Generate silhouette-only plate; avoid face, age, body-size, or costume definition |
| EP02-SQ06-SH001 | Incomplete wrist gesture | No approved/generated shot located in current GitHub branches | Generate cropped hands-only matched composition; do not complete/decode gesture |
| EP02-SQ12-SH001 | Clock anomaly ending | No approved/generated shot located in current GitHub branches | Generate clock insert only after corridor design continuity; add all clock text/UI in edit |

## EP03 prompt coverage

| Shot | Purpose | Current verified state | Next gate |
|---|---|---|---|
| EP03-SQ01-SH001 | Repeated trace on two records | No approved/generated plate located in current GitHub branches | Generate anonymous records with intentionally blurred placeholder only |
| EP03-SQ02-SH001 | Seven-card comparison desk | No approved/generated plate located in current GitHub branches | Generate blank evidence cards/overlays; no names, maps, coordinates |
| EP03-SQ03-SH001 | First independent record match | No approved/generated plate located in current GitHub branches | Generate archival close-up with blurred placeholder only |
| EP03-SQ05-SH001 | Record correction | No approved/generated plate located in current GitHub branches | Generate blank display/paper copy; UI added in edit |
| EP03-SQ08-SH001 | Orientation comparison | No approved/generated plate located in current GitHub branches | Generate abstract comparison panels; rotation is not canon |
| EP03-SQ09-SH001 | Seven-source convergence | No approved/generated plate located in current GitHub branches | Generate seven anonymous record pools; no settlement identities |
| EP03-SQ12-SH001 | Missing-center hook | No approved/generated plate located in current GitHub branches | Generate seven outer cards and blank center; never label it an eighth city |

## Binary recovery cross-check
- Audited the recursive Git trees for all currently listed branches:
  - `feat/ep01-production-foundation`: 173 entries, 0 media-extension matches.
  - `main`: 1 entry, 0 media-extension matches.
  - `audit/ep02-sq03-sq04-legacy-preview-20261211`: 5 entries, 0 media-extension matches.
- Checked the repository Releases endpoint: no releases returned.
- GitHub code search on the default branch for `.mp4`, EP01 quality edit, EP02 v0.6 animatic, media recovery ZIP, and narration audio returned no matches. Code search is default-branch scoped; recursive branch tree scan above is the stronger branch-level check.
- These results confirm no media binaries or GitHub release assets were found in the repository's three current branches or Releases. They do not prove that no copies exist in private cloud storage, device Files, prior chat attachments, or external workspaces.

## Current verified blockers
1. EP01 `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4` remains unrecovered; no fresh hash/probe/decode/playback possible.
2. EP02 v0.6 silent structural animatic and v0.5 ZIP remain historical records only; their media bytes are not present in these GitHub branches.
3. Approved EP01 visual reference frames are unavailable for matching corridor, props, light, and color.
4. JP Narrator Studio approved stems are not yet verified in this production workspace; do not substitute unapproved narration.
5. No full EP02 picture edit, sound mix, subtitle conform, or full-length iPhone QA has been completed.

## Acceptance policy
- Generated stills remain candidates until creator approval, visual continuity review, provenance/terms review, and iPhone transition playback.
- A still is not a motion shot; do not claim action is animated when it is only depicted in one frame.
- Add titles, timecodes, interface text, and symbols only as proofread editor overlays.
- Keep voice, music, and SFX separate. Preserve intentional Silence.
- Do not merge, deploy, run Actions, pay for generation, or publish without explicit approval.

## Current release state
- EP01: NOT COMPLETE / NOT RELEASE-READY.
- EP02: NOT COMPLETE / NOT RELEASE-READY.
- EP03: PREVIS ONLY / NOT RELEASE-READY.
- Series: NOT COMPLETE / NOT RELEASE-READY.
