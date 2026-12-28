# MCP と CLI ツール

## ローカル Slim MCP サーバー

`src/qq_daddy_mcp.py` は標準ライブラリのみの JSON-RPC 2.0 stdio サーバーで、MCP プロトコル `2024-11-05` を実装し、現在 **21 個のツール**を公開します。大半は読み取り専用または計画操作ですが、`reaper_create_rpp` は新しいプロジェクトを書き込み、`reaper_render_cli` はインストール済みの REAPER プロセスを起動します。

クライアント設定には自分のインストールパスを使用し、別のユーザーのハードコードされたディレクトリをコピーしないでください。

```json
{
  "mcpServers": {
    "qq-daddy-slim": {
      "command": "python",
      "args": ["C:\\path\\to\\qq-daddy-slim\\src\\qq_daddy_mcp.py"],
      "env": {
        "QQ_DADDY_CN_MIRROR": "1"
      }
    }
  }
}
```

stdio 診断時だけサーバーを直接実行します。標準入力から JSON-RPC メッセージを読み取ります。

```bash
python src/qq_daddy_mcp.py --workspace /path/to/audio-workspace
```

### 環境、機能、スロット

| MCP ツール | 用途 |
| --- | --- |
| `features_list` | オプション機能、依存関係、アーキテクチャ別サイズ、チェックサム状態を一覧表示 |
| `features_plan` | 依存関係を含む機能ダウンロード計画を解決。既定で CN ミラーを使用 |
| `env_status` | 解決されたコア/ステム Python、ワークスペース venv、永続アセットパスを報告 |
| `pitch_backends` | ピッチプロバイダーを一覧表示/プローブし、必要に応じて優先候補を指定 |
| `manager_status` | 共有 Python 3.15 環境と保存された Manager 状態を検査 |
| `manager_plan` | スロット/プロファイル依存計画とランダム化したミラーフェイルオーバーチェーンを作成 |
| `manager_slots` | 5 つの機能スロットを一覧表示、検証、プローブ |
| `manager_test_matrix` | 組み込みスロットプリセットを検証し、必要に応じて実行時の可用性をプローブ |

### プロジェクト、DAW、MIDI、ミックスダウン検査

| MCP ツール | 用途 |
| --- | --- |
| `project_formats` | project-api アダプターと宣言された読み書き状態を一覧表示 |
| `daw_detect` | 1 つのプロジェクト形式を検出、または 13 個のレジストリ項目を一覧表示 |
| `project_diagnose` | 許可リスト内の集計専用診断と SHA-256 整合性確認を実行 |
| `mixdown_inspect` | 保存済みミックスダウン計画のバス/レイアウト、インサート、RIFF、安全ブロッカーを検査 |
| `ardour_inspect` | `.ardour` XML セッションを読み取り専用で解析 |
| `reaper_inspect` | `.rpp` のテンポ、トラック、FX、アイテム、マーカー、リージョンを読み取り専用で検査 |
| `midi_inspect` | SMF 構造、テンポマップ、トラック、ノート数を読み取り専用で検査 |
| `xml_session_inspect` | 対応する `.als`、`.dawproject`、`.ardour`、`.xml` を読み取り専用で検査 |
| `cpr_inspect` | Cubase/Nuendo `.cpr`/`.npr` の RIF2/RIFX タイミング、トラック、イベント数を読み取り専用で検査 |

### REAPER 出力とプリセット計画

| MCP ツール | 用途 | 副作用 |
| --- | --- | --- |
| `reaper_create_rpp` | トラック、MIDI/WAV アイテム、マーカー、センド、FX チャンク、レンダー範囲を含む `.rpp` を作成 | 指定した出力ファイルを書き込み、タグ/チャンク確認を報告 |
| `reaper_render_cli` | `reaper.exe -renderproject` を実行し、空でない WAV を検証して無音をフラグ付け | ローカル REAPER サブプロセスを起動し、レンダー音声を書き込み |
| `komplete_preset_parse` | NI/VST プリセットメタデータまたはキャプチャ状態を解析し、不透明な Kontakt/Battery ペイロードを説明 | 読み取り専用。ホスト状態キャプチャを求める場合あり |
| `preset_inject_plan` | キャプチャした NI 状態を分析、またはオフライン REAPER/Ardour 注入前に単一ソースを検査 | 計画/読み取り専用。実際の注入は CLI モジュールで実行 |

ローカル MCP サーバーは、すべての CLI エディターを MCP ツールとして公開するわけではありません。特に Ableton/Studio One の精密編集、一般的な MIDI 編集、実際のプリセット注入には CLI を使用してください。

