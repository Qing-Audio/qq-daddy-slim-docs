# 完全な機能マトリックス

このマトリックスでは、QQ-Daddy アップストリーム 1.5.44 時点の機能と現在の Slim ソースを比較します。**Available** は記載した Slim 実装が存在することを意味し、備考の範囲制限が適用されます。**Partial** は限定的なサブセット、または統合に不足がある状態です。**Planned** は文書化された経路はあるものの、現在の完全な実装がない状態です。**Not in scope** は現在の Slim/v0.5 実装経路に割り当てられていない項目です。

```{note} ステータスだけでなく備考も確認してください
形式を検出できても読み取りとは限らず、読み取りできても書き込みとは限りません。また、書き込みできてもアップストリームの完全なアレンジ、プラグイン、転送セマンティクスに対応するとは限りません。ソースの存在は、実際の DAW による検証やサードパーティライセンス確認の代替にはなりません。
```

## プロダクトシェルと管理 UI

| 製品/機能領域 | QQ-Daddy アップストリーム機能 | qq-daddy-slim ステータス | 対象リポジトリ | 備考 |
| --- | --- | --- | --- | --- |
| メインデスクトップ製品 | 完全な Lite/Full デスクトップアプリ、Score Editor、転送、ステム UI | **Partial** | `qq-daddy-slim` | Slim は操作/管理インターフェイスを提供し、完全なアップストリーム製品 UI ではありません |
| Tk Manager | 従来の同梱アプリ設定 | **Available** | `qq-daddy-slim` | 標準ライブラリのみの Tk/ttk で、venv、ミラー、スロット、ログ、ライブラリツール、MCP を管理 |
| Localhost Web UI | アップストリームのデスクトップ中心ワークフロー | **Available** | `qq-daddy-slim` | `127.0.0.1:8766`、標準ライブラリ HTTP、外部 CDN なし、POST は CSRF で保護 |
| カスタムコア/ステム venv | 主に固定パスまたは従来の同梱ランタイム | **Available** | `qq-daddy-slim` | CLI フラグ、ブートストラップ、`env-config.json`、インストーラー/ランチャー状態、環境変数による上書き |
| CN ミラーフェイルオーバー | 通常のアップストリーム依存ダウンロード | **Available** | `qq-daddy-slim` | 6 つの PyPI ミラーをランダム化、HF ミラー既定、公式フォールバック、SHA-256 ポリシー |
| 英語/中国語（簡体字）アプリ UI | アップストリームのバイリンガルアプリ | **Available** | `qq-daddy-slim` | Tk/Web の言語を即時切り替え可能。この三か国語マニュアルは日本語アプリ UI の存在を意味しません |
| モジュール型アセット構成 | モノリシックなアプリ/リソースバンドル | **Available** | `qq-daddy-slim`、`qq-daddy-models`、`qq-daddy-stems`、`qq-daddy-runtimes` | アプリ、モデル、ワーカー、GPU/ランタイム入力を別リポジトリと別リリース周期で管理 |
| ソース来歴とライセンス | 現在のアップストリーム NC Source-Share ライセンスとサードパーティ通知 | **Partial** | `qq-daddy-slim` と各派生リポジトリ | `docs/provenance.md` は v1.5.44 `stem_io` 移植を記録。Slim ルートのライセンスは所有者の決定事項で、モデルの権利は別途扱います |

## 5 つの機能スロット

