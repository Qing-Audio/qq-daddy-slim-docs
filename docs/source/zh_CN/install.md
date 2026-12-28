# 安装与首次启动

## 1. 选择当前实际存在的软件包

从 [qq-daddy-slim-release](https://github.com/Qing-Audio/qq-daddy-slim-release/releases) 下载构建产物，运行前先与对应的 `<资产名>.sha256` 边车文件核对。

| 平台 | 当前目录中的发布方式 | 重要状态 |
| --- | --- | --- |
| Windows x64 | `QQ-Daddy-Slim-<版本>-Windows-x64-Setup.exe` | 目录中的稳定版为 `0.3.0`；支持当前用户安装 |
| Windows x64 便携源码 | `QQ-Daddy-Slim-Windows-netinstall-x64.zip` | 已发布的 netinstall 条目目前仍引用 `v0.1.0` 资产 |
| macOS Apple 芯片 | `QQ-Daddy-Slim-macOS-netinstall-arm64.zip` | 目录目前引用 `v0.1.0` ZIP，并安装 `QQ Daddy Slim.app` |
| macOS Intel | `QQ-Daddy-Slim-macOS-netinstall-x86_64.zip` | 独立的 x86_64 ZIP；不要改用 arm64 包 |
| macOS DMG | 按架构生成 `.dmg` 属于计划中的私有发布 CI 路线 | **计划中，不是已确认的当前目录资产** |

打包脚本接受 Windows ARM64，但本文没有记录当前稳定的 Windows ARM64 目录条目。混合/Universal 架构包默认会被拒绝，除非打包者明确覆盖此保护。

## 2. Windows

### Setup.exe

1. 下载 x64 Setup.exe 及其 `.sha256` 文件。
2. 在 PowerShell 中验证哈希：

   ```powershell
   Get-FileHash .\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe -Algorithm SHA256
   Get-Content .\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe.sha256
   ```

   两段十六进制值必须完全一致。
3. 运行 Setup.exe。Inno Setup 包默认把 `QQ Daddy Slim` 放在所选程序文件目录下，支持低权限安装，并可创建桌面和开始菜单快捷方式。
4. 启动 **QQ Daddy Slim**。若尚未配置环境，使用首次打开的设置界面，或 **QQ Daddy Slim Env Setup**（`qq-daddy-slim.exe --setup`）。
5. 选择或创建 Python 3.15 环境，选择插槽，然后依次使用 **Plan**、**Install**、**Verify**。

目录中的托管静默安装参数为：

```powershell
.\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe /VERYSILENT /NORESTART
```

### Netinstall ZIP

1. 完整解压 ZIP；不要在 ZIP 预览窗口中直接运行脚本。
2. 在解压后的 `QQ-Daddy-Slim` 目录打开 PowerShell。
3. 创建环境并启动 Tk 管理器：

   ```powershell
   $venv = "$env:LOCALAPPDATA\QQ-Daddy-Slim\venv"
   .\windows\bootstrap-env.ps1 -VenvDir $venv
   .\windows\launch.ps1
   ```

`bootstrap-env.ps1` 会把 `QQ_DADDY_CORE_VENV` 和 `QQ_DADDY_VENV_PATH` 写入 `env-config.json`。解释器查找顺序为 `py -3`、`python`、`python3`；若都不可用，请安装 Python 3.15+。该脚本只创建 venv，不会自动安装全部可选音频/机器学习包；这些依赖由管理器或 CLI 计划安装。

## 3. macOS

### 已发布的按架构 netinstall ZIP

Apple 芯片选择 **arm64**，Intel 选择 **x86_64**。用边车文件校验 ZIP，完整解压后，把 `QQ Daddy Slim.app` 放入 `~/Applications`（无需 `sudo`）或其他当前用户可写的应用目录。目录中的 `app-bundle` 安装约定要求使用这个准确的 App 名称。

兼容源码检出仍可调用旧版 shell bundle 辅助脚本：

```bash
macos/install-slim.sh --variant netinstall --arch arm64 --prefix "$HOME/Applications"
```

若需新的原生构建，请使用独立的 `qq-daddy-slim-macos` 仓库，不要依赖旧版生成的 App 目录：

```bash
swift build
swift test
./scripts/build-app.sh
```

构建结果为 `dist/QQ Daddy Slim Wrapper.app`。该包装器检测官方 Python 3.15.3 与随附 Tcl/Tk，配置镜像，管理共享 venv，并启动 `qq_daddy_manager_tk.py`。

### DMG 路线

未来版本可能由私有 `qq-daddy-slim-ci` 打包仓库提供独立的 arm64 与 x86_64 `.dmg`。若该资产正式发布并进入目录，请先验证 SHA-256，再挂载 DMG，把 **QQ Daddy Slim.app** 拖入 Applications，卸载 DMG 后启动。**目前不要把这条计划中的 DMG 路线当成可下载资产。**

旧版 `netinstall/install.sh` 是 CPython 3.11 兼容安装器，支持 `--profile core|stems|full`、`--arch`、`--prefix`、`--with-models`、`--dry-run` 和 `--verify`。它与 Python 3.15 优先的原生包装器不同，仅在明确需要旧版运行时时使用。

## 4. Python 3.15 venv 与自定义位置

核心环境以 Python 3.15.3 和可用的 Tcl/Tk 为主。旧版 ONNX 或 `python-rtmidi` 依赖应放在独立的 Python 3.11 worker 中，不要为了它们降低核心环境版本。

### Windows PowerShell

```powershell
$venv = "D:\QingAudio\venvs\qq-daddy-core"
py -3.15 -m venv $venv
& "$venv\Scripts\python.exe" -m pip install -e ".\env[pitch-dsp,midi-file,daw-osc,gui-tk]"
.\windows\bootstrap-env.ps1 -VenvDir $venv
```

最后一条命令会记录已有的自定义 venv，而不会重新创建。`QQ_DADDY_CORE_PYTHON`、`QQ_DADDY_VENV_PATH`、`--venv` 和管理器路径选择器均可覆盖自动发现。分轨相关覆盖项包括 `QQ_DADDY_STEM_PYTHON`、`QQ_DADDY_STEM_ENGINE` 和 `QQ_DADDY_STEM_ROOT`。

### macOS 或 Linux shell

```bash
python3.15 -m venv /path/to/venvs/qq-daddy-core
PY=/path/to/venvs/qq-daddy-core/bin/python
"$PY" -m pip install -e './env[pitch-dsp,midi-file,daw-osc,gui-tk]'
```

若使用 `uv`，也可执行 `uv venv --python 3.15 /path/to/venvs/qq-daddy-core`。Apple 芯片的原生 CoreMIDI extra 为 `midi-coremidi`；大型 `pitch-torch` 与 `stems-torch` extra 均为可选。

## 5. Tk 管理器与 Web UI

在应用/源码目录运行：

```bash
python src/qq_daddy_manager_tk.py --venv /path/to/venvs/qq-daddy-core
python src/qq_daddy_gui.py
python src/qq_daddy_gui.py --no-browser
```

- **Tk 管理器**提供环境选择、CN 镜像控制、五个插槽选择器、Plan/Install/Verify/Test Combinations、日志、音色库/预置工具和 MCP 控制。
- **Web UI**仅监听 `127.0.0.1:8766`，不使用外部 CDN，可在浏览器中选择功能、诊断环境、配置插槽、打包以及只读检查 Ardour。POST 路由要求每次会话的 CSRF token。
- **CLI 对等接口**为 `python src/qq_daddy_manager.py status|mirrors|slots|plan|install|verify|test-matrix`。

## 6. CN 镜像策略

默认启用 CN 镜像。管理器会随机排列清华 TUNA、阿里云、USTC、腾讯云、华为云和 BFSU 组成的 PyPI 镜像池，在池内自动故障转移，最后才回退到官方 PyPI。可通过 `--no-cn` 或 GUI 控件明确使用官方上游。

| 资源 | 首选 | 回退与完整性 |
| --- | --- | --- |
| Python wheels | 随机排序的 CN PyPI 镜像池 | CN 故障转移后为 `https://pypi.org/simple` |
| Hugging Face 模型 | `https://hf-mirror.com`（`HF_ENDPOINT`） | `https://huggingface.co`；清单 SHA-256 |
| Qing Audio 模型/分轨/运行时 | 无 CN 等价物时使用 Qing Audio 公开 Release 资产 | 用户提供的本地路径/镜像；除非明确覆盖，SHA-256 默认失败即拒绝 |
| Python 安装器 | 官方 python.org 安装器或可用的可信镜像 | 官方上游；验证签名/哈希 |

镜像只改变下载位置，不改变软件包或模型许可证。下载大型或再分发权尚未确认的资源前，请阅读 [GPU 与插槽](gpu-and-slots.md)。
