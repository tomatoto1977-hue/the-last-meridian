# THE LAST MERIDIAN — Project completion checkpoint
Date: 2026-12-12 JST
Status: PRODUCTION IN PROGRESS / NOT RELEASE-READY
Repository: tomatoto1977-hue/the-last-meridian
Active working branch readback: feat/ep01-production-foundation
Last verified branch HEAD before this checkpoint refresh: a6f4c6ec010f183bcb37cbd9bb62c91986ea2c8c
Main HEAD readback: 7f65f5e57135bf8f30f40ab1efe90e4897eef3e8

## Scope and preservation
This checkpoint reconciles the current GitHub branch, the existing Notion production packet, and prior QA records. It does not replace any screenplay, storyboard, edit card, media revision, or historical QA report. Existing revisions remain preserved. No binary media is promoted to approved status by this document.

## Source-of-truth reconciliation
- Last verified feature-branch source before this checkpoint refresh is 0d73f64d3ac977b8f81f3426ce98548e4cf962cf. It includes EP03's 61-shot breakdown/asset map and Japanese subtitle translation cue sheets/notes for EP01, EP02, and EP03.
- The Notion AI development log records a later EP01 v0.6/v0.7 reconciliation commit 5a2b3899810555adb07aa42ce87aab2331abc2bb. That SHA is not the current branch HEAD. Its ancestry/membership in the current branch was not established in this checkpoint. Do not assume its records are present in the current branch without reapplying or independently reading them.
- Prior recursive-tree scan at the earlier audited HEAD 0947d7b found 197 entries, 176 blobs, and zero MP4/MOV/M4V/WAV/MP3/M4A/PNG/JPG/JPEG/WEBP/ZIP files. The later additions in this checkpoint are text-only; no new media binaries were added.
- The repository main branch currently contains only README.md (1 tree entry). The audit branch contains QA documentation only. No release artifact is present in the repository branches inspected.
- This is a repository-scope finding only. A separate current-conversation attachment search returned zero files, and exact-name Library searches returned no TLM media (only unrelated Research Hub documents). This still does not prove that user iPhone Files/iCloud Drive or external storage contain no media.

## EP01 — THE MISSING MINUTE
- Current inventory is EP01_74SHOT_COVERAGE_REVIEW_TRACKER_v0.5.csv: 74 unique shot IDs across 12 sequences. All 74 are DRAFT; 55 panel markers require review and 19 await creator approval.
- Tracker YES markers are not evidence that the corresponding image files are in the current repository. The current branch has no image/video binaries.
- Prior Notion/QA record states a creator-supplied EP01 v0.6 independent-QA package (1,212,086 bytes; SHA-256 2bdbb599907f99f6527c725e9e578d578b628eee756ca2eaa439787aa6e52ad6) contained a report/contact sheet/sampled JPGs, but not the source MP4. Prior session notes say 15 reference frames were extracted. This is a carried-forward prior-session result, not a fresh binary read in this checkpoint.
- Existing v0.7 storyboard QA record reports a 17:00, 1280x720, H.264, 12fps silent animatic, full decode PASS, and reported MP4 SHA-256 1d59d64e28969d53d4e451b99ab6fe01cdab3d52a2c615257b67e99ec9f59bca. The MP4 itself is absent from the current Git tree and was not independently decoded here.
- The v0.6 SH006 clock-close-up issue is historical. The v0.7 record says only SH006 (62.5–75.0s) was replaced by the public information-screen close-up. Do not regenerate SH006 from stale v0.6 evidence; verify the actual v0.7 binary when recovered.
- The best-known later EP01 quality-edit history is v2 audio-level, approximately 18:02, but that binary is also unrecovered. It is not a finished feature film or release master.
- Existing Japanese translation draft `production/EP01/EP01_JAPANESE_SUBTITLE_TRANSLATION_v0.1.md` was structured into `production/EP01/EP01_JA_SUBTITLE_TRANSLATION_CUE_SHEET_v0.1.csv` (52 rows: 30 narration, 8 Aria dialogue, 3 UNKNOWN VOICE dialogue, 11 non-spoken on-screen text entries). The CSV was read back and checked against the source translation: 52/52 English/Japanese pairs match, IDs unique, Japanese fields populated, timecodes blank. It remains unsynced and unapproved.
- Next: recover v0.7 or the latest approved source binary; independently hash/probe/decode/listen; complete the 74-shot screenplay-to-picture review against v0.5 tracker; verify provenance/rights and creator acceptance. Keep EP01 NOT COMPLETE until the master and acceptance evidence are retrievable.

