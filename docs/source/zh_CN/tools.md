# MCP 与 CLI 工具

## 本地 Slim MCP 服务器

`src/qq_daddy_mcp.py` 是纯标准库 JSON-RPC 2.0 stdio 服务器，实现 MCP 协议 `2024-11-05`，目前公开 **21 个工具**。大多数工具为只读或规划操作；`reaper_create_rpp` 会写入新工程，`reaper_render_cli` 会启动本机已安装的 REAPER 进程。

客户端配置应使用本机安装路径，不要复制其他用户机器上的硬编码目录：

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

仅在诊断 stdio 时直接运行服务器；它从标准输入读取 JSON-RPC 消息：

```bash
python src/qq_daddy_mcp.py --workspace /path/to/audio-workspace
```

### 环境、功能与插槽

| MCP 工具 | 用途 |
| --- | --- |
| `features_list` | 列出可选功能、依赖、按架构大小和校验状态 |
| `features_plan` | 解析具有传递依赖的功能下载计划，默认使用 CN 镜像 |
| `env_status` | 报告解析后的核心/分轨 Python、工作区 venv 和持久资源路径 |
| `pitch_backends` | 列出并探测音高 provider，可指定优先选择 |
| `manager_status` | 检查共享 Python 3.15 环境和已保存的管理器状态 |
| `manager_plan` | 构建插槽/配置依赖计划与随机镜像故障转移链 |
| `manager_slots` | 列出、验证或探测五个能力插槽 |
| `manager_test_matrix` | 验证内置插槽预设，并可探测实际运行时可用性 |

### 工程、DAW、MIDI 与缩混检查

| MCP 工具 | 用途 |
| --- | --- |
| `project_formats` | 列出 project-api 适配器及其声明的读/写状态 |
| `daw_detect` | 检测一个工程格式，或列出全部 13 个注册项 |
| `project_diagnose` | 执行允许列表内、仅聚合的诊断和 SHA-256 一致性检查 |
| `mixdown_inspect` | 检查已保存缩混计划的总线/布局、插入、RIFF 与安全阻塞项 |
| `ardour_inspect` | 只读解析 `.ardour` XML 会话 |
| `reaper_inspect` | 只读检查 `.rpp` 速度、轨道、FX、item、标记与区段 |
| `midi_inspect` | 只读检查 SMF 结构、速度图、轨道与音符数量 |
| `xml_session_inspect` | 只读检查受支持的 `.als`、`.dawproject`、`.ardour` 和 `.xml` XML 会话 |
| `cpr_inspect` | 只读检查 Cubase/Nuendo `.cpr`/`.npr` 的 RIF2/RIFX 时序、轨道和事件数量 |

### REAPER 输出与预置规划

| MCP 工具 | 用途 | 副作用 |
| --- | --- | --- |
| `reaper_create_rpp` | 创建可渲染 `.rpp`，包含轨道、MIDI/WAV item、标记、发送、FX chunk 与渲染范围 | 写入指定输出文件并报告标签/chunk 检查 |
| `reaper_render_cli` | 执行 `reaper.exe -renderproject`，验证非空 WAV 并标记静音 | 启动本地 REAPER 子进程并写入渲染音频 |
| `komplete_preset_parse` | 解析 NI/VST 预置元数据或捕获状态，说明不透明 Kontakt/Battery payload | 只读；可能要求先在宿主中捕获状态 |
| `preset_inject_plan` | 分析捕获的 NI 状态，或在离线 REAPER/Ardour 注入前检查单个来源 | 规划/只读；实际注入由 CLI 模块提供 |

本地 MCP 服务器并未把每个 CLI 编辑器都公开为 MCP 工具。特别是 Ableton/Studio One 精细编辑、通用 MIDI 编辑和实际预置注入，应使用 CLI。

## 命令行接口

以下命令均在 `qq-daddy-slim` 源码/应用目录中运行，并应使用目标 Python 环境。

### 管理器、插槽与 MCP 控制