| 製品/機能領域 | QQ-Daddy アップストリーム機能 | qq-daddy-slim ステータス | 対象リポジトリ | 備考 |
| --- | --- | --- | --- | --- |
| `pitch` スロット | 統合された転写モデルと Score Editor | **Partial** | `qq-daddy-slim`、`qq-daddy-models` | pYIN、TorchCREPE、RMVPE、CoreML CLI、非推奨 ONNX ワーカー、disabled を登録。完全なエディター互換はありません |
| `stems` スロット | Full 版にステムエンジンとリソースを同梱 | **Partial** | `qq-daddy-slim`、`qq-daddy-stems`、`qq-daddy-models` | ネイティブ Demucs/MSST とレガシーサブプロセスを選択可能。エンジンとモデルは外部のオプションです |
| `midi` スロット | モノリシックランタイムの MIDI ファイル/ライブポート | **Available** | `qq-daddy-slim` | `mido-file`、macOS CoreMIDI、分離された従来の rtmidi、disabled を登録 |
| `daw_io` スロット | 形式別のアップストリームリーダー/ライターとライブアダプター | **Available** | `qq-daddy-slim` | Ardour XML、REAPER RPP、OSC bridge、disabled を複数選択可能。バックエンドセレクターであり、完全な DAW 互換ではありません |
| `gui_dnd` スロット | デスクトップのファイル入力とエディター UI | **Available** | `qq-daddy-slim` | 標準ファイルダイアログ、localhost Web アップロード、`tkinterdnd2`、headless/disabled |
| スロット永続化とマトリックステスト | モジュール式バックエンドマトリックスとしては未公開 | **Available** | `qq-daddy-slim` | JSON 永続化、パッケージ解決、検証、可用性プローブ、プリセット、`test-matrix` |

## DAW 形式とプロジェクトファイル

| 製品/機能領域 | QQ-Daddy アップストリーム機能 | qq-daddy-slim ステータス | 対象リポジトリ | 備考 |
| --- | --- | --- | --- | --- |
| DAW 形式レジストリ | 幅広いネイティブ/交換形式のプロジェクト API | **Available** | `qq-daddy-slim` | 拡張子、バンドル構造、特定の magic bytes で 13 種類の形式 ID を検出 |
| Ableton Live `.als` | アレンジ読み取り/編集、メディア再リンク、転送、限定プレビュー | **Partial** | `qq-daddy-slim`、後に `qd-xml-session-offline` | 標準ライブラリ検査と、既定 dry-run のテンポ/トラック名編集。完全なアレンジ/デバイス転送は未移植 |
| Ardour `.ardour` | セッション検査と一部のアップストリーム編集 | **Partial** | `qq-daddy-slim`、後に `qd-ardour-offline` | 読み取り専用 XML アダプターとミックス/プリセット補助。一般的なセッション書き込みとライブ OSC は未完成 |
| Cubase/Nuendo `.cpr`/`.npr` | ネイティブプロジェクト作成/編集、ノート、ミキサー、アレンジ、転送 | **Partial** | `qq-daddy-slim`、後に `qd-cubase-offline` | RIF2/RIFX 検査、トラック/タイミング/イベント一覧、ミックスダウン補助、UI 非依存の安全ロジック。完全なネイティブライターと Pattern デコードは未実装 |
| REAPER オフライン `.rpp` | プロジェクト作成/読み取り/編集、埋め込み MIDI、転送、ヘッドレスレンダー | **Partial** | `qq-daddy-slim`、後に `qd-reaper-offline` | 検査、作成、安全なテンポ/トラック名編集、プリセット操作、`reaper.exe -renderproject` 対応。完全な編集/転送互換ではありません |
| REAPER オンライン | オプトインの REAPER 7 ReaScript ライブ読み書きと保護トークン | **Planned** | `qd-reaper-online` | v0.5 はアップストリーム Lua mailbox bridge を新しいオンラインアダプターに割り当て。現在の Slim ライブ制御ツールではありません |
| Logic Pro `.logicx` | ネイティブ読み書きの一部、アレンジ転送、監査、メディア確認 | **Planned** | `qd-logic-offline` | Slim は現在形式/バンドル検出のみ。v0.5 の読み取り専用スイートはアップストリームからの分割待ち |
| Studio One/Fender `.song` | ネイティブ検査/編集、ノート/クリップ、テンプレート転送、実験的 MCU | **Partial** | `qq-daddy-slim`、後に `qd-studio-offline` | 安全な ZIP/XML 検査とトラック名変更。完全なノート/クリップ/テンプレート書き込みとオンライン MCU は未移植 |
| FL Studio `.flp` | ネイティブ作成/読み取り/編集、プレイリスト/Pattern 転送 | **Not in scope** | `QQ-Daddy`、将来のアダプターは未割当 | Slim は検出のみ。現在の v0.5 に FL アダプターの割当はありません |
| Pro Tools `.ptx` と AAF | 実験的なタイムライン/音声受け渡し | **Not in scope** | `QQ-Daddy`、将来のアダプターは未割当 | Slim は検出のみ。アップストリーム相互運用も実験的で、v0.5 に Slim ライターの計画はありません |
| ACE Studio `.acep` | 一部の Steinberg/DAWproject 形式との双方向変換 | **Not in scope** | `QQ-Daddy`、将来のアダプターは未割当 | Slim は検出のみ。歌声合成とシンガー状態の再構築は別の課題です |
| Bitwig `.bwproject` | ネイティブ読み取り専用検査と限定的な実験的ライブ制御 | **Not in scope** | `QQ-Daddy`、将来のアダプターは未割当 | Slim の検出はネイティブアレンジ編集を提供しません |
| DAWproject 交換形式 | 一部のクリップ、ノート、ミックス項目、マーカー、オートメーションの読み書き | **Partial** | `qq-daddy-slim`、オプションで `qd-xml-session-offline` | 汎用 XML/ZIP 検査は存在。アップストリームの完全な編集可能マッピングは未移植 |

