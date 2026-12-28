# GPU と機能スロット

QQ Daddy Slim はオプション機能を 5 つのバックエンドスロットに分離しています。既定値は意図的に小さく、アルゴリズムによるピッチ、ステムエンジンなし、MIDI ファイル対応、読み取り専用 Ardour XML、標準ライブラリのファイルダイアログです。

```json
{
  "pitch": "pyin-dsp",
  "stems": "disabled",
  "midi": "mido-file",
  "daw_io": "ardour-xml",
  "gui_dnd": "tk-filedialog"
}
```

バックエンド ID はランタイムアダプターと依存計画を表し、外部実行ファイル、モデル、DAW、プラグインのインストールを保証しません。Manager の **Plan**、**Install**、**Verify**、**Test Combinations**、または以下の CLI プローブを使用してください。

## バックエンドカタログ

### `pitch` — 音声から MIDI への変換と F0 転写

| バックエンド | ランタイム | Python 3.15 のステータスと要件 |
| --- | --- | --- |
| `pyin-dsp` | Python 3.15 プロセス内 | 既定。`numpy`、`scipy`、`soundfile`、`librosa`。ML 重みを使わないアルゴリズム式モノフォニック F0 |
| `torchcrepe` | Python 3.15 プロセス内 | `torch`、`torchaudio`、`torchcrepe`、NumPy/SciPy。オプションのニューラルモノフォニック F0 で、対応時は MPS を利用 |
| `rmvpe` | Python 3.15 プロセス内 | `torch`、NumPy/SciPy。堅牢なボーカル F0 の選択で、モデル/ランタイムの可用性プローブが必要 |
| `coreml-pitch` | 外部ネイティブ CLI | Apple silicon CoreML 経路。`QQ_DADDY_COREML_PITCH_BIN` または管理された `qq-pitch-coreml` 実行ファイルが必要 |
| `basic-pitch-onnx` | 分離された Python 3.11 サブプロセス | **非推奨の互換経路**。`onnxruntime` と外部 `nmp.onnx` を使用 |
| `concert-notes-onnx` | 分離された Python 3.11 サブプロセス | **非推奨の互換経路**。`onnxruntime` と外部 `concert-notes.onnx` を使用 |
| `disabled` | なし | ピッチ転写依存関係を導入しません |

`fcpe`/`torchfcpe`、`yourmt3+`/`mt3`、`onnx2torch`、OpenVINO、`tract` は Python 3.15 候補として調査されていますが、**実装済みスロットアダプターではありません**。登録済みバックエンドのように選択しないでください。

### `stems` — ソース分離

| バックエンド | ランタイム | Python 3.15 のステータスと要件 |
| --- | --- | --- |
| `demucs-torch` | Python 3.15 プロセス内 | Demucs 4.1+ と PyTorch/torchaudio。従来の `diffq` は不要 |
| `msst-torch` | Python 3.15 プロセス内 | PyTorch/torchaudio、MSST サポートパッケージ、個別取得したチェックポイントが必要 |
| `audio-separator-subproc` | 分離された Python 3.11 サブプロセス | 従来の完全なステムスタック。大きな依存関係と外部ワーカー/モデルが必要 |
| `onnx-stems-subproc` | 分離された Python 3.11 サブプロセス | **非推奨**の ONNX ワーカー経路。従来のランタイムとアセットが必要 |
| `disabled` | なし | 既定。ステムランタイムやモデルをダウンロードしません |

`qq_daddy_stem_io.py` は共通 WAV/MP3 境界、RF64 サイズ処理、出力検証、協調キャンセル、衝突回避付き公開を提供します。インストール済みステムカタログ/エンジンを呼び出すもので、それ自体は同梱分離モデルではありません。

### `midi` — ファイルとライブポート I/O

| バックエンド | ランタイム | Python 3.15 のステータスと要件 |
| --- | --- | --- |
| `mido-file` | Python 3.15 プロセス内 | 既定。Pure Python の MIDI ファイル/メッセージ処理 |
| `coremidi-native` | Python 3.15 プロセス内 | macOS で `mido` と `pyobjc-framework-CoreMIDI` を使用するネイティブライブ MIDI ポート |
| `rtmidi2` | 分離された Python 3.11 サブプロセス | 検証済みマトリックスに Python 3.15 wheel はなく、従来の分離環境でのみ使用 |
| `python-rtmidi-subproc` | 分離された Python 3.11 サブプロセス | Python 3.15 wheel がない場合の従来のライブ MIDI 経路 |
| `disabled` | なし | MIDI バックエンドを使用しません |

