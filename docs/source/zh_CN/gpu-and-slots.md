# GPU 与能力插槽

QQ Daddy Slim 将可选能力拆分为五个后端插槽。默认配置刻意保持轻量：算法音高、无分轨引擎、MIDI 文件支持、只读 Ardour XML 和标准库文件对话框。

```json
{
  "pitch": "pyin-dsp",
  "stems": "disabled",
  "midi": "mido-file",
  "daw_io": "ardour-xml",
  "gui_dnd": "tk-filedialog"
}
```

后端 ID 描述运行时适配器及依赖计划，并不保证外部可执行文件、模型、DAW 或插件已经安装。请使用管理器中的 **Plan**、**Install**、**Verify**、**Test Combinations**，或下文的 CLI 探测。

## 后端目录

### `pitch`——音频转 MIDI 与 F0 转写

| 后端 | 运行时 | Python 3.15 状态与要求 |
| --- | --- | --- |
| `pyin-dsp` | Python 3.15 进程内 | 默认；`numpy`、`scipy`、`soundfile`、`librosa`；无需 ML 权重的算法单声部 F0 |
| `torchcrepe` | Python 3.15 进程内 | `torch`、`torchaudio`、`torchcrepe`、NumPy/SciPy；可选神经单声部 F0，在支持时使用 MPS |
| `rmvpe` | Python 3.15 进程内 | `torch`、NumPy/SciPy；稳健人声 F0 选择，仍需探测模型/运行时可用性 |
| `coreml-pitch` | 外部原生 CLI | Apple 芯片 CoreML 路线；需要 `QQ_DADDY_COREML_PITCH_BIN` 或受管理的 `qq-pitch-coreml` 可执行文件 |
| `basic-pitch-onnx` | 隔离 Python 3.11 子进程 | **已弃用的兼容路线**，使用 `onnxruntime` 和外部 `nmp.onnx` |
| `concert-notes-onnx` | 隔离 Python 3.11 子进程 | **已弃用的兼容路线**，使用 `onnxruntime` 和外部 `concert-notes.onnx` |
| `disabled` | 无 | 不安装音高转写依赖 |

`fcpe`/`torchfcpe`、`yourmt3+`/`mt3`、`onnx2torch`、OpenVINO 和 `tract` 仅作为 Python 3.15 候选方案研究，**尚未实现为插槽适配器**，不能当作已注册后端选择。

### `stems`——音源分离

| 后端 | 运行时 | Python 3.15 状态与要求 |
| --- | --- | --- |
| `demucs-torch` | Python 3.15 进程内 | Demucs 4.1+ 与 PyTorch/torchaudio；不需要旧版 `diffq` |
| `msst-torch` | Python 3.15 进程内 | PyTorch/torchaudio 加 MSST 支持包和单独获取的 checkpoint |
| `audio-separator-subproc` | 隔离 Python 3.11 子进程 | 旧版完整分轨栈；依赖较大，并需外部 worker/模型 |
| `onnx-stems-subproc` | 隔离 Python 3.11 子进程 | **已弃用**的 ONNX worker 路线；需要旧版运行时和资源 |
| `disabled` | 无 | 默认；不下载分轨运行时或模型 |

`qq_daddy_stem_io.py` 提供通用 WAV/MP3 边界、RF64 大小处理、输出验证、协作取消和防碰撞发布。它调用已安装的分轨目录/引擎，本身不是捆绑的分离模型。

### `midi`——文件与实时端口 I/O

| 后端 | 运行时 | Python 3.15 状态与要求 |
| --- | --- | --- |
| `mido-file` | Python 3.15 进程内 | 默认；纯 Python MIDI 文件/消息处理 |
| `coremidi-native` | Python 3.15 进程内 | macOS 上使用 `mido` 和 `pyobjc-framework-CoreMIDI`；原生实时 MIDI 端口 |
| `rtmidi2` | 隔离 Python 3.11 子进程 | 验证矩阵中没有 Python 3.15 wheel；仅通过旧版隔离使用 |
| `python-rtmidi-subproc` | 隔离 Python 3.11 子进程 | Python 3.15 wheel 不可用时使用的旧版实时 MIDI 路线 |
| `disabled` | 无 | 不使用 MIDI 后端 |