```bash
python src/qq_daddy_manager.py status
python src/qq_daddy_manager.py mirrors
python src/qq_daddy_manager.py slots --preset py315-dsp
python src/qq_daddy_manager.py plan --preset py315-dsp
python src/qq_daddy_manager.py install --preset py315-dsp --dry-run
python src/qq_daddy_manager.py verify --preset py315-dsp
python src/qq_daddy_manager.py test-matrix --no-probe
```

全局 `--venv` 选择自定义环境。`slots --set pitch=torchcrepe` 等覆盖项可修改单个后端；`daw_io` 也支持多选。若存在独立的 Swift 包装器仓库，`macos-wrapper status|build|test|launch` 可对其进行管理。

```bash
python src/qq_daddy_slots.py list
python src/qq_daddy_slots.py validate --preset py315-dsp
python src/qq_daddy_slots.py probe --preset py315-dsp --python /path/to/venv/bin/python
python src/qq_daddy_slots.py test-matrix --no-probe
```

`audio-hub-mcp` 进程控制器提供 `status`、`start`、`stop` 和 `config`：

```bash
python src/qq_daddy_mcp_control.py status
python src/qq_daddy_mcp_control.py start --workspace /path/to/audio-workspace
python src/qq_daddy_mcp_control.py config
python src/qq_daddy_mcp_control.py stop
```

默认 HTTP 目标为 `127.0.0.1:4830`，应尽可能保持 loopback。macOS 客户端优先使用 SSH 端口转发，不要把服务器暴露到 LAN；认证 token 应通过受保护的环境变量/配置机制传递，绝不能写入手册或提交到仓库。

### 工程与离线格式工具

```bash
# 可扩展工程 API：支持 Ardour 读取，未实现格式返回明确 stub
python src/qq_daddy_project_api.py transfer_formats
python src/qq_daddy_project_api.py summary --path /path/to/session.ardour
python src/qq_daddy_project_api.py query --path /path/to/session.ardour --section routes

# Ableton：inspect、set-tempo、rename-track（编辑默认 dry-run）
python src/qq_daddy_ableton.py inspect /path/to/set.als
python src/qq_daddy_ableton.py set-tempo /path/to/set.als 120 --out /path/to/copy.als --apply

# Studio One：检查与安全复制 rename-track
python src/qq_daddy_studio_song.py inspect /path/to/project.song
python src/qq_daddy_studio_song.py rename-track /path/to/project.song Old New --out /path/to/copy.song --apply

# REAPER：安全速度/轨名编辑与 FX/标记检查
python src/qq_daddy_reaper_edit.py set-tempo /path/to/project.rpp 120 --out /path/to/copy.rpp --apply
python src/qq_daddy_reaper_edit.py rename-track /path/to/project.rpp Old New --out /path/to/copy.rpp --apply
python src/qq_daddy_reaper_edit.py list-fx /path/to/project.rpp
python src/qq_daddy_reaper_edit.py list-markers /path/to/project.rpp

# 标准 MIDI：检查并写入单独指定的输出
python src/qq_daddy_midi_edit.py inspect /path/to/notes.mid
python src/qq_daddy_midi_edit.py edit /path/to/notes.mid --out /path/to/edited.mid --transpose 12
```

具体编辑参数请以每个命令的 `--help` 为准。默认 dry-run、输出副本、原子写入、备份和回读检查共同构成安全边界；不要认为未支持的 `project_api.py apply` 操作会写入文件。

### 插件音色库与预置

- `qq_daddy_plugins.py` 扫描并查询本地 VST3、VST2、CLAP、AAX 目录。
- `qq_daddy_lib_parse.py` 将受支持的本地乐器/预置音色库解析到插件索引数据库。
- `qq_daddy_lib_harvest.py` 收集 Ardour、REAPER 和独立 VST3 预置元数据。
- `qq_daddy_nksf_extract.py` 提取 NI `.nksf` RIFF/NIKS 和 `PCHK` 信息。
- `qq_daddy_preset_inject.py` 提供 `analyze`、`inspect`、`build-rpp`、`append-rpp`、`replace-rpp` 和 `inject-ardour`。

