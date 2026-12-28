# インストールと初回起動

## 1. 現在利用できるパッケージの選択

[qq-daddy-slim-release](https://github.com/Qing-Audio/qq-daddy-slim-release/releases) からアーティファクトをダウンロードし、実行前に対応する `<asset>.sha256` サイドカーと照合してください。

| プラットフォーム | 現在のカタログ経路 | 重要なステータス |
| --- | --- | --- |
| Windows x64 | `QQ-Daddy-Slim-<version>-Windows-x64-Setup.exe` | カタログの安定版は `0.3.0`。ユーザー単位のインストールに対応 |
| Windows x64 ポータブルソース | `QQ-Daddy-Slim-Windows-netinstall-x64.zip` | 公開済み netinstall 項目は現在も `v0.1.0` アセットを参照 |
| macOS Apple silicon | `QQ-Daddy-Slim-macOS-netinstall-arm64.zip` | カタログは現在 `v0.1.0` ZIP を参照し、`QQ Daddy Slim.app` をインストール |
| macOS Intel | `QQ-Daddy-Slim-macOS-netinstall-x86_64.zip` | 独立した x86_64 ZIP。arm64 パッケージで代用しないこと |
| macOS DMG | アーキテクチャ別 `.dmg` は計画中のプライベートリリース CI 経路 | **計画中であり、現在のカタログで確認できるアーティファクトではありません** |

パッケージングスクリプトは Windows ARM64 を受け付けますが、現在安定版として記録された Windows ARM64 カタログ項目はありません。混合/Universal アーキテクチャパッケージは、パッケージ担当者が明示的に上書きしない限り拒否されます。

## 2. Windows

### Setup.exe

1. x64 Setup.exe と `.sha256` ファイルをダウンロードします。
2. PowerShell でハッシュを検証します。

   ```powershell
   Get-FileHash .\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe -Algorithm SHA256
   Get-Content .\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe.sha256
   ```

   16 進数の値が完全に一致する必要があります。
3. Setup.exe を実行します。Inno Setup パッケージは選択したプログラムファイル配下の `QQ Daddy Slim` を既定とし、低権限インストールとデスクトップ/スタートメニューのショートカットをサポートします。
4. **QQ Daddy Slim** を起動します。環境未設定の場合は、初回セットアップ画面または **QQ Daddy Slim Env Setup**（`qq-daddy-slim.exe --setup`）を使用します。
5. Python 3.15 環境を選択または作成し、スロットを選んで **Plan**、**Install**、**Verify** を実行します。

カタログが使用する自動サイレントインストールは次のとおりです。

```powershell
.\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe /VERYSILENT /NORESTART
```

### Netinstall ZIP

1. ZIP を完全に展開します。ZIP プレビュー内からスクリプトを実行しないでください。
2. 展開した `QQ-Daddy-Slim` ディレクトリで PowerShell を開きます。
3. 環境を作成して Tk Manager を起動します。

   ```powershell
   $venv = "$env:LOCALAPPDATA\QQ-Daddy-Slim\venv"
   .\windows\bootstrap-env.ps1 -VenvDir $venv
   .\windows\launch.ps1
   ```

`bootstrap-env.ps1` は `QQ_DADDY_CORE_VENV` と `QQ_DADDY_VENV_PATH` を `env-config.json` に書き込みます。`py -3`、`python`、`python3` の順に検索するため、いずれもない場合は Python 3.15+ をインストールしてください。このスクリプトは venv を作成しますが、オプションの音声/ML パッケージをすべてインストールするわけではありません。それらは Manager または CLI プランで導入します。

## 3. macOS

### 公開済みのアーキテクチャ別 netinstall ZIP

Apple silicon では **arm64**、Intel では **x86_64** を選びます。サイドカーで ZIP を検証して完全に展開し、`QQ Daddy Slim.app` を `~/Applications`（`sudo` 不要）または書き込み可能なアプリケーションフォルダーへ配置します。カタログの `app-bundle` インストール契約は、この正確なアプリ名を想定しています。

互換性のあるソースチェックアウトでは、従来のシェルバンドルヘルパーも利用できます。

```bash
macos/install-slim.sh --variant netinstall --arch arm64 --prefix "$HOME/Applications"
```

新しいネイティブビルドには、従来の生成済みアプリディレクトリではなく、専用の `qq-daddy-slim-macos` リポジトリを使用します。

```bash
swift build
swift test
./scripts/build-app.sh
```

出力は `dist/QQ Daddy Slim Wrapper.app` です。このラッパーは公式 Python 3.15.3 と同梱 Tcl/Tk を検出し、ミラーを設定して共有 venv を管理し、`qq_daddy_manager_tk.py` を起動します。

### DMG 経路

将来のリリースでは、プライベートな `qq-daddy-slim-ci` パッケージングリポジトリから arm64 と x86_64 の `.dmg` が個別に提供される可能性があります。そのアーティファクトが公開されカタログに登録された場合は、SHA-256 を検証して DMG をマウントし、**QQ Daddy Slim.app** を Applications へドラッグして、DMG をアンマウントしてから起動します。**現時点で、この計画中の DMG 経路を利用可能なダウンロードとみなさないでください。**

従来の `netinstall/install.sh` は CPython 3.11 互換インストーラーで、`--profile core|stems|full`、`--arch`、`--prefix`、`--with-models`、`--dry-run`、`--verify` をサポートします。これは Python 3.15 優先のネイティブラッパーとは別物なので、従来のランタイムが必要な場合だけ使用してください。

## 4. Python 3.15 venv とカスタムパス

プライマリのコア環境は Python 3.15.3 と動作する Tcl/Tk です。レガシーな ONNX や `python-rtmidi` 依存関係は、コアをダウングレードせず、分離した Python 3.11 ワーカーへ配置してください。

### Windows PowerShell

```powershell
$venv = "D:\QingAudio\venvs\qq-daddy-core"
py -3.15 -m venv $venv
& "$venv\Scripts\python.exe" -m pip install -e ".\env[pitch-dsp,midi-file,daw-osc,gui-tk]"
.\windows\bootstrap-env.ps1 -VenvDir $venv
```

最後のコマンドは既存のカスタム venv を再作成せずに登録します。`QQ_DADDY_CORE_PYTHON`、`QQ_DADDY_VENV_PATH`、`--venv`、Manager のパス選択で自動検出を上書きできます。ステム用には `QQ_DADDY_STEM_PYTHON`、`QQ_DADDY_STEM_ENGINE`、`QQ_DADDY_STEM_ROOT` があります。

### macOS または Linux シェル

```bash
python3.15 -m venv /path/to/venvs/qq-daddy-core
PY=/path/to/venvs/qq-daddy-core/bin/python
"$PY" -m pip install -e './env[pitch-dsp,midi-file,daw-osc,gui-tk]'
```

`uv` を使う場合は `uv venv --python 3.15 /path/to/venvs/qq-daddy-core` も利用できます。Apple silicon のネイティブ CoreMIDI extra は `midi-coremidi` です。大容量の `pitch-torch` と `stems-torch` はオプションです。

## 5. Tk Manager と Web UI

アプリ/ソースディレクトリで次を実行します。

```bash
python src/qq_daddy_manager_tk.py --venv /path/to/venvs/qq-daddy-core
python src/qq_daddy_gui.py
python src/qq_daddy_gui.py --no-browser
```

- **Tk Manager** は環境選択、CN ミラー、5 つのスロット、Plan/Install/Verify/Test Combinations、ログ、ライブラリ/プリセットツール、MCP コントロールを提供します。
- **Web UI** は `127.0.0.1:8766` のみで待ち受け、外部 CDN を使わず、機能選択、環境診断、スロット、パッケージング、読み取り専用 Ardour 検査をブラウザーで行えます。POST ルートにはセッションごとの CSRF トークンが必要です。
- **CLI の同等機能** は `python src/qq_daddy_manager.py status|mirrors|slots|plan|install|verify|test-matrix` です。

## 6. CN ミラーポリシー

CN ミラーは既定で有効です。Manager は Tsinghua TUNA、Aliyun、USTC、Tencent Cloud、Huawei Cloud、BFSU の PyPI プールをシャッフルし、プール内でフェイルオーバーしてから公式 PyPI に戻ります。`--no-cn` または GUI で公式アップストリームを明示的に選択できます。

| リソース | 第一選択 | フォールバックと整合性 |
| --- | --- | --- |
| Python wheels | ランダム化した CN PyPI プール | CN フェイルオーバー後に `https://pypi.org/simple` |
| Hugging Face モデル | `https://hf-mirror.com`（`HF_ENDPOINT`） | `https://huggingface.co`。マニフェスト SHA-256 |
| Qing Audio モデル/ステム/ランタイム | CN に相当物がない場合は Qing Audio の公開 Release アセット | ユーザー指定のローカルパス/ミラー。明示的に上書きしない限り SHA-256 は fail-closed |
| Python インストーラー | 公式 python.org または利用可能な信頼できるミラー | 公式アップストリーム。署名/ハッシュを検証 |

ミラーはダウンロード元を変えるだけで、パッケージやモデルのライセンスを変えるものではありません。大容量または再配布条件が未確認のアセットを取得する前に [GPU とスロット](gpu-and-slots.md) を確認してください。