## コマンドラインインターフェイス

以下のコマンドは `qq-daddy-slim` ソース/アプリディレクトリで、対象の Python 環境を選択して実行します。

### Manager、スロット、MCP 制御

```bash
python src/qq_daddy_manager.py status
python src/qq_daddy_manager.py mirrors
python src/qq_daddy_manager.py slots --preset py315-dsp
python src/qq_daddy_manager.py plan --preset py315-dsp
python src/qq_daddy_manager.py install --preset py315-dsp --dry-run
python src/qq_daddy_manager.py verify --preset py315-dsp
python src/qq_daddy_manager.py test-matrix --no-probe
```

グローバルな `--venv` でカスタム環境を選択します。`slots --set pitch=torchcrepe` などで個別バックエンドを上書きでき、`daw_io` は複数選択にも対応します。兄弟 Swift ラッパーリポジトリがある場合は、`macos-wrapper status|build|test|launch` で管理できます。

```bash
python src/qq_daddy_slots.py list
python src/qq_daddy_slots.py validate --preset py315-dsp
python src/qq_daddy_slots.py probe --preset py315-dsp --python /path/to/venv/bin/python
python src/qq_daddy_slots.py test-matrix --no-probe
```

`audio-hub-mcp` プロセスコントローラーは `status`、`start`、`stop`、`config` を提供します。

```bash
python src/qq_daddy_mcp_control.py status
python src/qq_daddy_mcp_control.py start --workspace /path/to/audio-workspace
python src/qq_daddy_mcp_control.py config
python src/qq_daddy_mcp_control.py stop
```

既定の HTTP ターゲットは `127.0.0.1:4830` で、可能な限り loopback を維持してください。macOS クライアントではサーバーを LAN に公開するより SSH ポートフォワードを推奨します。認証トークンは保護された環境変数/設定で渡し、ドキュメントやコミット対象ファイルに書かないでください。

### プロジェクトとオフライン形式ツール

```bash
# 拡張可能なプロジェクト API：Ardour 読み取りに対応し、未実装形式は明示的な stub を返す
python src/qq_daddy_project_api.py transfer_formats
python src/qq_daddy_project_api.py summary --path /path/to/session.ardour
python src/qq_daddy_project_api.py query --path /path/to/session.ardour --section routes

# Ableton：inspect、set-tempo、rename-track（編集は既定で dry-run）
python src/qq_daddy_ableton.py inspect /path/to/set.als
python src/qq_daddy_ableton.py set-tempo /path/to/set.als 120 --out /path/to/copy.als --apply

# Studio One：検査とコピー先を指定できる rename-track
python src/qq_daddy_studio_song.py inspect /path/to/project.song
python src/qq_daddy_studio_song.py rename-track /path/to/project.song Old New --out /path/to/copy.song --apply

# REAPER：安全なテンポ/トラック名編集と FX/マーカー検査
python src/qq_daddy_reaper_edit.py set-tempo /path/to/project.rpp 120 --out /path/to/copy.rpp --apply
python src/qq_daddy_reaper_edit.py rename-track /path/to/project.rpp Old New --out /path/to/copy.rpp --apply
python src/qq_daddy_reaper_edit.py list-fx /path/to/project.rpp
python src/qq_daddy_reaper_edit.py list-markers /path/to/project.rpp

# 標準 MIDI：検査し、別に指定した出力へ書き込み
python src/qq_daddy_midi_edit.py inspect /path/to/notes.mid
python src/qq_daddy_midi_edit.py edit /path/to/notes.mid --out /path/to/edited.mid --transpose 12
```

正確な編集フラグは各コマンドの `--help` を確認してください。既定の dry-run、出力コピー、アトミック書き込み、バックアップ、読み戻し確認が安全境界です。未対応の `project_api.py apply` 操作がファイルを書き込むと想定しないでください。

### プラグインライブラリとプリセット

- `qq_daddy_plugins.py` はローカルの VST3、VST2、CLAP、AAX カタログをスキャン/検索します。
- `qq_daddy_lib_parse.py` は対応するローカル楽器/プリセットライブラリをプラグインインデックスデータベースへ解析します。
- `qq_daddy_lib_harvest.py` は Ardour、REAPER、スタンドアロン VST3 のプリセットメタデータを収集します。
- `qq_daddy_nksf_extract.py` は NI `.nksf` の RIFF/NIKS と `PCHK` 情報を抽出します。
- `qq_daddy_preset_inject.py` は `analyze`、`inspect`、`build-rpp`、`append-rpp`、`replace-rpp`、`inject-ardour` を提供します。