## MIDI、音声、モデル、レンダリング

| 製品/機能領域 | QQ-Daddy アップストリーム機能 | qq-daddy-slim ステータス | 対象リポジトリ | 備考 |
| --- | --- | --- | --- | --- |
| 標準 MIDI 検査/編集 | ノート、コントローラー、ベンド、テンポ/拍子、プロジェクト埋め込み MIDI | **Available** | `qq-daddy-slim` | 標準ライブラリのみで SMF 0/1 検査、非破壊的なノート移調、ベロシティ、量子化、音域、チャンネル編集。完全なアップストリームエディターではありません |
| 音声から MIDI への変換 | 複数の認識プロファイル、編集可能な `.qqscore`、ARA/Prism ワークフロー | **Partial** | `qq-daddy-slim`、`qq-daddy-models` | ピッチプロバイダープロトコル/バックエンドは存在。完全な Score Editor とモード間フリーズはアップストリーム側 |
| Prism 参照キャプチャ | Windows のオプション Prism 比較と編集可能な参照テイク | **Partial** | `qq-daddy-slim` | 外部インストールされた `prism-archive-host.exe` のオプションラッパー。Prism は同梱せず、統合エディターも未移植 |
| ステム入出力境界 | WAV/MP3 分離、形式保持/変換、RF64 とデコード確認 | **Available** | `qq-daddy-slim` | `qq_daddy_stem_io.py` は v1.5.44 の境界を移植し、キャンセルと衝突回避付き公開を実装 |
| ステムエンジンとモデルカタログ | カラオケ、楽曲、ドラム、MSST/Demucs の統合ワークフロー | **Partial** | `qq-daddy-stems`、`qq-daddy-models`、`qq-daddy-runtimes` | Slim はバックエンド選択とアセット解決を担当。実際のワーカー、重み、GPU パックは個別ダウンロード |
| 音声分析とミックスダウン事前確認 | 保存済みプロジェクトのバス/インサート/メディア確認と完全なプレビュー分析 | **Partial** | `qq-daddy-slim`、共通分析は後に `audio-hub-mcp` | 読み取り専用のミックスダウンバスとブロッカー検査は存在。完全な試聴・表示分析は再現していません |
| オフライン VST3 エフェクトレンダー | ネイティブホストで保存状態から VST3 を分離処理 | **Planned** | オプションのネイティブホスト、`audio-hub-mcp`、アダプターリポジトリ | 現在 Slim に `QQDaddyHost` レンダーパイプラインは同梱されていません。REAPER 自身の CLI レンダーは別の利用可能な経路です |
| オフライン楽器ストリーミング | 連続した VST3 ノート/CC プレビューとストリーミング指標 | **Planned** | `qq-daddy-slim`、`audio-hub-mcp` | v0.5 で QDS2 プロトコルと指標の作業を割当。現在の統合ストリーミング実装はありません |
| プラグイン表示と保持履歴 | 分離した画面キャプチャと、許可に応じた対応プラグイン履歴 | **Planned** | オプションのネイティブホストと `audio-hub-mcp` | ネイティブホスト/プラグインの協調と許可が必要。任意のプラグインとの互換を保証しません |
| 完全なプロジェクトミックスダウン | Cubase/Nuendo Stereo Out 書き出しと REAPER マスターレンダー | **Partial** | `qq-daddy-slim`、後に DAW アダプター | REAPER CLI レンダーは実装済み。Cubase は検査/適格性ロジックのみで、完全な UI 自動化/書き出し経路はありません |