標準ライブラリの `qq_daddy_midi_edit.py` 検査/エディターは、オプションの `mido` スロット依存関係なしで動作します。

### `daw_io` — プロジェクト/セッション統合

| バックエンド | ランタイム | Python 3.15 のステータスと要件 |
| --- | --- | --- |
| `ardour-xml` | Python 3.15 プロセス内 | 既定。標準ライブラリのみの読み取り専用 `.ardour` XML 検査 |
| `reaper-rpp` | Python 3.15 プロセス内 | 標準ライブラリ `.rpp` テキストパーサー。オフライン編集/レンダーは別モジュールが提供 |
| `osc-bridge` | Python 3.15 プロセス内 | `python-osc` UDP ブリッジ。すべての DAW でライブ書き込みできることを意味しません |
| `disabled` | なし | DAW 統合を無効化 |

`daw_io` は複数選択に対応し、Ardour XML と REAPER RPP を共存させられます。空の選択は `disabled` に正規化されます。

### `gui_dnd` — デスクトップ/ブラウザーのファイル入力

| バックエンド | ランタイム | Python 3.15 のステータスと要件 |
| --- | --- | --- |
| `tk-filedialog` | Python 3.15 プロセス内 | 既定。インタープリター同梱 Tcl/Tk を使う標準ライブラリ Tk/ttk ファイルダイアログ |
| `tkinterdnd2` | Python 3.15 プロセス内 | `tkinterdnd2>=0.7.0`。Tk 9.1/tkdnd 2.10.3 でネイティブドラッグ＆ドロップを検証済み |
| `web-upload` | Python 3.15 プロセス内 | 標準ライブラリ HTTP を使う localhost Web UI。外部 CDN なし |
| `disabled` | なし | ヘッドレス CLI/MCP のみ |

## プリセットと検証

| プリセット | 主な選択 |
| --- | --- |
| `py315-minimal` | ピッチ/ステム/MIDI なし、Ardour XML、Tk ファイルダイアログ |
| `py315-dsp` | pYIN、ステムなし、mido、Ardour XML、Tk ファイルダイアログ |
| `py315-full-torch` | TorchCREPE、MSST、mido、Ardour XML、Tk ファイルダイアログ |
| `hybrid-apple-silicon` | CoreML ピッチ CLI、MSST、CoreMIDI、Ardour XML、Tk ファイルダイアログ |
| `legacy-py311-onnx` | 非推奨 Basic Pitch ONNX、従来の audio-separator、従来の rtmidi、Ardour XML、tkinterdnd2 |

```bash
python src/qq_daddy_manager.py slots --preset py315-dsp
python src/qq_daddy_manager.py plan --preset py315-dsp
python src/qq_daddy_manager.py slots --preset py315-dsp --probe
python src/qq_daddy_manager.py test-matrix --no-probe
python src/qq_daddy_manager.py verify --preset py315-dsp
```

スキーマ検証の成功は ID と組み合わせが既知であることだけを示します。ランタイムプローブは、インタープリターのインポート、必要なネイティブ CLI、モデルパスも確認します。オフラインの構造確認だけが必要な場合は `--no-probe` を使用してください。

## Python 3.15 コアと分離された Python 3.11

次の環境は分離して維持してください。

| 環境 | 用途 | ルール |
| --- | --- | --- |
| Python 3.15.3 コア | Tk/Web Manager、標準ライブラリツール、DSP、ネイティブ PyTorch/MPS/CoreMIDI | プライマリホスト。動作する Tcl/Tk を含む公式 Python を使用 |
| Python 3.11 レガシーワーカー | 従来の ONNX、rtmidi、audio-separator 依存関係 | オプションの互換サブプロセスで、コア venv ではありません |
| 独立した MCP 環境 | `audio-hub-mcp` と兄弟 MCP 依存関係 | 独自の対応 Python/ABI を維持し、site-packages を混ぜず stdio/HTTP/CLI で通信 |

検証済みの互換性調査では、`onnxruntime`、`python-rtmidi`、従来の `diffq` に Python 3.15 wheel が見つかりませんでした。そのため、次の方針を取ります。

