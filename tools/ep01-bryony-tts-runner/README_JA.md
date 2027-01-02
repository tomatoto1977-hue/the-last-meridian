# TLM EP01 Bryony iPhone TTS Runner r01
EP01ナレーション30キューをPhonon 31M + BryonyでiPhone Safari上にローカル生成する静的Webアプリです。APIキー・サーバー推論・従量課金は使いません。
## 使い方
1. HTTPSページをiPhone Safariで開く。
2. 「モデル・Bryonyを読み込む」を押す。初回は約65MBのモデルと音声を取得する。
3. 必ずNAR-001を試聴してから30件一括生成を実行する。
4. 生成WAVを個別保存またはZIP保存し、全件を聴いて確認する。
## 注意
- Safariを前面に保ち、画面ロックやアプリ切替を避ける。
- 全WAVは未承認の仮テイク。本編使用・公開には別途クリエイター承認が必要。
- ARIA/HeartとUNKNOWN VOICEは生成対象外。
- 初回のモデル取得・実行は端末性能と空き容量に依存する。
## 固定情報
Runtime phonon-tts 0.10.2; Model gradium/phonon-31m-en @ 52433c46975bfa13144c56204c9f4ee1c5b148aa; Voice catalogue @ 0ee17205f254b5abc43b266c8a0f215565c352f7; Bryony ID gfP44RlHwr2kEwk7; mono 24kHz WAV.