## 転送、アレンジ、プラグインライブラリ

| 製品/機能領域 | QQ-Daddy アップストリーム機能 | qq-daddy-slim ステータス | 対象リポジトリ | 備考 |
| --- | --- | --- | --- | --- |
| DAW 間プロジェクト転送 | 複数のネイティブ/交換形式間のバージョン付き変換 | **Partial** | `audio-hub-mcp` とオフラインアダプター | Slim には一部の同形式エディターがあり、汎用コーデックではありません。v0.5 は明示的なペイロードと損失レポートを計画 |
| Cubase/Nuendo アレンジ | トラック/フォルダー識別、ネストされたアレンジ、オフライン処理履歴 | **Planned** | `qd-cubase-offline` | アップストリームの `native_arrange`、グラフ項目、制限付き処理履歴をアダプター分割に割当 |
| プラグインスキャン/カタログ | ローカル楽器/エフェクト検出とパラメーター/状態ツール | **Available** | `qq-daddy-slim`、後に `plugin-index-mcp` へ統合 | 標準ライブラリの VST3/VST2/CLAP/AAX スキャン、SQLite カタログ、moduleinfo、NI メタデータ |
| プリセット解析と注入 | NI/VST3 状態解析とプロジェクトへのプリセット適用 | **Available** | `qq-daddy-slim`、後に `plugin-index-mcp` へ統合 | NKSF/NKI/VST プリセット解析と分析付き REAPER/Ardour 注入経路。不透明な 4KIN ペイロードにはホスト状態のキャプチャが必要 |
| Music Wand マニュアル | 製品内の音楽知識ガイド | **Available** | `qq-daddy-slim`、将来は `music-rag-mcp` 統合の可能性 | Manager に埋め込みデータ/クエリモジュールを提供。完全な RAG サービスの代替ではありません |
| Agent プロンプトパック | アップストリームの版/エディションに対応した Agent ZIP とマニュアル | **Planned** | 独立した prompt-assets パッケージ | Slim には Open Prompt Assets ボタンがありますが、完全なプロンプトパックは同梱していません |

## MCP と CLI インターフェイス