不透明な Kontakt/Battery `4KIN` 状態は、汎用オートメーションスロットから確実に合成できません。許可されたホストでプリセットを読み込み、セッションを保存して状態をキャプチャし、その状態を文書化されたオフライン操作に使用してください。`qq_daddy_prism_host.py` は外部 Prism ホストのオプション Python ラッパーで、Prism のダウンロードを提供しません。

## 独立リポジトリと v0.5 アダプター経路

目標は薄い `audio-hub-mcp` と独立した DAW アダプターです。各アダプターは CLI とスタンドアロン MCP エントリーポイントの両方を所有し、ハブなしでも実行できます。**以下の Planned は、名前を挙げたリポジトリやツールがすべて存在することを意味しません。**

| リポジトリ/ファミリー | 役割 | 現在の経路/ステータス |
| --- | --- | --- |
| `audio-hub-mcp` | 共通 HTTP/stdio MCP サーバー、`audio-hub` CLI、DAW 間オーケストレーション、分析、ワークスペースツール、アダプター検出 | 既存の兄弟リポジトリ。薄いハブと `offline|online|both` フィルターは v0.5 の範囲 |
| `qd-reaper-offline` | `.rpp` 作成/読み取り/編集/レンダーとオフラインオートメーション | Slim/アップストリーム/関連ツールからの抽出を計画 |
| `qd-reaper-online` | オプトイン ReaScript Lua mailbox、保護されたライブ制御、undo、オンラインオートメーション | アップストリーム v1.5.44 からの移植を計画 |
| `qd-ardour-offline` | `.ardour` 検査、新規セッション/populate/export CLI | 既存 Ardour ツールからの分割を計画 |
| `qd-ardour-online` | Ardour HTTP/Lua ブリッジと保護されたライブ操作 | 計画中 |
| `qd-sv2-offline` / `qd-sv2-online` | Synthesizer V 2 の保存プロジェクトツールとライブ mailbox 操作 | 分割を計画 |
| `qd-cubase-offline` | `.cpr`/`.npr` 検査、ミックスダウン、処理履歴、アレンジ、オフラインオートメーション | Cubase/アップストリームモジュールからの発展を計画 |
| `qd-cubase-online` | 将来の MIDI Remote/DirectAccess 制御 | 将来の計画で、現在の Slim 機能ではありません |
| `qd-logic-offline` | Logic 読み取り専用検査、AU 一覧、監査、メディア検証、ターゲット比較 | v0.5 で抽出を計画 |
| `qd-studio-offline` | Studio One/Fender `.song` 検査/編集/構成 | 計画中。オンライン MCU はオプション/実験的 |
| `qd-xml-session-offline` / `qd-mixer1-online` | オプションの Ableton/Bitwig/Live XML とミキサー SysEx 経路 | 後のオプション分割 |
| `qq-daddy-mcp-client` | 依存なし macOS stdio-to-HTTP/SSE クライアントブリッジ | 既存の独立クライアント。DAW ツールは所有しません |
| `plugin-index-mcp` | 独立したプラグイン/ライブラリ/プリセットインデックスと MCP ツール | 既存の専門サービス。Slim のスキャン/解析/注入統合は一部完了 |
| `audio-mcp-releases` / `qing-releases` | wheel/アーティファクト配布と統一カタログ | 配布基盤で、CLI/MCP ツールの所有者ではありません |

### オフラインとオンラインの安全契約

- **オフライン**ツールは保存済みファイルを操作し、対応する場所で copy-on-write/アトミック出力を使用します。実行中の DAW は不要ですが、未保存のセッション編集は読み取れません。
- **オンライン**ツールは、明示的に有効化したブリッジ、書き込み前の読み取り、短期 target トークン、確認、スコープ付き undo を必要とします。元の操作が成功している可能性があるため、タイムアウトを盲目的に再試行してはいけません。
- 計画された CLI 名は `audio-hub offline <daw> <action>` と `audio-hub online <daw> <action>` です。MCP 名は `<daw>_offline_<action>` と `<daw>_online_<action>` で、従来のエイリアスは移行期間のみ残ります。
- プロジェクトコンポーザーはオフラインアダプターに属します。ハブはソース書き出し、ターゲット構成、検証、明示的な損失/非対応機能レポートを調整し、無損失の汎用コンバーターを装いません。