## EP02 — THE GIRL OUTSIDE TIME
- Canon priority in the 2026-12-11 Notion packet: sealed records annex and stopped-time zone; Aria and Nova only; no train, no Elian, no invented city setting. The packet contains earlier contradictory draft material; its explicit later correction and the current GitHub screenplay/blueprint govern. Do not reuse the superseded train/Elian proposal.
- Current GitHub screenplay is docs/EPISODES/EP02_SCREENPLAY_v0.1.md (development draft, not locked). Current picture edit blueprint is production/edit-plans/EP02_picture_edit_blueprint_v0.1.md (plan, not a cut).
- 61 editorial IDs are defined. The r03 coverage QA documents a 62-second silent reel with one representative preview per sequence, technical ffprobe/full-decode PASS in the prior production runtime. It is not 61 finished shots or a 17-minute episode.
- Historical recovery record v0.4 states that the user-provided snapshot ZIP restored 11 MP4s: the v0.6 structural master plus representative previews for SQ01, SQ02, and SQ05–SQ12. The report says all 11 matched the manifest and passed ffprobe/full decode. The source archive SHA field in that report is still `TODO_SOURCE_SHA`; do not treat the archive lineage as fully closed.
- Recovery record v0.5 documents a 30,178,328-byte ZIP (15 entries / 13 MP4s) containing the master, 10 available original previews, and two derivative excerpts cut from the master for SQ03/SQ04. ZIP SHA-256 is recorded as `b8ab99f55e5c035e0a6dcbd33fef44285545ee0602c95caf0b7e4cb72dd42d1d`. The two excerpts are derivatives, not recovered original standalone previews. The ZIP is documented as a local artifact, not a binary stored in GitHub.
- The newer r03 coverage QA reports a 62-second silent review reel with one candidate representative for each of SQ01–SQ12, H.264 1920x1080 24fps, 1,488 frames, SHA-256 `f1b64791c718d0673b9f68c433ede709d299bff1f66c5f97f3c01a1795320337`, ffprobe/full-decode PASS in the prior production runtime. SQ03 r02, SQ04 r02, SQ06 r03, and SQ12 r02 representatives replace earlier versions. This is a review reel, not 61-shot coverage or a measured 17-minute episode.
- The current 61-shot asset map still records only one representative candidate preview per sequence. 49/61 shot IDs have no individual MP4 preview verified. SQ03's paper-strip boundary behavior and SQ04's two-washer movement/outcome remain incomplete; the current representative plates are still-image pushes and do not demonstrate those physical actions.
- All previews are silent. Approved narration/dialogue, BGM/SFX, timed subtitles, final UI, measured 17-minute cut, iPhone full playback and creator sign-off remain open. The latest JP Narrator Studio strict assessment remains NO-GO for production use: real VOICEVOX connection/output, human audio listening, iPhone Safari acceptance, and durable restore have not been evidenced.
- New localization preparation added in this session: `production/subtitles/EP02_JA_SUBTITLE_TRANSLATION_CUE_SHEET_v0.1.csv` and `EP02_JA_SUBTITLE_TRANSLATION_NOTES_v0.1.md`. The CSV has 62 cues (24 narration + 38 dialogue), preserves source English, supplies Japanese draft candidates, and intentionally leaves timecodes blank. It is not SRT/VTT and is not creator-approved.
- Next: recover the actual media archives/masters from durable storage; reconcile the archive SHA and exact binary lineage; complete action coverage for the remaining 49 shot IDs and the SQ03/SQ04 physical tests; obtain approved audio stems; time the Japanese subtitles against final audio; then assemble and perform full iPhone QA. Do not treat sequence representatives as full shot coverage.

## EP03 — SEVEN CITIES
- Current known media record is production/animatics/EP03_opening_SQ01-SQ12_animatic_v0.9.md: 72-second, 1920x1080, 24fps silent still-plate previs. Its QA record reports SHA-256 34c363b5fe85f707aead056e61e2cf61f1c53502336532fbf72301abf2a999cc.
- New text-only production artifacts were added and read back on 2026-12-12:
  - production/shotlists/EP03_61_SHOT_BREAKDOWN_v0.1.md: 61 editorial shots across 12 sequences, 1,020-second / 17:00 planning allocation. This is a shot plan, not media coverage or a measured cut.
  - production/shotlists/EP03_61_SHOT_ASSET_MAP_r01.csv: 61 data rows; 12 historical six-second still-plate representatives (one per sequence) and 49 shots with no individual preview verified. All candidates remain unapproved.
- All 12 plates remain unapproved candidates. No full 17-minute edit, performance, sound, narration, subtitles, rights review, iPhone QA, or creator approval is evidenced.
- New localization preparation added in this session: `production/subtitles/EP03_JA_SUBTITLE_TRANSLATION_CUE_SHEET_v0.1.csv` and `EP03_JA_SUBTITLE_TRANSLATION_NOTES_v0.1.md`. The sheet contains 24 screenplay-native narration cues, 37 dialogue lines assigned editorial IDs, one unclassified final line, and two non-spoken text overlays (64 rows total). Timecodes remain blank; this is not SRT/VTT or approved localization. Source English was cross-checked against the screenplay with 0 missing/changed cues and 64 unique IDs.
- Next: recover EP01 master/pulse, compare and approve the series look, then reconcile/produce the 49 unverified EP03 shot assets without treating still-plate representatives as completed motion shots.

