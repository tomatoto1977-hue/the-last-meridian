# THE LAST MERIDIAN

An original cinematic science-fiction mystery series set in 2189.

**Status:** Pre-production and pilot remediation in progress. A 30-episode first-chapter outline exists; EP01 has a prior local animatic and a short technical narration/subtitle test. The screenplay in this repository is a new development draft, not a locked production script.

## Project
A connected original mystery about The Silence: fragments of time disappear from the memories and records of seven megasettlements. Records navigator Aria Voss discovers footage of herself in a minute that supposedly never happened.

- Format: 30-episode first chapter outline
- Target: approximately 17 minutes per episode (15–18 minute range)
- Narration/dialogue: English; subtitles: Japanese
- Visual target: 16:9, 1080p where practical (720p fallback), 30 fps
- Workflow: iPhone-first, free-first, no additional paid APIs, subscriptions, or credits

## Current production truth
A prior local EP01 animatic was recorded as approximately 18:02, and a later local version received provisional ambience level adjustment. A separate 22-second narration/subtitle technical sample also exists. These local files are not committed in this repository. The eSpeak narration in the short sample was rejected for its mechanical sound and must not be used in the final film. Elliot HD was withdrawn by creator direction on 2026-12-15 and must not be reintroduced. Heart (ARIA) and Emma (external narrator) short audition performances were accepted on 2026-12-28; however, Kokoro individual voice-asset provenance/commercial rights and exact runtime revision remain unresolved, so production recording is on HOLD.

The existing animatic has unresolved QA findings: malformed generated timecode text, illegible location labels, two long low/silent spans whose intent is unknown, character continuity gaps, and incomplete subtitle/audio review. See [EP01 QA Remediation Register](docs/EP01_QA_REMEDIATION.md).

The visual foundation is AI-generated stills with deliberate editorial camera motion and sound design; this must not be misrepresented as continuous AI-generated animation.

## Start here
- [Series Bible](docs/SERIES_BIBLE.md)
- [World Bible](docs/WORLD_BIBLE.md)
- [Character Bible](docs/CHARACTER_BIBLE.md)
- [Continuity Rules](docs/CONTINUITY_RULES.md)
- [EP01 outline](docs/EPISODES/EP01_THE_MISSING_MINUTE.md)
- [EP01 screenplay development draft](docs/EPISODES/EP01_SCREENPLAY_v0.2.md)
- [EP01 QA remediation register](docs/EP01_QA_REMEDIATION.md)
- [EP01 music and sound design cue sheet](production/audio/EP01_MUSIC_SFX_CUE_SHEET_v0.1.md)
- [EP01 iPhone remediation edit card](production/edit-cards/EP01_iPhone_remediation_card_v0.1.md)
- [EP02-SQ04 washer insert asset record](production/assets/EP02-SQ04-SH001_r01_asset_record.md)
- [EP02-SQ04 iPhone edit card](production/edit-cards/EP02-SQ04-SH001_iPhone_edit_card_v0.1.md)
- [Historical Elliot HD narration script — WITHDRAWN; audit only](production/narration/EP01_Elliot_HD_recording_script_v0.2.md)
- [Japanese subtitle translation draft](production/subtitles/EP01_ja_translation_v0.2.md)
- [Production pipeline](docs/PRODUCTION_PIPELINE.md)
- [Audio asset intake](production/audio-manifests/README.md)
- [Audio validator](src/audio_asset.py)

## Validate an audio asset locally
Python 3.10+; standard library only:
`python -m unittest discover -s tests -v`
`python src/audio_asset.py path/to/manifest.json path/to/audio.wav`

MP3 duration must be independently measured and entered; the validator does not guess it. Validation proves file integrity only, not voice quality, rights, or human approval.

## Rights and publication
Public visibility is not a blanket license to reuse story assets. No license is granted by this repository at this stage. Rights-unclear audio, music, images, and video remain on HOLD. Human review and explicit approval are required before releasing any finished film.
