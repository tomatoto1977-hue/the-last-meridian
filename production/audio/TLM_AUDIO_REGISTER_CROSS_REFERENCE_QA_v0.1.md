# TLM Audio Register Cross-Reference QA v0.1
Date: 2026-12-13 JST
Status: STATIC DATA QA PASS / NO MEDIA QA

## Inputs
- `production/audio/EP01_74SHOT_SOUND_CUE_CONFORM_MAP_v0.1.csv`
- `production/audio/EP02_61SHOT_SOUND_CUE_CONFORM_MAP_v0.1.csv`
- `production/audio/EP03_61SHOT_SOUND_CUE_CONFORM_MAP_v0.1.csv`
- `production/audio/TLM_MASTER_MUSIC_SFX_ASSET_REGISTER_v0.1.csv`

## Results
| Episode | Shot rows | Unique shot IDs | Unique cue references | Unresolved cue references |
|---|---:|---:|---:|---:|
| EP01 | 74 | 74 | 25 | 0 |
| EP02 | 61 | 61 | 24 | 0 |
| EP03 | 61 | 61 | 24 | 0 |
| Total | 196 | 196 | 73 episode-scoped references | 0 |

- Master register: 101 data rows / 101 unique asset IDs (36 music, 65 SFX).
- All 73 distinct episode-scoped cue references found in the three shot maps resolve to an asset ID in the master register.
- Every master register row remains `NOT_SOURCED`; rights state remains `HOLD_NOT_ASSESSED`; human review remains `NOT_REVIEWED`; picture conform remains `NOT_CONFORMED`.
- No source cue IDs were invented or remapped across episodes; the same MUS/SFX ordinal in different episodes is kept distinct by episode prefix.

## Method and limitations
- Downloaded the four CSVs from the active GitHub branch, parsed quoted CSV fields, counted data rows and unique IDs, extracted MUS/SFX references from all shot-map fields, and compared them against the master register's asset_id column.
- This is static data-integrity QA only. It does not validate audio files, licensing, sound quality, final picture sync, measured cue timing, loudness, true peak, MP4 playback, or creator approval.
- No GitHub Actions or CI workflow was run. No media binaries were created or uploaded.

## Next acceptance gates
1. Receive/recover actual audio and picture assets from user-controlled storage.
2. Verify each file's source, exact rights, size, duration, SHA-256, decode, and human listening.
3. Conform each cue to approved picture and approved narration/dialogue stems using measured timecodes.
4. Mix/master and run full iPhone playback QA before human release approval.
