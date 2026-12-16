# THE LAST MERIDIAN — Three-Episode Next Execution Queue
Version: v0.1 | Date: 2026-12-16 JST
Status: PRODUCTION CONTROL / NO MEDIA APPROVAL IMPLIED
Branch: feat/ep01-production-foundation
Parent checkpoint: 903ad66b410c49436c7603997b1996af4f843a6b

## Purpose
This is an additive execution queue for EP01–EP03. It does not replace any screenplay, shotlist, audio cue sheet, acceptance matrix, or recovery record. Existing revisions remain intact. It separates work that can proceed from work blocked by missing source binaries and creator approval.

## Current evidence baseline

| Episode | Current production evidence | Current blocking state |
|---|---|---|
| EP01 — THE MISSING MINUTE | 74-shot recovery matrix; screenplay v0.2; 74-shot sound conform map; narration/dialogue cue sheet; music/SFX cue design; iPhone remediation card | All 74 shot rows have no source media binary in the current branch tree; all 74 remain HOLD, rights unverified, not eligible for master. Historical ~18:02 v2 audio-level edit is not currently retrievable or re-tested. |
| EP02 — THE GIRL OUTSIDE TIME | 61-shot map and execution ledger; 12 sequence representative candidate records; 49-shot prompt pack; iPhone assembly runbook v0.4 and execution pack v0.5; 24 narration + 38 dialogue cue inventories | 49/61 individual shot previews not verified; 12 representatives are candidates only, not approved shots. No approved voice recordings, final mix, subtitles timed to audio, or 17-minute master. Historical 67.708333s v0.6 silent animatic binary is not currently retrievable. |
| EP03 — SEVEN CITIES | 48-shot still prompt pack and acceptance matrix; 12-sequence shot breakdown; 24 narration + 37 dialogue cue inventories; Japanese translation draft and sound design | 48/48 shot assets NOT RECEIVED / HOLD. Seven settlements remain unnamed and visually undefined; mark remains obscured; center remains blank. No approved voice, final mix, timed subtitles, or full-length master. |

## Authority and continuity locks

1. Use current GitHub branch files and their pinned blob revisions as the production source of truth. Notion records provide historical recovery context, not permission to revive superseded ideas.
2. EP02 is the sealed records annex / same corridor / stopped-time zone story with Aria and Nova only. No train, station, city arrival, or Elian in EP02.
3. EP03 has seven independent records/settlements; no invented settlement names, geographic map, eighth city, or finalized mark geometry. The blank center stays blank.
4. EP01's recovered and creator-approved visual master is required before fixing the series-wide look. Until then, any new visual is a provisional candidate, never the master look.
5. Elliot HD is withdrawn and must not be used or reintroduced. Voice Bible v0.2 is casting design only; final cast is not locked. No voice ID may be inferred from unrelated test audio.
6. Preserve all original files and revisions. A filename, index, thumbnail, prompt, or prior QA report is not the binary itself.

## Critical path — execute in this order

### Gate A — Recover and identify originals
- Recover the exact EP01 latest historical edit, its source media and reference frames, plus the EP02 v0.6 animatic and available sequence previews, from user-controlled Notion attachments / iCloud Drive / Files / original archives.
- Inspect the Notion recovery attachments using their exact file-block references. If an attachment is text-only, preserve it as a text record and do not treat it as the MP4/ZIP.
- For every recovered binary, record original filename, byte size, SHA-256, duration, dimensions, FPS, streams, codec, full decode, and iPhone playback. Preserve the source ZIP and extracted originals.
- If the binary cannot be retrieved, record the exact failed location and keep the affected shot/master HOLD. Do not reconstruct an alleged original from its metadata.

### Gate B — Complete EP01 reference and picture review
- Once the actual EP01 v2 file is recovered, compare the 74-shot matrix and open visual defects Q-001–Q-010 against the real frames.
- Resolve the existing defects on a new revision only; preserve v2 unchanged.
- Use the existing 74-shot sound conform map only as a draft cue plan. Measure sync from recovered picture and approved voice stems, not the nominal 17-minute target.
- No new palette, LUT, costume, face, or lens standard is locked until reference review and creator approval.

### Gate C — Prepare approved voice and sound
- Use Voice Bible v0.2 and the EP01 casting source card for auditions only. Keep narrator, Aria, Nova, Unknown Voice, and any other role distinct; do not invent assignments.
- Confirm the exact source script, profile/engine, voice ID, rights/credit, text hash, WAV hash, and cue mapping for every approved stem.
- Pack 5/6 historical JP Narrator Studio inspection and playback notes are evidence of prior test execution only; the original binaries and exact voice mapping still need readback before production use.
- Keep narration, dialogue, music, ambience and SFX as separate stems. Use only verified free-use sources; unknown rights = HOLD. Preserve designed silence.