无法通过通用自动化槽可靠合成不透明的 Kontakt/Battery `4KIN` 状态。请先在已授权宿主中加载预置，保存会话以捕获状态，再把该状态用于文档所述离线操作。`qq_daddy_prism_host.py` 是包装外部 Prism host 的可选 Python 模块，不提供 Prism 下载。

## 独立仓库与 v0.5 适配器路线

目标架构是轻量 `audio-hub-mcp` 加独立 DAW 适配器。每个适配器同时拥有 CLI 和独立 MCP 入口，并可脱离 hub 使用。**下表中的 Planned 不表示所有命名仓库或工具已经存在。**

| 仓库或仓库族 | 职责 | 当前路线/状态 |
| --- | --- | --- |
| `audio-hub-mcp` | 共享 HTTP/stdio MCP 服务器、`audio-hub` CLI、跨 DAW 编排、分析、工作区工具、适配器发现 | 已有独立仓库；轻量 hub 与 `offline|online|both` 过滤属于 v0.5 |
| `qd-reaper-offline` | `.rpp` 创建/读取/编辑/渲染与离线自动化 | 计划从 Slim/上游/相关工具中提取 |
| `qd-reaper-online` | 可选 ReaScript Lua mailbox、受保护实时控制、撤销、在线自动化 | 计划从上游 v1.5.44 移植 |
| `qd-ardour-offline` | `.ardour` 检查、新会话/populate/export CLI | 计划从现有 Ardour 工具拆分 |
| `qd-ardour-online` | Ardour HTTP/Lua bridge 与受保护实时操作 | 计划中 |
| `qd-sv2-offline` / `qd-sv2-online` | Synthesizer V 2 已保存工程工具与实时 mailbox 操作 | 计划拆分 |
| `qd-cubase-offline` | `.cpr`/`.npr` 检查、缩混、处理历史、编排、离线自动化 | 计划从 Cubase/上游模块演进 |
| `qd-cubase-online` | 未来 MIDI Remote/DirectAccess 控制 | 未来计划，不是当前 Slim 功能 |
| `qd-logic-offline` | Logic 只读检查、AU 清单、审计、媒体验证、目标比较 | v0.5 计划提取 |
| `qd-studio-offline` | Studio One/Fender `.song` 检查/编辑/组合 | 计划中；在线 MCU 仍为可选/实验 |
| `qd-xml-session-offline` / `qd-mixer1-online` | 可选 Ableton/Bitwig/Live XML 与 mixer SysEx 路线 | 后续可选拆分 |
| `qq-daddy-mcp-client` | 零依赖 macOS stdio-to-HTTP/SSE 客户端 bridge | 已有独立客户端；不拥有 DAW 工具 |
| `plugin-index-mcp` | 独立插件/音色库/预置索引和 MCP 工具 | 已有专业服务；Slim 扫描/解析/注入模块的合并尚不完整 |
| `audio-mcp-releases` / `qing-releases` | wheel/构建产物分发与统一目录 | 分发基础设施，不是 CLI/MCP 工具所有者 |

### 离线与在线安全约定

- **离线**工具操作已保存文件，在支持的位置使用 copy-on-write/原子输出，不要求 DAW 正在运行，也看不到未保存的会话修改。
- **在线**工具要求显式启用 bridge、写前读取状态、短期 target token、确认与限定范围撤销。超时不能盲目重试，因为原操作可能已经成功。
- 计划中的 CLI 名称为 `audio-hub offline <daw> <action>` 与 `audio-hub online <daw> <action>`。MCP 名称为 `<daw>_offline_<action>` 和 `<daw>_online_<action>`；旧名称仅在过渡期保留。
- 工程组合器属于离线适配器。hub 协调源导出、目标组合、验证和明确的损失/不支持功能报告，而不是假装成为无损通用转换器。
