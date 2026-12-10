# EP02–EP03 Japanese Subtitle Layout Preflight
Version: 0.1.0 | Date: 2026-12-10 JST
Status: LAYOUT SUGGESTIONS ONLY / NOT TIMED / NOT LOCKED

## Purpose
Prepare practical Japanese line-break candidates for the longest dialogue lines before the approved narration and dialogue audio exists. This file does not create timecodes, alter source translation text, or authorize a subtitle master.

## Source revisions
- EP02 screenplay: `docs/EPISODES/EP02_SCREENPLAY_v0.1.md`, SHA-1 `ba6e3af2699c74e681f1b08376bf44b6e9920b75`.
- EP02 Japanese draft: `production/subtitles/EP02_ja_translation_v0.1.md`, read from feature branch on 2026-12-10.
- EP03 screenplay: `docs/EPISODES/EP03_SCREENPLAY_v0.1.md`, SHA-1 `9fc180dcdfc847c7cf000e50cfce16ea364d0a3`.
- EP03 Japanese draft: `production/subtitles/EP03_ja_translation_v0.1.md`, blob SHA `e145f082f089806df2ebfde89ef5cce8351712bd`.

## Candidate line breaks
The line breaks below preserve the current translation wording. They are visual layout suggestions only; the editor must validate actual font, safe area, reading speed, and dialogue timing on iPhone.

### EP02 — THE GIRL OUTSIDE TIME
| ID | Current text | Candidate display |
|---|---|---|
| DLG-EP02-019 | ここから出してあげられる。安全な場所を一緒に探そう。 | ここから出してあげられる。\n安全な場所を一緒に探そう。 |
| DLG-EP02-029 | 未登録の人物を検知。確認のため、位置情報を送信してください。 | 未登録の人物を検知。\n確認のため、位置情報を送信してください。 |
| DLG-EP02-032 | そうかもしれない。でも、私が手を貸したからじゃない。 | そうかもしれない。\nでも、私が手を貸したからじゃない。 |
| DLG-EP02-038 | 彼らが思い出す前に、あなたが覚えていなければ。 | 彼らが思い出す前に、\nあなたが覚えていなければ。 |

### EP03 — SEVEN CITIES
| ID | Current text | Candidate display |
|---|---|---|
| DLG-EP03-001 | 二つのシステム。共有インデックスなし。共通の保守記録もない。 | 二つのシステム。共有インデックスなし。\n共通の保守記録もない。 |
| DLG-EP03-008 | 今のインデックスが存在を知っているはずのないほど古い。 | 今のインデックスが存在を知っているはずのない\nほど古い。 |
| DLG-EP03-025 | それなら、どうして同じことを覚えているの？ | それなら、どうして\n同じことを覚えているの？ |
| DLG-EP03-031 | 比較図よ。七つの記録。同じ印が繰り返されている。中心は確認できていない。 | 比較図よ。七つの記録。同じ印が\n繰り返されている。中心は確認できていない。 |
| DLG-EP03-035 | 修正のため、比較データ一式が必要です。 | 修正のため、比較データ一式が\n必要です。 |

## iPhone review checklist
- Check that no line touches the left/right safe margins or overlaps important imagery.
- Check the actual font weight and contrast against both bright and dark shots.
- Check each cue at normal playback speed; do not infer cue duration from the script.
- Keep speaker attribution out of the subtitle unless the approved editorial style requires it.
- Do not break a phrase at a point that changes emphasis or ambiguity.
- Check reading speed against the actual spoken delivery, especially the long system prompt and Aria's explanatory line.
- Confirm the subtitle remains readable at iPhone portrait preview size and landscape playback.

## Explicitly not done
- No SRT timecodes created or modified.
- No subtitle track synchronized to audio.
- No approved audio exists in this pass.
- No final typography, font, size, outline, safe-area, or reading-speed standard is locked.
- No creator proofread or release approval is implied.

## Next gate
After screenplay lock and JP Narrator Studio-approved audio are available, import the actual audio, time each narration/dialogue cue, apply these break candidates where they fit, then perform full-length iPhone playback and subtitle-sync QA.