## Cross-episode completion gates
1. Retrieve the actual media binaries from user-controlled durable storage; repository indexes and old sandbox paths are not backups.
2. Verify every recovered file by exact filename, size, SHA-256, ffprobe, full decode, representative frame inspection and audio listening where applicable.
3. Reconcile story canon and visual continuity before promoting any still/shot; preserve rejected candidates and revision history.
4. Use only approved JP Narrator Studio stems when they are actually delivered and verified. Do not substitute unapproved voice output.
5. Build BGM/SFX around intentional silence; use rights-cleared free assets and record provenance.
6. Time Japanese subtitles against approved final audio, not draft cue sheets.
7. Export separate episode masters and run full iPhone playback/seek, audio, subtitle, black-frame/freeze, and final creator review.
8. Require explicit human approval before any public release. Publishing remains manual.

## Safety / execution record
- This checkpoint is a text-only GitHub record on the existing feature branch.
- No binary files were uploaded; no media generation, paid service, credential use, merge, deployment, GitHub Actions, automatic posting, or public release was performed.
- Notion write and Obsidian synchronization are not claimed by this file.


## 2026-12-13｜EP02・EP03 音響設計キュー作成

- 既存正本を照合：EP02/EP03 screenplay v0.1.0、各picture edit blueprint v0.1、各narration/dialogue cue sheet、EP01 music/SFX cue sheet v0.1。
- 新規作成：`production/audio/EP02_MUSIC_SFX_CUE_SHEET_v0.1.md`。12シーケンスの音楽キュー、25項目のSFX設計、音声分離・権利確認・iPhone試聴ゲートを記録。EP02の封鎖annex／停止領域、Aria/Novaのみという正史を維持。列車・Elian・未承認のNova音声を追加しない。
- 新規作成：`production/audio/EP03_MUSIC_SFX_CUE_SHEET_v0.1.md`。12シーケンスの音楽キュー、26項目のSFX設計、EP01 pulse再利用条件、欠落する第8拍の無音保持を記録。7都市の地理・名称・印の意味を音で確定しない。
- 両ファイルをGitHubから再取得。EP02 blob SHA `ebcf5c7c38b36202f0f344c10e567c9d00fbf616`、EP03 blob SHA `67a3a924f1c1865e4e0f98a1cca6de14a5a21447`。内容・ステータス・末尾の未実施ゲートを読戻し確認。
- これらは編集設計書であり、音源ではない。両話とも音楽0件・SFX0件の選定/承認、ナレーション/台詞の承認録音0件、最終ミックス/ラウドネス/MP4未作成。タイムコードは実測前のため未記入。
- 次のクリティカルパス：EP01/EP02の実メディア・EP01 pulseを回収し、実体のhash/probe/decode/視聴を再検証。JP Narrator Studioの承認済み音声を受け取り、実尺確定後に字幕同期。音響素材は権利確認後にのみ取り込む。
- 安全：既存feature branchへのテキスト2ファイル追加とcheckpoint更新のみ。main merge、deploy、GitHub Actions、課金、認証情報利用、自動投稿、公開なし。Obsidian同期は未確認。


## 2026-12-13｜EP01 74ショット音響コンフォーム表作成

- EP01現行74-shot tracker v0.5（74 unique IDs、12 sequences）と脚本v0.2.0、既存EP01 music/SFX cue sheet v0.1を基に、ショット単位の音響設計対応表を作成。
- 新規：`production/audio/EP01_74SHOT_SOUND_CUE_CONFORM_MAP_v0.1.csv`（74行、74 unique shot IDs）。各ショットに既存MUS-01〜12、SFX cue参照、画面上の同期トリガー、ミックス/正史ガード、DRAFT_NOT_CONFORMED状態を割当。
- 新規：`production/audio/EP01_74SHOT_SOUND_CUE_CONFORM_MAP_NOTES_v0.1.md`。生成方法、使用条件、保護すべき無音、UNKNOWN VOICE、未解読ジェスチャー、三短一長パルス、SQ12欠落音声と最終黒画面の扱いを記録。
- 機械検査：元tracker 74行→出力74行、shot ID重複0。GitHub再取得後もCSVヘッダー、先頭/末尾行、74データ行を確認。CSV blob SHA `d61b06d3f55889fbda8dbbfcc3bd441a8a107567`、notes blob SHA `8ae125443b645e0df49c510d33cc34cee6904b52`。
- 制約：この表はショット別の音響編集指示案で、実音源・実タイムコード・承認済み音声ではない。全74ショットはDRAFT_NOT_CONFORMED。音楽/SFX選定0、承認録音0確認、実映像・音源の回収、ミックス、ラウドネス/true peak、MP4、iPhone全編試聴は未実施。
- 次の実制作ゲート：EP01 picture/audio master・panel assetsを回収してhash/metadata/decode/playbackを検証し、JP Narrator Studioの承認済みstemを得てから本表を実カットにコンフォームする。
- 安全：既存feature branchにテキスト2ファイル追加とcheckpoint追記のみ。main merge、deploy、GitHub Actions、課金、認証情報利用、自動投稿、公開なし。Obsidian同期は未確認。


