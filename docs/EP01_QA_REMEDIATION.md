# EP01 Existing Animatic — QA Remediation Register
Version: 0.1.0 | Source: existing Notion production log, entries dated 2026-12-04 JST
Status: open defects; do not treat the animatic as a finished film.

## Existing local artifacts recorded
- `the_last_meridian_ep01_quality_edit_v1.mp4`: 18:02 animatic; ffprobe and full decode reported successful; representative black-frame scan completed.
- `the_last_meridian_ep01_quality_edit_v2_audiolevel.mp4`: v1 picture stream copied; provisional ambience audio loudness adjusted. Integrated loudness measured -28.9 LUFS after adjustment (prior -44.3 LUFS). This is a temporary ambience track, not final dialogue/music/mix.
- `the_last_meridian_ep01_narration_sample_20s.mp4`: 22-second technical narration/subtitle test, not the full episode.
- `the_last_meridian_ep01_narration_sample_en.wav`: temporary eSpeak-generated English sample; creator rejected the mechanical voice. Do not use in final cut.
- These files are local artifacts referenced by the production log. They have not been verified as present in this repository and are not redistributed here.

## Defect register
| ID | Finding | Evidence/status | Required action | Gate |
|---|---|---|---|---|
| Q-001 | On-screen timecode includes `00:00:60 GAP DETECTED` | Observed in v2 review | Replace generated text with controlled, proofread overlay; establish time notation | P2/P5 |
| Q-002 | City/station labels contain illegible mixed text | Observed in representative frames | Remove generated lettering; composite exact approved labels separately. Keep names TBD until canon approval | P2/P5 |
| Q-003 | Low-level/silent span around 787.96–830.41 sec (~42.45 sec) | Detected by audio scan; intent unknown | Inspect sequence; classify as intentional Silence event or missing ambience; add edit note | P5 |
| Q-004 | Near-silent span around 871.55 sec to end (~210.46 sec) | Detected by audio scan; intent unknown | Inspect full tail; restore intended sound or explicitly design sustained silence and confirm narrative intent | P5 |
| Q-005 | Character face/costume continuity not complete | Not approved | Build approved reference sheets and compare every recurring shot | P2/P5 |
| Q-006 | Full subtitle proofreading and timing incomplete | Not complete | Use locked script and approved audio; proofread all Japanese lines and sync on iPhone | P5 |
| Q-007 | Natural human narration not approved | eSpeak sample rejected; Elliot HD is selected candidate, audio not received | Record a new sample through free Speechma browser only after current terms check; obtain human listening approval | P4 |
| Q-008 | Final music, dialogue and designed SFX absent/incomplete | v2 only has provisional ambience track | Add only rights-cleared audio; mix against narration and dialogue | P5 |
| Q-009 | iPhone playback/seek/sync unverified | Not tested | Play full candidate on iPhone, inspect beginning/middle/end and seek points | P6 |
| Q-010 | Asset provenance and license verification incomplete | Not complete | Record source, license, attribution and review state for every asset; unknown rights = HOLD | P3/P7 |

## Audio interpretation rules
- -28.9 LUFS is a measured interim ambience result only. It is not a final loudness target or approval.
- A low-level interval is not automatically a defect: The Silence uses deliberate absence of sound. It must, however, be a documented editorial decision with a clear beginning/end and picture support.
- The 42.45-second and 210.46-second spans remain unclassified until sequence-level listening review.
- Never fill every silence with music merely to satisfy a meter.

## Remediation order
1. Resolve Q-001/Q-002 in the picture master: replace generated UI text with clean graphics.
2. Map Q-003/Q-004 to exact sequence/shot IDs and decide intentional silence versus missing audio.
3. Approve character reference sheets and repair continuity.
4. Record and approve Elliot HD narration; then time subtitles from actual audio.
5. Complete dialogue, ambience, music, and SFX with provenance.
6. Run full technical checks and iPhone playback on a new candidate export.
7. Obtain creator's explicit release approval.

## Evidence policy
Every resolved item must link to an updated export, measured technical evidence, and reviewer/date. A document edit alone does not close a media defect.