| 製品/機能領域 | QQ-Daddy アップストリーム機能 | qq-daddy-slim ステータス | 対象リポジトリ | 備考 |
| --- | --- | --- | --- | --- |
| Slim stdio MCP サーバー | 大規模なアップストリーム MCP/ライブ制御インターフェイス | **Available** | `qq-daddy-slim` | セットアップ、スロット、検査、一部の REAPER 作成/レンダー、プリセット計画を行う 21 個のローカルツール。[ツール](tools.md)を参照 |
| Manager と形式別 CLI | アップストリームのプロジェクト/デスクトップコマンド | **Available** | `qq-daddy-slim` | Manager、スロット、MCP 制御、Ableton、Studio One、REAPER、MIDI、ライブラリ、プリセット、project-api コマンド |
| 共通音声 MCP ハブ | 複数のアップストリーム領域ツール | **Available** | `audio-hub-mcp` | 既存の兄弟 HTTP/stdio オーケストレーター。v0.5 では共通オーケストレーション/分析とアダプター検出に絞ります |
| オフライン/オンライン DAW アダプター | 混在するアップストリームのオフライン/ライブツール | **Planned** | `qd-<daw>-offline`、`qd-<daw>-online` | REAPER、Ardour、SV2、Cubase、Logic、Studio、オプション XML/mixer の経路を定義。すべてのリポジトリが実装済みではありません |
| macOS リモート MCP クライアント | プラットフォーム固有のローカルクライアント設定 | **Available** | `qq-daddy-mcp-client` | 独立した依存なし stdio-to-HTTP/SSE ブリッジ。転送のみを担当し、DAW ツールは所有しません |
| 専門プラグインインデックス MCP | アップストリームのプラグイン/プリセットツール | **Partial** | `plugin-index-mcp` | 兄弟サービスは存在しますが、Slim には統合予定のモジュールが残っています |

## パッケージング、リリース、CI 経路

| 製品/機能領域 | QQ-Daddy アップストリーム機能 | qq-daddy-slim ステータス | 対象リポジトリ | 備考 |
| --- | --- | --- | --- | --- |
| Windows Setup.exe | モノリシックな Lite/Full インストーラー | **Available** | `qq-daddy-slim`、`qq-daddy-slim-release` | 小型 Inno Setup x64、ネイティブランチャー、初回環境セットアップ、SHA-256 サイドカー |
| Windows netinstall ZIP | 大容量ランタイム/モデルバンドル | **Available** | `qq-daddy-slim`、`qq-daddy-slim-release` | Python、CUDA、ONNX 重みを同梱しないクリーンなソースペイロード。カタログ資産版は Setup.exe より古い場合があります |
| macOS アーキテクチャ別 netinstall | アップストリームの Universal アプリ/リソースアーカイブ | **Available** | `qq-daddy-slim-macos`、`qq-daddy-slim-release` | arm64/x86_64 別の app-bundle ZIP 項目。アプリリリースに不変の ML/GPU ペイロードを含めません |
| macOS DMG | アップストリームのプラットフォームインストーラー | **Planned** | プライベート `qq-daddy-slim-ci` → `qq-daddy-slim-release` | v0.5 は署名付きアーキテクチャ別 DMG をプライベート CI に割当。現在のカタログは ZIP を記載 |
| 公開ソース CI | 現在のアップストリームワークフローは変更/削除済み | **Available** | `qq-daddy-slim` | GitHub ホストの Python 3.15 lint、ユニットテスト、Tk スモーク、来歴確認、wheel dry-run |
| リリースビルド自動化 | モノリシックなリリースパッケージング | **Partial** | `qq-daddy-slim`、`qq-daddy-slim-release` | Windows 手動再ビルド/公開ヘルパーは存在。追加の公開マニフェスト/macOS ワークフローはプレースホルダー |
| プライベート署名/ネイティブ CI | プライベートビルドホストとライセンスが必要な DAW 確認 | **Planned** | `qq-daddy-slim-ci`、`audio-mcp-ci`、オプションのアダプター/アセット CI | プライベート workflow-dispatch とスコープ付きリリーストークン。公開 PR に署名シークレットを公開しません |
| 統一カタログとチェックサム | リリースダウンロードと過去のハッシュ | **Available** | `qq-daddy-slim-release`、`qing-releases` | `index.json` はプラットフォームアーティファクトを Release 資産に対応付け。各ペイロードには完全な 64 桁 SHA-256 サイドカーが必要です |