## 2026-12-13｜EP02・EP03 122ショット音響コンフォーム表作成

- EP02の現行61-shot asset map r01と61-shot editorial breakdown v0.1、EP02 sequence-level music/SFX cue sheet v0.1を照合。新規作成：
  - `production/audio/EP02_61SHOT_SOUND_CUE_CONFORM_MAP_v0.1.csv`（61行/61 unique IDs）
  - `production/audio/EP02_61SHOT_SOUND_CUE_CONFORM_MAP_NOTES_v0.1.md`
- EP03の現行61-shot asset map r01と61-shot editorial breakdown v0.1、EP03 sequence-level music/SFX cue sheet v0.1を照合。新規作成：
  - `production/audio/EP03_61SHOT_SOUND_CUE_CONFORM_MAP_v0.1.csv`（61行/61 unique IDs）
  - `production/audio/EP03_61SHOT_SOUND_CUE_CONFORM_MAP_NOTES_v0.1.md`
- 各行に既存sequence music/SFX cue、編集上の同期イベント、ショット固有のミックス/正史ガード、asset mapに記録されたpreview/coverage stateを保持。EP02のsealed annex/Aria・Novaのみ/7 clicks、EP03の7 settlements unnamed/obscured mark/blank center/EP01 pulse only if source-approvedを保護。
- GitHub readback検査：EP02 CSV 61行、blob SHA `b1768ac9112b5580aab8ddddaf6c61bebb6f7b0d`。EP03 CSV 61行、blob SHA `27b9837f611f233559099625d896a829c7fc6e03`。両notesも再取得し、内容一致を確認。
- 全話のshot-level cue map集計：EP01 74行 + EP02 61行 + EP03 61行 = 196行。いずれもDRAFT_NOT_CONFORMEDであり、音源・実映像・承認録音・測定タイムコードは未接続。候補previewは完成ショットとして扱わない。
- したがって実音源選定/権利確認/録音/ミックス/ラウドネス・true peak/17分本編MP4/全編iPhone QAは未実施。今回の成果は編集コンフォーム準備の具体化であり、映画完成ではない。
- 次のクリティカルパス：実映像/音声バイナリとパネルを回収し、provenance/hash/metadata/decode/playbackを検証。JP Narrator Studioの承認済みstemを接続後、各shot mapを実尺へコンフォーム。
- 安全：既存feature branchへのテキスト4ファイル追加とcheckpoint追記のみ。main merge、deploy、GitHub Actions、課金、認証情報利用、自動投稿、公開なし。


## 2026-12-13｜3話共通 Music / SFX Asset Register v0.1

- EP01/02/03の現行Music & SFX Cue Sheetを照合し、エピソード別IDを付けた共通音源受入台帳を追加。
- 新規：`production/audio/TLM_MASTER_MUSIC_SFX_ASSET_REGISTER_v0.1.csv`（101 unique rows：music 36、SFX 65）。cue ID、対象sequence/event、設計内容、entry/treatment、参照元cue sheet/blob SHA、asset/rights/review/conform statusと、provider/license/attribution/file metadata/hashの受入欄を保持。
- 新規：`production/audio/TLM_MASTER_MUSIC_SFX_ASSET_REGISTER_NOTES_v0.1.md`。権利確認、ファイル完全性、人間/iPhone試聴、実カットの測定タイムコードを承認ゲートとして定義。Unknown rights / provenance incomplete = HOLD。
- 機械検査：101行、asset_id重複0。内訳 EP01 12 MUS + 14 SFX、EP02 12 MUS + 25 SFX、EP03 12 MUS + 26 SFX。全行 NOT_SOURCED / HOLD_NOT_ASSESSED / NOT_REVIEWED / NOT_CONFORMED。空欄は未確認を表し、providerや権利を推測していない。
- 既存音声manifestも再照合：EP01 NAR-005〜010に限り、21,816 ms / 130,896 bytes / SHA-256 `e4a04bdc75ca9a776c828cb935bbf2c24297e1b1c81969236f2e3ae364af6005` の承認済みElliot HD narration segmentが記録されている。元MP3はpublic repo外。これは6行分の音声承認であり、配置・字幕同期・mix・完成版QAの承認ではない。NAR-001〜004はtest assetとして区別。
- cue sheet source blob SHA：EP01 `6d9dad9774f905c83b8fe55efc2d9ad993a5af00`、EP02 `ebcf5c7c38b36202f0f344c10e567c9d00fbf616`、EP03 `67a3a924f1c1865e4e0f98a1cca6de14a5a21447`。
- 未完了：音楽/SFX実音源の選定・権利確認・ファイル検証・creator review・実尺コンフォーム・mix・master loudness/true peak・MP4・全編iPhone QA。今回の成果は音源の受入と承認を管理するproduction ledgerであり、音源/完成映画ではない。
- 安全：既存feature branchへの新規テキスト2ファイルとcheckpoint追記のみ。main merge、deploy、GitHub Actions、課金、認証情報、自動投稿、公開なし。Obsidian同期は未確認。