标准库 `qq_daddy_midi_edit.py` 检查/编辑器不依赖可选的 `mido` 插槽包。

### `daw_io`——工程/会话集成

| 后端 | 运行时 | Python 3.15 状态与要求 |
| --- | --- | --- |
| `ardour-xml` | Python 3.15 进程内 | 默认；仅用标准库只读检查 `.ardour` XML |
| `reaper-rpp` | Python 3.15 进程内 | 标准库 `.rpp` 文本解析器；离线编辑/渲染由独立模块提供 |
| `osc-bridge` | Python 3.15 进程内 | `python-osc` UDP bridge；并不证明每个 DAW 都支持实时写入 |
| `disabled` | 无 | 禁用 DAW 集成 |

`daw_io` 支持多选，例如 Ardour XML 与 REAPER RPP 可同时启用。空选择会归一化为 `disabled`。

### `gui_dnd`——桌面/浏览器文件输入

| 后端 | 运行时 | Python 3.15 状态与要求 |
| --- | --- | --- |
| `tk-filedialog` | Python 3.15 进程内 | 默认；使用解释器随附 Tcl/Tk 的标准库 Tk/ttk 文件对话框 |
| `tkinterdnd2` | Python 3.15 进程内 | `tkinterdnd2>=0.7.0`；已在 Tk 9.1/tkdnd 2.10.3 上验证原生拖放 |
| `web-upload` | Python 3.15 进程内 | 使用标准库 HTTP 的 localhost Web UI；无外部 CDN |
| `disabled` | 无 | 仅 headless CLI/MCP |

## 预设与验证

| 预设 | 主要选择 |
| --- | --- |
| `py315-minimal` | 禁用音高/分轨/MIDI，Ardour XML，Tk 文件对话框 |
| `py315-dsp` | pYIN，无分轨，mido，Ardour XML，Tk 文件对话框 |
| `py315-full-torch` | TorchCREPE，MSST，mido，Ardour XML，Tk 文件对话框 |
| `hybrid-apple-silicon` | CoreML 音高 CLI，MSST，CoreMIDI，Ardour XML，Tk 文件对话框 |
| `legacy-py311-onnx` | 已弃用 Basic Pitch ONNX、旧版 audio-separator、旧版 rtmidi、Ardour XML、tkinterdnd2 |

```bash
python src/qq_daddy_manager.py slots --preset py315-dsp
python src/qq_daddy_manager.py plan --preset py315-dsp
python src/qq_daddy_manager.py slots --preset py315-dsp --probe
python src/qq_daddy_manager.py test-matrix --no-probe
python src/qq_daddy_manager.py verify --preset py315-dsp
```

结构验证成功只表示 ID 和组合已知。运行时探测还会检查解释器导入、所需原生 CLI 和模型路径。只需离线结构检查时，可使用 `--no-probe`。

## Python 3.15 核心与隔离 Python 3.11

请保持这些环境彼此隔离：

| 环境 | 用途 | 规则 |
| --- | --- | --- |
| Python 3.15.3 核心 | Tk/Web 管理器、标准库工具、DSP、原生 PyTorch/MPS/CoreMIDI 后端 | 主宿主；使用带可用 Tcl/Tk 的官方 Python |
| Python 3.11 旧版 worker | 旧 ONNX、rtmidi 或 audio-separator 依赖 | 可选兼容子进程，不作为核心 venv |
| 独立 MCP 环境 | `audio-hub-mcp` 和独立 MCP 依赖 | 使用自己支持的 Python/ABI；通过 stdio/HTTP/CLI 通信，不混用 site-packages |