- **Slim コアの ONNX Runtime は非推奨です。** Python 3.15 ホストで暗黙にコンパイルしないでください。
- 用途に応じて pYIN、TorchCREPE、Demucs、MSST、CoreML、mido/CoreMIDI を優先します。
- 正確なレガシーモデル/ワークフローが必要で、アセットとライセンスが利用できる場合のみ Python 3.11 サブプロセスを使用します。
- `onnx2torch`、OpenVINO、`tract` は移行候補で、完成したアダプターではありません。レガシーバックエンドを置き換える前に、モデルごとの数値一致を検証する必要があります。

主な上書き変数は `QQ_DADDY_CORE_PYTHON`、`QQ_DADDY_STEM_PYTHON`、`QQ_DADDY_STEM_ENGINE`、`QQ_DADDY_VENV_PATH`、`QQ_DADDY_STEM_ROOT` です。対応する場所では、従来の `QQ_DADDY_PITCH_MODEL`、`QQ_DADDY_DRUM_MODEL`、`QQ_DADDY_DRUM6_MODEL`、`QQ_DADDY_SONG_MODELS` で明示的なモデルパスを指定できます。

## GPU と永続アセットリポジトリ

| リポジトリ | 内容 | GPU/ランタイムガイド |
| --- | --- | --- |
| `qq-daddy-models` | `concert-notes.onnx`、`nmp.onnx`、ステムチェックポイント参照などのモデルマニフェストとオンデマンドアセット | モデルは Slim に同梱しません。固定された CN/HF ミラーを優先し、完全な SHA-256 を検証 |
| `qq-daddy-stems` | `worker-arm64`、`worker-x86_64`、ステムランタイムマニフェスト、エンジンパッケージ | ワーカーのアーキテクチャとエンジンを一致させ、ワーカーとランタイムを個別に取得 |
| `qq-daddy-runtimes` | Windows 用オプション CUDA/cuDNN、CI Python 入力、SDK 参照、オプション wheel | CUDA/cuDNN は外部オプションで、コアアプリパッケージにコピーしません |
| `qq-daddy-slim` | アプリ、バックエンドレジストリ、環境リゾルバー、ステム I/O 境界 | すべてのバックエンドが GPU 加速に対応するとは保証しません |

Apple silicon では、ネイティブ PyTorch ビルドが対応する TorchCREPE/Demucs/MSST 処理に **MPS** を使用できます。Windows では CUDA と cuDNN のバージョンを、選択した PyTorch/エンジンビルドと GPU ドライバーに一致させる必要があります。対応エンジンでは CPU へのフォールバックも有効です。GPU が利用できても、モデル互換性、メモリ、ライセンスの確認は不要になりません。

## ライセンスと来歴

ライセンスはソースファイルとアセットごとに適用され、リポジトリ名やダウンロードミラーから自動的に継承されません。

- `src/qq_daddy_stem_io.py` は固定コミット `cbba6dc` の QQ-Daddy v1.5.44 から派生し、`LicenseRef-Qing-Audio-NC-Source-Share-1.0` を持ちます。`docs/provenance.md` にソースと変更通知が記録されています。
- Qing Audio Non-Commercial Source-Share License 1.0 は商用利用を禁止し、対応ソース、帰属/変更通知、共有継承の要件を含みます。OSI 承認のオープンソースライセンスではありません。
- Slim ソースチェックアウトの来歴文書では、ルートライセンスの追加は所有者の決定事項とされています。ドキュメントテンプレートに基づいて Slim コード全体を MIT、BSD、GPL、Apache と表示しないでください。
- モデルの重み、サンプルライブラリ、DAW/プラグインバイナリ、SDK、CUDA/cuDNN、その他のサードパーティコンポーネントには独自の条件があります。一部のモデルは再配布権の確認が必要で、未検証の重みを同梱または再公開しないでください。
- このマニュアルの Furo テンプレートに含まれる BSD ライセンスは、そこで特定されたテンプレートを対象とし、QQ-Daddy 派生アプリコードやサードパーティモデルを再ライセンス**しません**。

派生アダプターやリリースを配布する前に、ソースコミット/タグを記録し、必要な通知と対応ソースを保持し、サードパーティコンテンツを個別に分類してください。来歴または再配布権が不明な場合は停止して所有者に確認してください。