## 2026-12-13｜3話音響台帳クロスリファレンス静的QA

- 3つのshot-level sound cue mapと共通101-row master asset registerをCSV再取得・解析して照合。
- EP01：74行/74 unique shot IDs/25 unique cue refs、未解決参照0。EP02：61/61/24、未解決0。EP03：61/61/24、未解決0。合計196 shot rows/196 unique IDs/73 episode-scoped cue references、未解決参照0。
- Master register：101 rows/101 unique asset IDs（36 MUS、65 SFX）。shot mapに記載された全73 cue refsがepisode-scoped asset IDへ解決することを確認。
- 静的QAレポート：`production/audio/TLM_AUDIO_REGISTER_CROSS_REFERENCE_QA_v0.1.md`。CSV quote parsing、行数、unique ID、cue-reference resolutionを検査。GitHub Actions/CIは実行していない。
- このPASSはデータ整合性のみ。音源・権利・実タイムコード・音質・final picture sync・loudness/true peak・MP4・iPhone playback・creator approvalは未検証。全101 asset rowはNOT_SOURCED / HOLD_NOT_ASSESSED / NOT_REVIEWED / NOT_CONFORMEDを維持。


## 2026-12-13｜EP02 iPhone Assembly Execution Pack v0.4

- ユーザー提供の3資料（Master Recovery Index v0.2.2、EP02 Assembly Runbook v0.3、EP02 Media Recovery v0.4）を読み込み、現行GitHub正本と照合。EP02の正史は封鎖された記録保管施設別館・時間停止区域、AriaとNovaのみ。古い列車/Elian/最初の都市案は使用禁止。
- 復旧履歴を時系列で整理：2026-12-11 v0.4はv0.6 master + 10 previewの11 MP4、SQ03/SQ04 preview欠落を記録。後続2026-12-12 coverage r03ではSQ03 r02、SQ04 r02、SQ06 r03、SQ12 r02等を含む12 sequence representative candidatesの技術QA PASSを記録。後続r03を優先し、代表previewは12/12、ただし61ショット中49ショットは個別preview未確認。全12本も代表候補であり承認済みショットではない。
- 新規：`production/shotlists/EP02_12SEQUENCE_IPHONE_ASSEMBLY_GATE_MATRIX_v0.1.csv`（12 sequence）、`production/shotlists/EP02_61SHOT_IPHONE_ASSEMBLY_EXECUTION_LEDGER_v0.4.csv`（61 shots）、`production/edit-plans/EP02_IPHONE_ASSEMBLY_RUNBOOK_v0.4.md`。
- 自動照合：61/61 shot rowsにbreakdown beat・asset map・sound cue mapが存在。12 sequence、12 representative candidate file references、49 missing individual preview flags、24 narration cue IDs、38 dialogue cue IDs（計62）を統合。全ショットの音声cue map参照欠落0、breakdown行欠落0。
- 17:00/1,020秒は編集目標。実測尺ではない。現セッションに存在する添付は3つのMarkdownのみで、ZIP/MP4実体は添付されていない。過去の復旧報告のSHA/ffprobe/decode PASSは履歴証拠として保持し、今回再実行済みとは扱わない。
- 未完了：61ショットの素材実体回収/生成/権利・来歴/creator approval、24 narration + 38 dialogueの録音・承認・実測同期、音楽/SFX権利・音源、字幕、17分実編集、mix/master、全編iPhone QA。EP01 master/reference frames未回収のため全編共通lookもHOLD。
- 出典：EP02 screenplay blob `ba6e3af2699c74e681f1b08376bf44b6e9920b75`、blueprint blob `071869d36b522dfe8d5a8e4cb0ebc0bc63fdcbf0`、shot breakdown blob `aa0e6aced0723d342a687cda01a7fce13c988134`、asset map blob `99cc8e6a162c55cca8afaccf833449e53bf8a684`、sound cue map blob from current GitHub source, coverage r03 blob `a200165303c0db07b5d3c8f30972bb56efc04d64`。
- 安全：既存feature branchへテキスト3ファイルとcheckpoint追記。main merge/deploy/Actions/課金/認証情報/自動投稿/公開なし。Obsidian同期未確認。


### EP02 v0.4 ledger precision note — 2026-12-13

- The 24 NAR / 38 DLG cue ID lists in the 61-shot ledger are explicitly sequence-level inventories repeated for editing reference, not shot-level assignments or measured sync. Ledger fields renamed `sequence_narration_cue_ids` / `sequence_dialogue_cue_ids` and `voice_cue_scope=SEQUENCE_LEVEL_ONLY_NOT_SHOT_CONFORMED` added. Runbook wording corrected accordingly.


