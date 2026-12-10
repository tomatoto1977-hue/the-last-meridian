# THE LAST MERIDIAN — Production Checkpoint Template

Copy this file for every sequence, asset batch, audio batch, edit revision, or export checkpoint. Never overwrite a previous checkpoint.

## Identity
- Project: THE LAST MERIDIAN
- Episode: EP__
- Sequence / batch: SQ__ / BATCH__
- Deliverable:
- Revision: r__
- Checkpoint date/time (JST):
- Status: DRAFT / HOLD / REVIEW / APPROVED / SUPERSEDED
- Parent checkpoint:
- Source branch / commit:

## Inputs and provenance
| Role | File / Notion / GitHub path | Revision or blob SHA | Rights / provenance |
|---|---|---|---|
| Script | | | |
| Shotlist / edit plan | | | |
| Image / video source | | | |
| Audio source | | | |
| Subtitle source | | | |

## Output inventory
| Filename | Bytes | SHA-256 | Duration | Dimensions | FPS | Video codec | Audio codec / streams |
|---|---:|---|---:|---|---:|---|---|
| | | | | | | | |

## QA evidence
- [ ] File exists at source location
- [ ] SHA-256 calculated
- [ ] ffprobe / metadata readback passed
- [ ] Full decode passed
- [ ] Representative frames inspected
- [ ] Audio listened to / waveform or loudness checked (or N/A with reason)
- [ ] Subtitle timing and legibility checked (or NOT_RUN)
- [ ] Continuity / canon review completed
- [ ] Rights / credits recorded
- [ ] Saved artifact re-downloaded or re-opened from destination
- [ ] Re-read manifest matches saved file hash

## Results
- PASS:
- FAIL:
- HOLD:
- NOT_RUN:
- Known defects:
- Required fixes before next checkpoint:

## Durable storage
- GitHub record URL:
- Notion record URL:
- Binary archive location:
- iPhone Files / iCloud Drive path (if user saved it):
- Readback verification date/time:
- Readback result:

## Approval boundary
- Creator approval needed:
- Creator approval received:
- Publication approval: NOT GRANTED unless explicitly recorded.

## Rules
1. Preserve every prior revision; no destructive overwrite.
2. A text index is not a binary backup. Record binary location and hash separately.
3. A generated preview/animatic is never called a full episode or final master.
4. Unknown or untested checks remain HOLD / NOT_RUN, never PASS.
5. Do not advance to the next dependent production step until the checkpoint has been saved and read back.
6. No paid actions, credential use, GitHub Actions, merge, deploy, or publication without explicit approval.
