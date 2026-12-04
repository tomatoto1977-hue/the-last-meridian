# THE LAST MERIDIAN

An original cinematic science-fiction mystery series set in 2189.

**Status:** Pre-production foundation in progress. Series premise and Chapter One outline are documented; full episode scripts, approved character references, audio assets, finished video, and device QA are not yet complete.

## Project
A connected original mystery about The Silence: fragments of time disappear from the memories and records of seven megasettlements. Records navigator Aria Voss discovers footage of herself in a minute that supposedly never happened.

- Format: 30-episode first chapter outline
- Target: approximately 17 minutes per episode (15–18 minute range)
- Narration/dialogue: English; subtitles: Japanese
- Visual target: 16:9, 1080p where practical (720p fallback), 30 fps
- Workflow: iPhone-first, free-first, no additional paid APIs, subscriptions, or credits

## Current production truth
This repository currently contains planning documents and an initial local audio-manifest validator. It does **not** contain a finished screenplay, generated Elliot HD narration, completed episode, or verified iPhone export. The visual foundation is AI-generated stills with editorial camera motion and sound design; this must not be misrepresented as continuous AI-generated animation.

## Start here
- [Series Bible](docs/SERIES_BIBLE.md)
- [World Bible](docs/WORLD_BIBLE.md)
- [Character Bible](docs/CHARACTER_BIBLE.md)
- [Continuity Rules](docs/CONTINUITY_RULES.md)
- [EP01 — The Missing Minute](docs/EPISODES/EP01_THE_MISSING_MINUTE.md)
- [Audio asset intake](production/audio-manifests/README.md)
- [Audio validator](src/audio_asset.py)

## Validate an audio asset locally
Python 3.10+; standard library only:
`python -m unittest discover -s tests -v`
`python src/audio_asset.py path/to/manifest.json path/to/audio.wav`

MP3 duration must be independently measured and entered; the validator does not guess it. Validation proves file integrity only, not voice quality, rights, or human approval.

## Rights and publication
Public visibility is not a blanket license to reuse story assets. No license is granted by this repository at this stage. Rights-unclear audio, music, images, and video remain on HOLD. Human review and explicit approval are required before releasing any finished film.