## 2026-12-13｜EP02 49 missing-shot visual prompt handoff v0.1

- 現行EP02 61-shot execution ledger v0.4を再取得し、candidate_preview_fileが空の49 shot IDsを抽出。既存脚本v0.1.0、picture edit blueprint v0.1、61-shot breakdown v0.1、asset map r01に基づき、各ショット固有のstill prompt / motion prompt / proposed framing / single-action direction / continuity guardを作成。
- 新規：`production/shotlists/EP02_49_MISSING_SHOT_VISUAL_PROMPT_PACK_v0.1.csv`（49行/49 unique IDs）、`production/shotlists/EP02_49_MISSING_SHOT_VISUAL_PROMPT_PACK_NOTES_v0.1.md`、`production/shotlists/EP02_49_MISSING_SHOT_VISUAL_PROMPT_PACK_QA_v0.1.md`、`production/edit-plans/EP02_IPHONE_ASSEMBLY_EXECUTION_PACK_v0.5.md`。
- 静的QA：元ledger 61行、missing IDs 49、prompt pack 49行、unique 49、欠落0、余剰0、重複0。全49行にshot-specific still/motion promptがあり、全行PROPOSED_PROMPT_ONLY_NOT_GENERATED / EP01_LOOK_REFERENCE_MISSING / CREATOR_REVIEW_REQUIRED / NOT_APPROVEDを保持。12本のSH001代表候補は別管理し、承認済み扱いにしていない。
- 各promptは既存editorial beatに沿う提案。Novaの顔/年齢/体格/衣装/出自/声、全編look、建築/光/レンズを新規確定しない。画面文字/UIなし。列車/Elian/都市/portal/monster/新勢力なし。SQ03紙片境界、SQ04二つのwasher結果、SQ11七つの不均等クリック、SQ12時計と塵の順序を保護。
- 未完了：49個の実画像/動画生成・回収、12候補MP4の現セッション再取得、EP01 master/look参照回収、creator prompt/asset approval、62 voice cue録音、music/SFX、字幕同期、17分実編集、mix/master、iPhone full playback QA。
- この成果は制作プロンプト引継ぎと静的ID QAであり、映像生成や本編完成ではない。Actions/CIなし、merge/deploy/課金/credentials/auto-post/publishなし。Obsidian同期未確認。


## 2026-12-13｜EP02 binary retrieval recheck

- 現行feature branch HEADを再取得：`2912f0a5aa115548ea0c3e6acff38ccb8db2f3d9`。recursive Git treeは224 entries。MP4/MOV/M4V/WAV/MP3/M4A/PNG/JPG/JPEG/WEBP/ZIPの実体0件。
- GitHub Actions artifact inventoryはtotal_count=0。Actionsは実行していない。
- EP02 v0.4/v0.5 recovery README、iPhone restore guide、QA report、derived preview manifestを再読。過去のZIP/ffprobe/decode PASSは履歴証拠として保持するが、今回のバイナリ再取得・再検証とは扱わない。
- Notion exact-filename searchと利用可能なConversation/Library file searchでも該当ZIP/MP4の実体を確認できなかった。GitHub v0.4 READMEは54,918,117-byte ZIP、v0.5 READMEは30,178,328-byte ZIPをローカル成果物として記録し、GitHubにはバイナリを格納していないと明記。iPhone upload guide記載の分割partも現行treeには存在しない。
- 新規監査記録：`production/recovery/EP02_BINARY_RETRIEVAL_RECHECK_2026-12-13.md`。GitHub commit `9706d7ff212ba4b296418ffe11a9840a9e5af482`。
- 結論：歴史的ZIP/MP4は接続済みソースから取得不能。manifestやSHAだけからバイナリを復元したことにしない。次の実メディアゲートは元ZIP bytesの回収とサイズ/SHA検証。回収できない場合は、新規生成物をdraft候補として明示し、EP01 look/正史/creator review HOLDを維持する。
- 安全：読取調査とテキスト監査記録のみ。Actions/merge/deploy/課金/credentials/auto-post/publicationなし。Obsidian同期未確認。


## 2026-12-14｜EP02 SQ01-SH003 sealed annex exterior candidate r01