### Gate D — EP02 picture assembly
- Reconcile the 12 representative candidates against the current EP02 screenplay and blueprint; none is approved merely because it exists.
- Recover candidate MP4s and the v0.6 master before editing. The current runbook v0.4 and execution pack v0.5 remain operational references.
- Work through the 49 missing shot IDs in sequence order using the existing prompt pack. Each shot needs provenance, rights, hash, technical QA, continuity/action proof and creator review.
- SQ03 paper boundary and SQ04 two distinct washer outcomes require visible physical-action proof; a still plate or optical push-in cannot pass.
- Do not fill the 17-minute target by stretching or duplicating representative still plates.

### Gate E — EP03 visual development
- Use the existing 48-shot prompt pack and acceptance matrix, starting with the minimum story-critical plates and adjacent-shot continuity.
- Do not generate legible text, IDs, dates, settlement names, maps, or a completed mark. Add verified text in post only.
- A still may pass static composition only. Any required action needs sequential frames or a continuous clip proving before/action/after.
- Every candidate remains HOLD until provenance/rights and creator review are recorded.

### Gate F — Conform, export, and preserve
- Time subtitles and all audio cues against the measured final picture, not planning windows.
- Export each new revision to a new filename. Run metadata, full decode, audio/subtitle stream, sync, loudness/true-peak, and iPhone full-playback checks.
- Save binary masters and source bundles in durable user-controlled storage; maintain matching GitHub text manifests and Notion checkpoint records. Read back both the file and its manifest.
- Creator review and publication approval are separate gates. No public release without explicit approval.

## Immediate next actions
- [ ] Resolve exact Notion attachment links for the historical master recovery index, v0.2.2 recovery index, EP02 assembly runbook, and EP02 media recovery report; inspect their contents and distinguish attached text files from media binaries.
- [ ] Compare the actual contents of all available Notion attachments with GitHub's recovery manifests; update only missing provenance references.
- [ ] Create a new recovery intake checkpoint only when original media bytes are available.
- [ ] Continue text-only QA where it does not require inventing media evidence; do not promote any asset status.
- [ ] Keep all three episode release states NOT LOCKED until picture, audio, rights, technical QA and creator approval gates pass.

## Approval and safety boundary
No paid generation, paid API, credential use, auto-posting, publication, deploy, merge, GitHub Actions, destructive overwrite, or external sharing was performed or is authorized by this queue. All new media and final edits require creator review.

## 2026-12-16｜Notion添付・回収記録の実査結果（追記）
- 現在観測したbranch HEAD：`06183d0ae0efeaca638de5317efd0a193bc1a8c7`。この追記は既存キュー本文を保持するaddendumであり、v0.1を置き換えない。
- Immediate next actionsの最初の2項目（Notion attachment links解決、取得できた添付とGitHub recovery recordsの比較）を実施。
- Notion EP02 production packetに添付された4つの正確なfile-block referenceを解決。取得した実ファイルは次のMarkdown文書のみ：
  1. `TLM_MASTER_RECOVERY_INDEX_2026-12-11.md`
  2. `TLM_MASTER_RECOVERY_INDEX_v0.2.2_2026-12-11.md`
  3. `TLM_EP02_ASSEMBLY_RUNBOOK_v0.3_2026-12-11.md`
  4. `TLM_EP02_MEDIA_RECOVERY_v0.4_2026-12-11.md`
  いずれもテキストであり、MP4/ZIP/WAVバイナリではない。Notionの署名付き添付URLが解決したことは、参照先のテキスト添付が取得できた証拠であって、記載されたメディア原本の存在証明ではない。
- 2026-12-11 master recovery indexは、EP01 v2約18:02とEP02 v0.6（67.708333秒、SHA `ef18ccf3d19fd495761882d92cae16c7aa48819d9634373e93604af5b6bb3c62`）を過去の最新既知版として記録する一方、現物バイナリは未回収と明記。別のv0.2.2 indexもローカルZIPのサイズ/hash/ZIP integrityを記録するが、現バイナリは取得できていない。
- EP02 runbook v0.3は編集準備パケットであり、EP01 v2/EP02 v0.6動画、個別素材、62件の承認音声、17分本編は未取得/未完成と明記。
- EP02 media recovery v0.4の「11 MP4 restored」「SQ03/SQ04 standalone previews absent」は2026-12-11時点の履歴。後続r03/v0.5では12代表候補の履歴へ更新されている。ただし49/61個別ショットの未確認は残り、現セッションにMP4はない。
- v0.4の「User-provided archive」という出所表記は、後日のprovenance reconciliationで誤りと訂正済み。2026-12-11 recovery snapshotは当時のアシスタント生成物として扱い、ユーザー提供と再記述しない。
- よって最初の2項目は「添付テキストの取得・照合済み／メディア原本は未取得」として完了。次のbinary intake checkpointは原本バイト取得後のみ作成する。メタデータから動画/ZIPを再構成しない。
