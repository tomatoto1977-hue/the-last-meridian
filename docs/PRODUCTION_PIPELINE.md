# Production Pipeline and Acceptance Gates
Version: 0.1.0 | Status: implementation plan

## Operating constraints
- Primary operator device: iPhone.
- Additional spend: JPY 0. No paid API, plan upgrade, subscription, or credit purchase.
- No automated login, credential storage, automatic posting, or deployment.
- Public repository contains only material cleared for public disclosure.
- Human approval is mandatory before any finished film is published.

## Stage gates
| Gate | Inputs | Required output | Exit condition |
|---|---|---|---|
| P0 Canon | series/world/character bible | approved canon snapshot | creator confirms unresolved decisions |
| P1 Script | episode outline | complete screenplay + narration/dialogue separation | story, runtime estimate, line IDs reviewed |
| P2 Previz | script + reference designs | storyboard and shotlist | continuity pass |
| P3 Assets | approved prompts and rights policy | stills/video/SFX/music with provenance | no missing/unknown rights |
| P4 Voice | locked narration script | audio files + manifest | integrity checks and human listening approval |
| P5 Edit | assets, approved audio, captions | sequence exports | sequence playback checks |
| P6 Master | all sequences | 15–18 min MP4 | technical QA and full playback |
| P7 Release | master + evidence | release candidate | creator's explicit final approval |

## Asset states
DRAFT, PENDING_REVIEW, APPROVED, HOLD, REJECTED. A state transition to APPROVED requires evidence. Unknown rights, unreviewed voice, and unverified source assets stay HOLD.

## Minimum QA record
For every release candidate record exact filename, byte size, SHA-256, duration, dimensions, frame rate, codec; script/narration/subtitle/shotlist revisions; source/license/attribution for every external asset; audio integrity and human listening result; subtitle sync and safe-area check; continuity and story review; first/middle/last frame and full playback evidence; iPhone model/iOS/editor version and export settings; reviewer, review date, defects, remediation, and final decision.

## Stop conditions
Stop the affected stage if rights are unclear, a paid gate appears, file integrity fails, a key character reference is inconsistent, or the iPhone cannot export/play the pilot reliably. Do not hide a failed gate by marking it not applicable.
