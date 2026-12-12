# EP01 SQ01 — Screenplay-to-shot coverage check v0.1

Date: 2026-12-12 JST
Branch: feat/ep01-production-foundation
Status: TEXTUAL COVERAGE CHECK COMPLETE / VISUAL PLAYBACK NOT VERIFIED / CREATOR REVIEW OPEN

## Sources read
- `docs/EPISODES/EP01_SCREENPLAY_v0.2.md` (blob `3e03b860b5bb6311389b9af26fe34fad231f30f2`), SQ01 THE GAP, target 00:00–01:15.
- `production/EP01/EP01_74SHOT_COVERAGE_REVIEW_TRACKER_v0.5.csv` (blob `76708e460b8c07abbb34d8e5e03074285b47e9ee`), 74 shot rows.
- `production/EP01/EP01_12SEQ_STORYBOARD_ANIMATIC_v0.7_QA.md` (blob `49b06786d494d85ca9005460b4a241f78335f649`).
- `production/EP01/EP01_12SEQ_STORYBOARD_ANIMATIC_v0.7.md` (blob `b0da1150b2fef5845af883c0e7d07cd7f2eb3e1a`).

## SQ01 mapping

| Shot | Screenplay action | Tracker coverage | Textual result |
|---|---|---|---|
| SH001 | Public clock wall; seven synchronized displays; people crossing concourse | Establishes seven displays and crowd before missing minute | MATCH |
| SH002 | Second hands approach top of dial | Approach of second hands across synchronized displays | MATCH |
| SH003 | Sound disappears; crowd continues without reacting | Sound vacuum; crowd continues without reaction | MATCH |
| SH004 | Displays one minute later; transit display shows unrecorded departure; child's case is elsewhere | Clock wall later; transit display and child's case position expose discontinuity | MATCH |
| SH005 | Hold on clock face; minute hand trembles then settles | Close insert of trembling minute hand settling | MATCH |
| SH006 | Public information screen flickers, self-corrects, leaves no visible error; cut to black/reversed tick | Information-screen self-correction; v0.7 replaces earlier clock-only visual | MATCH — v0.7 correction already recorded |

## Findings
1. The current 74-row tracker contains the complete six-beat SQ01 mapping above. No additional SQ01 shot is required by the screenplay's listed IDs EP01-SQ01-SH001–SH006.
2. The opening crowd is required in SH001 and must remain present/unreactive in SH003. It must not be replaced by an empty concourse in these beats.
3. The transit-worker departure signal belongs to the opening concourse action; it is not the SH006 action. SH006 is the public-information-screen correction. The v0.7 record correctly supersedes the earlier mistaken SH006 train/clock interpretation.
4. The v0.7 QA record says only SH006 was replaced and the 74-shot timing/17:00 duration preserved. This supports the textual correction but does not prove the other five visuals are correctly depicted in the absent binary.

## Verification boundary
- Textual screenplay-to-tracker mapping: 6/6 MATCH.
- Tracker row count: 74.
- Visual inspection of all six SQ01 panels and moving-picture playback: NOT VERIFIED in this checkpoint because the v0.7 MP4/ZIP binaries were not present in the inspected GitHub tree or current file set.
- Crowd continuity, seven clock readability, child's case displacement, transit display, and reversed tick still require visual/audio review against the actual master.
- All shots remain DRAFT / creator review required. This is not picture lock or release approval.

## Next action
Recover the exact v0.7 MP4/Review ZIP from an existing durable source, verify SHA-256 and full decode, then inspect SQ01 at shot boundaries. If binaries remain unavailable, retain this textual conform result and do not fabricate visual PASS. Continue the same source-led coverage review through SQ02–SQ12 without changing approved existing shots or canon.