- 過去EP02 v0.5 ZIPがユーザーのiPhone Files/iCloud Driveにも残っていないことを確認。過去バイナリ復旧ルートは閉じ、新規ドラフト素材を作る代替ルートへ切替。
- 49-shot prompt packからSQ01-SH003「Annex exterior master」の行を再取得し、既存の正史制約（sealed annex、Aria/Novaのみ、no train/Elian/station/city/portal/monster、EP01 look未確定）を確認して静止画候補を生成。
- Still: `a_cinematic_realistic_moody_exterior_scene_a_wet.png`、PNG RGB 1672×941、2,636,635 bytes、SHA-256 `6f134b20220f5ff0152cd2db145ea55b726edebb830f8c6e9d6f69ff2597329e`、generator ref `2656f3d9-2a6f-4074-b465-800270f00c3a`。PNG decode PASS。
- Preview: `TLM_EP02_SQ01_SH003_r01_preview.mp4`、H.264 1920×1080 24fps 144 frames 6.000 sec silent, 2,493,694 bytes, SHA-256 `f87804a6e0123fe562518713e61a76c072a7ae21210a6c8fd0c6971762ee2506`。ffprobe PASS。これはstill plateへの6秒optical push-inであり、生成されたシーン動作ではなく、16秒shot全体の完成でもない。
- Asset record追加：`production/assets/EP02-SQ01-SH003_r01_asset_record.md`。GitHub commit `68bccb498e586714a6ce17224edc39beb9c4e6d6`。
- 外観・建築・植生・照明・色調はすべて仮候補。EP01 approved referenceとの比較、隣接shot continuity、rights/provenance、creator approvalはHOLD。バイナリは現セッションのローカル成果物のみで、GitHub/Notionにはバイナリ保存していない。
- 次工程：他の不足shotを同じ基準で候補化するが、1 shotごとに正史・連続性・ファイルQAを行い、Novaの未承認外見やEP01 lookを推測で確定しない。静止画からの動きは別途候補化・実測QAし、代表プレートを完成shotと誤認しない。
- 安全：無料生成、ローカルffmpeg preview、GitHubテキスト記録のみ。merge/deploy/Actions/課金/credentials/auto-post/publicationなし。Obsidian同期未確認。


## 2026-12-14｜EP02 SQ02-SH004 service-panel detail candidate r01

- 49-shot prompt packのSQ02-SH004「Clean screw heads / service panel」を再取得し、対象行の正確なshot ID・sequence・target window（02:11–02:28）・still framingを確認。
- 画像候補を新規生成：`a_cinematic_close_up_macro_style_still_of_an_ind.png`、PNG RGB 1672×941、1,758,299 bytes、SHA-256 `cb685b26c831831a6ed8f02331b4e283693f0b399b60c3917276f7954b42bee6`、generator ref `9df8c6a7-6977-4ec2-9b42-cbd27cf1011d`。PNG decode PASS。
- 画像は金属サービスパネルと2本のねじ頭の静止画ディテール。動作・ノック・パネル応答・17秒ショットを表現したものではない。文字/UI/人物/新規記号なし。
- Asset record：`production/assets/EP02-SQ02-SH004_r01_asset_record.md`。GitHubへテキスト記録を追加。画像バイナリ自体は現セッションのローカル成果物のみで、GitHub/Notionには未格納。
- 色調・光・パネル表面・カメラ距離は仮候補。EP01基準映像、隣接shot continuity、provenance/usage、creator approvalはHOLD。EP02本編/完成ショット/採用素材とは扱わない。
- 安全：既存feature branchへのテキストasset recordとcheckpoint追記のみ。main merge、deploy、GitHub Actions、課金、credentials、auto-post、publicationなし。Obsidian同期未確認。


## 2026-12-14｜EP02 SQ02-SH002 condensation-on-latch candidate r01

- 49-shot prompt packの正確な行SQ02-SH002を再確認。SQ02、01:37–01:54、17秒目標、editorial beat「Condensation on latch」、tight macro framing。
- 静止画候補生成：`a_hyper_realistic_cinematic_close_up_macro_of_a.png`、PNG RGB 1672×941、1,871,551 bytes、SHA-256 `d44a99335d9762704201304b178a08cc5e6dc701998b99934c5ef95421ba03db`、generator ref `1547e4a8-c2d2-4d4d-a230-f20bef8c97cd`。PNG decode PASS。
- 濡れた産業用ラッチと結露のマクロ静止画。ラッチ動作・クリック音・17秒ショットの完成は示さない。人物/文字/UI/新規記号なし。
- GitHub asset record：`production/assets/EP02-SQ02-SH002_r01_asset_record.md`。画像バイナリはローカルセッションのみ。
- EP01 look基準未回収のため質感/照明/色/ラッチ形状は仮候補。隣接shot continuity、provenance/usage、creator approvalはHOLD。本編・完成ショットには未採用。
- Actions/deploy/merge/payment/credentials/auto-post/publicationなし。Obsidian同期未確認。

- SQ02-SH002の派生プレビュー：`TLM_EP02_SQ02_SH002_r01_stillplate_preview.mp4`、H.264 1920×1080/24fps/144 frames/6.000s/silent、1,669,874 bytes、SHA-256 `0998dc6c7c46d7f2e835af39154689529cdaf32316cf55c57812d413ff272bcd`。ffprobe PASS、全フレームdecode PASS。静止画への光学push-inのみで、ラッチ動作・音・17秒完成ショットではない。MP4はローカルセッションのみ。


## 2026-12-14｜EP02 SQ02-SH003 paper-fiber recovery candidate r01