已验证的兼容性工作没有找到 `onnxruntime`、`python-rtmidi` 或旧版 `diffq` 的 Python 3.15 wheel，因此：

- **ONNX Runtime 在 Slim 核心中已弃用。**不要尝试在 Python 3.15 宿主中静默编译。
- 按场景优先选择 pYIN、TorchCREPE、Demucs、MSST、CoreML 或 mido/CoreMIDI。
- 仅当某个准确的旧模型/工作流确有需要，且资源与许可证可用时，才使用 Python 3.11 子进程。
- `onnx2torch`、OpenVINO 和 `tract` 是迁移候选而非已完成适配器。替换旧后端前，必须逐模型测试数值一致性。

常用覆盖项包括 `QQ_DADDY_CORE_PYTHON`、`QQ_DADDY_STEM_PYTHON`、`QQ_DADDY_STEM_ENGINE`、`QQ_DADDY_VENV_PATH` 和 `QQ_DADDY_STEM_ROOT`。在支持的位置，旧版 `QQ_DADDY_PITCH_MODEL`、`QQ_DADDY_DRUM_MODEL`、`QQ_DADDY_DRUM6_MODEL`、`QQ_DADDY_SONG_MODELS` 可指定明确的模型路径。

## GPU 与持久资源仓库

| 仓库 | 内容 | GPU/运行时指导 |
| --- | --- | --- |
| `qq-daddy-models` | 模型清单和按需资源，例如 `concert-notes.onnx`、`nmp.onnx` 与分轨 checkpoint 引用 | 模型不捆绑在 Slim 中；优先使用已固定的 CN/HF 镜像并验证完整 SHA-256 |
| `qq-daddy-stems` | `worker-arm64`、`worker-x86_64`、分轨运行时清单和引擎包 | 匹配 worker 架构和引擎；worker 与运行时均为独立下载 |
| `qq-daddy-runtimes` | Windows 可选 CUDA/cuDNN 包、CI Python 输入、SDK 引用、可选 wheel | CUDA/cuDNN 为可选外部资源；不要复制进核心应用包 |
| `qq-daddy-slim` | 应用、后端注册表、环境解析器、分轨 I/O 边界 | 不承诺每个后端都支持 GPU 加速 |

在 Apple 芯片上，原生 PyTorch 构建可为受支持的 TorchCREPE/Demucs/MSST 操作使用 **MPS**。在 Windows 上，CUDA 与 cuDNN 版本必须匹配所选 PyTorch/引擎构建和 GPU 驱动。受支持的引擎可回退到 CPU。GPU 可用并不会免除模型兼容性、内存或许可证检查。

## 许可证与来源

许可证按源文件和资源分别适用，不会根据仓库名称或下载镜像自动继承。

- `src/qq_daddy_stem_io.py` 派生自固定提交 `cbba6dc` 的 QQ-Daddy v1.5.44，并带有 `LicenseRef-Qing-Audio-NC-Source-Share-1.0`。`docs/provenance.md` 记录来源和修改声明。
- Qing Audio 非商业源码共享许可证 1.0 禁止商业使用，并包含对应源码、署名/修改声明和相同方式共享要求；它不是 OSI 认可的开源许可证。
- Slim 源码检出的来源文档说明，是否添加根许可证仍由所有者决定。不要依据文档模板把全部 Slim 代码标为 MIT、BSD、GPL 或 Apache。
- 模型权重、采样音色库、DAW/插件二进制、SDK、CUDA/cuDNN 和其他第三方组件保留各自条款。部分模型的再分发权仍需确认；不要捆绑或重新发布未验证的权重。
- 本手册 Furo 模板附带的 BSD 许可证仅覆盖其中标明的模板，**不会**重新许可 QQ-Daddy 派生应用代码或第三方模型。

分发派生适配器或发布包前，请记录源提交/标签，保留所需声明与对应源码，单独分类第三方内容；若来源或再分发权不清楚，应停止并请所有者确认。