- 49-shot prompt packの正確な行SQ02-SH003を確認。SQ02、01:54–02:11、17秒目標、editorial beat「Paper fiber recovery」、tight macro framing。
- 静止画候補：`a_highly_detailed_macro_close_up_still_life_a_dar.png`、PNG RGB 1672×941、1,917,941 bytes、SHA-256 `00195e3a19c71752880dd4b3a3bf75d58df2c4e0269ae2b4cc6774b7a4f86b4b`、generator ref `67064ace-add2-4d5e-a09c-c8c122acc97e`。PNG decode PASS。
- 紙片のほつれた繊維を精密ピンセットで扱うマクロ静止画。実際の繊維回収動作・音・17秒完成ショットではない。文字/UI/人物/新規記号なし。
- 派生プレビュー：`TLM_EP02_SQ02_SH003_r01_stillplate_preview.mp4`、H.264 1920×1080/24fps/144 frames/6.000s/silent、568,621 bytes、SHA-256 `77c50f19d10e5794fcb17155c10a9a80ab19a028245a48a38cddd1e5cfeb7206`。ffprobeと全フレームdecode PASS。静止画への光学push-inのみ。
- Asset record：`production/assets/EP02-SQ02-SH003_r01_asset_record.md`。PNG/MP4バイナリはローカルセッションのみ。
- EP01 look基準未回収のため色/照明/材質/小道具は仮。隣接shot continuity、provenance/usage、creator approvalはHOLD。本編・完成ショットには未採用。
- Actions/deploy/merge/payment/credentials/auto-post/publicationなし。Obsidian同期未確認。


## 2026-12-14｜EP02 SQ02-SH005 entry-attempt/latch candidate r01

- 49-shot prompt packの正確な行SQ02-SH005を確認。SQ02、02:28–02:45、17秒目標、editorial beat「Aria records entry attempt / latch click」、tight macro framing。
- 静止画候補：`a_cinematic_ultra_detailed_close_up_macro_shot_of.png`、PNG RGB 1672×941、1,879,154 bytes、SHA-256 `106a390a407986be61755196018e2999aaaa4c856395a50ffa29a75c38736720`、generator ref `9c35a958-7c05-43c3-b0d3-9cdb7ba0e56a`。PNG decode PASS。
- 濡れた産業用ラッチに手が触れるクロップ静止画。ラッチ移動・クリック音・entry attemptの完了・17秒完成ショットを証明しない。顔/文字/UI/新規記号なし。
- 派生プレビュー：`TLM_EP02_SQ02_SH005_r01_stillplate_preview.mp4`、H.264 1920×1080/24fps/144 frames/6.000s/silent、797,455 bytes、SHA-256 `5234f5f1598dee3bc71ece7d771d22034c5044c02555df51d016d81349b56da4`。ffprobeと全フレームdecode PASS。静止画への光学push-inのみ。
- Asset record：`production/assets/EP02-SQ02-SH005_r01_asset_record.md`。PNG/MP4バイナリはローカルセッションのみ。
- 手の外見、ラッチ形状、材質、光/水滴/色は仮。SQ02-SH002/SQ02-SH004との小道具連続性、EP01 look基準、provenance/usage、creator approvalはHOLD。本編・完成ショットには未採用。
- Actions/deploy/merge/payment/credentials/auto-post/publicationなし。Obsidian同期未確認。


## 2026-12-14｜EP02 SQ03-SH005 paper-strip boundary test candidate r01

- 49-shot prompt packの正確な行SQ03-SH005を確認。SQ03、03:53–04:10、17秒目標。要求動作は「紙が手前側で移動し、先端が敷居で正確に停止。発光バリアなし」。
- 静止画候補：`a_cinematic_close_up_macro_scene_a_worn_slightly.png`、PNG RGB 1672×941、1,960,617 bytes、SHA-256 `50d15ade5c89173cb00c62a1d13f38a2449f39d6b03eb7d726d0ed0adb46ce13`、generator ref `31fca42e-32da-42dc-8dee-a03593845451`。PNG decode PASS。
- 紙片の先端が床の微かな継ぎ目で止まっているように見える静止画。継ぎ目は閾値の確定表現ではなく仮の視覚的プレースホルダー。紙片の移動・物理停止は静止画から証明できない。
- 派生プレビュー：`TLM_EP02_SQ03_SH005_r01_stillplate_preview.mp4`、H.264 1920×1080/24fps/144 frames/6.000s/silent、721,508 bytes、SHA-256 `40d99ec49e5b38bc54b32c839f4001bf54deae7127fae3c72aaf7390eb5a1844`。ffprobeと全フレームdecode PASS。静止画への光学push-inのみで、紙の移動/停止動作なし。
- Asset record：`production/assets/EP02-SQ03-SH005_r01_asset_record.md`。PNG/MP4バイナリはローカルセッションのみ。
- EP01 look基準未回収、紙/床/継ぎ目/光/色は仮。実動作検証、隣接shot continuity、provenance/usage、creator approvalはHOLD。本編・完成ショットには未採用。
- Actions/deploy/merge/payment/credentials/auto-post/publicationなし。Obsidian同期未確認。
