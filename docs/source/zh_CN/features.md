# 完整功能矩阵

本矩阵比较 QQ-Daddy 上游 1.5.44 时期的能力与当前 Slim 源码。**Available** 表示所述 Slim 实现已经存在，但仍受备注中的范围限制。**Partial** 表示只实现较窄的子集或集成仍有缺项。**Planned** 表示已有文档路线，但当前没有完整实现。**Not in scope** 表示未分配给当前 Slim/v0.5 实施路线。

```{note} 请同时阅读备注
一种格式可以被检测但不可读取，可以读取但不可写入，也可以写入但不支持上游完整的编排、插件或迁徙语义。源码可用不能替代真实 DAW 验证，也不能替代第三方许可证检查。
```

## 产品外壳与管理界面

| 产品/功能领域 | QQ-Daddy 上游能力 | qq-daddy-slim 状态 | 目标仓库 | 备注 |
| --- | --- | --- | --- | --- |
| 主桌面产品 | 完整 Lite/Full 桌面应用、Score Editor、迁徙、分轨界面 | **Partial** | `qq-daddy-slim` | Slim 提供操作/管理界面，不是完整的上游产品界面 |
| Tk 管理器 | 旧版捆绑应用设置 | **Available** | `qq-daddy-slim` | 纯标准库 Tk/ttk 管理器，覆盖 venv、镜像、插槽、日志、音色库工具和 MCP 控制 |
| Localhost Web UI | 上游以桌面为主的工作流 | **Available** | `qq-daddy-slim` | `127.0.0.1:8766`、标准库 HTTP、无外部 CDN，POST 路由受 CSRF 保护 |
| 自定义核心/分轨 venv | 主要为固定路径或捆绑旧版运行时 | **Available** | `qq-daddy-slim` | 支持 CLI 参数、引导脚本、`env-config.json`、安装器/启动器状态和环境变量覆盖 |
| CN 镜像故障转移 | 常规上游依赖下载 | **Available** | `qq-daddy-slim` | 六个 PyPI 镜像随机排序、默认 HF 镜像、官方回退和 SHA-256 策略 |
| 英文/简体中文应用 UI | 上游双语应用 | **Available** | `qq-daddy-slim` | Tk/Web 可即时切换语言；本三语手册不表示应用已有日文 UI |
| 模块化资源架构 | 一体化应用/资源包 | **Available** | `qq-daddy-slim`、`qq-daddy-models`、`qq-daddy-stems`、`qq-daddy-runtimes` | 应用、模型、worker、GPU/运行时输入分仓并采用不同发布节奏 |
| 源码来源与许可证 | 当前上游 NC Source-Share 许可证和第三方声明 | **Partial** | `qq-daddy-slim` 及各派生仓库 | `docs/provenance.md` 记录 v1.5.44 `stem_io` 移植；Slim 根许可证仍由所有者决定，模型权利单独处理 |

## 五个能力插槽

| 产品/功能领域 | QQ-Daddy 上游能力 | qq-daddy-slim 状态 | 目标仓库 | 备注 |
| --- | --- | --- | --- | --- |
| `pitch` 插槽 | 集成转写模型与 Score Editor | **Partial** | `qq-daddy-slim`、`qq-daddy-models` | 后端注册表支持 pYIN、TorchCREPE、RMVPE、CoreML CLI、已弃用 ONNX worker 和 disabled；尚无完整编辑器对等能力 |
| `stems` 插槽 | Full 版捆绑分轨引擎与资源 | **Partial** | `qq-daddy-slim`、`qq-daddy-stems`、`qq-daddy-models` | 已有原生 Demucs/MSST 与旧版子进程选项；引擎和模型仍为外部可选资源 |
| `midi` 插槽 | 一体化运行时中的 MIDI 文件/实时端口支持 | **Available** | `qq-daddy-slim` | 已注册 `mido-file`、macOS CoreMIDI、隔离旧版 rtmidi 后端和 disabled |
| `daw_io` 插槽 | 上游按格式划分的读写器与实时适配器 | **Available** | `qq-daddy-slim` | 可多选 Ardour XML、REAPER RPP、OSC bridge 或 disabled；这是后端选择器，不代表完整 DAW 对等能力 |
| `gui_dnd` 插槽 | 桌面文件输入与编辑器 UI | **Available** | `qq-daddy-slim` | 标准库文件对话框、localhost Web 上传、`tkinterdnd2` 或 headless/disabled |
| 插槽持久化与矩阵测试 | 未以模块化后端矩阵形式公开 | **Available** | `qq-daddy-slim` | JSON 持久化、依赖解析、组合验证、可用性探测、预设和 `test-matrix` |

## DAW 格式与工程文件

| 产品/功能领域 | QQ-Daddy 上游能力 | qq-daddy-slim 状态 | 目标仓库 | 备注 |
| --- | --- | --- | --- | --- |
| DAW 格式注册表 | 广泛的原生/交换格式工程 API | **Available** | `qq-daddy-slim` | 通过扩展名、bundle 结构和指定 magic bytes 检测 13 种格式 ID |
| Ableton Live `.als` | 编排读取/编辑、素材重连、迁徙、有限试听 | **Partial** | `qq-daddy-slim`；后续 `qd-xml-session-offline` | 标准库检查以及默认 dry-run 的速度和轨名编辑；完整上游编排/设备迁徙尚未移植 |
| Ardour `.ardour` | 会话检查与部分上游编辑 | **Partial** | `qq-daddy-slim`；后续 `qd-ardour-offline` | 有只读 XML 会话适配器和混音/预置相关辅助；通用会话写入与实时 OSC 控制尚未完成 |
| Cubase/Nuendo `.cpr`/`.npr` | 原生工程创建/编辑、音符、混音、编排、迁徙 | **Partial** | `qq-daddy-slim`；后续 `qd-cubase-offline` | 有 RIF2/RIFX 检查、轨道/时序/事件清单、缩混辅助和 UI 解耦安全逻辑；完整原生写入器和 Pattern 解码仍缺失 |
| REAPER 离线 `.rpp` | 创建/读取/编辑工程、内嵌 MIDI、迁徙、后台渲染 | **Partial** | `qq-daddy-slim`；后续 `qd-reaper-offline` | 已有检查、创建、安全速度/轨名编辑、预置操作和 `reaper.exe -renderproject`；尚无完整上游编辑/迁徙覆盖 |
| REAPER 在线 | 可选启用的 REAPER 7 ReaScript 实时读写和受保护 token | **Planned** | `qd-reaper-online` | v0.5 将上游 Lua mailbox bridge 分配给新的在线适配器；当前 Slim 没有此实时控制工具 |
| Logic Pro `.logicx` | 原生读写子集、编排迁徙、审计与媒体检查 | **Planned** | `qd-logic-offline` | Slim 当前仅有格式/bundle 检测；v0.5 只读套件仍待从上游拆分 |
| Studio One/Fender `.song` | 原生检查/编辑、音符/片段、模板迁徙、实验 MCU | **Partial** | `qq-daddy-slim`；后续 `qd-studio-offline` | 已有安全 ZIP/XML 检查和轨道改名；完整音符/片段/模板写入与在线 MCU 尚未移植 |
| FL Studio `.flp` | 原生创建/读取/编辑及播放列表/Pattern 迁徙 | **Not in scope** | `QQ-Daddy`；未来适配器未指定 | Slim 仅检测格式；当前 v0.5 未分配 FL 适配器 |
| Pro Tools `.ptx` 与 AAF | 实验性时间线/音频交接 | **Not in scope** | `QQ-Daddy`；未来适配器未指定 | Slim 仅检测；上游互操作仍为实验性，v0.5 没有 Slim 写入器计划 |
| ACE Studio `.acep` | 与部分 Steinberg/DAWproject 格式互相转换 | **Not in scope** | `QQ-Daddy`；未来适配器未指定 | Slim 仅检测；歌声合成与歌手状态重建属于另一类问题 |
| Bitwig `.bwproject` | 原生只读检查与有限实验性实时控制 | **Not in scope** | `QQ-Daddy`；未来适配器未指定 | Slim 检测并不提供原生编排编辑 |
| DAWproject 交换格式 | 读取/编辑部分片段、音符、混音字段、标记、自动化 | **Partial** | `qq-daddy-slim`；可选 `qd-xml-session-offline` | 已有通用 XML/ZIP 检查；上游完整的可编辑交换映射尚未移植 |

## MIDI、音频、模型与渲染

| 产品/功能领域 | QQ-Daddy 上游能力 | qq-daddy-slim 状态 | 目标仓库 | 备注 |
| --- | --- | --- | --- | --- |
| 标准 MIDI 检查/编辑 | 音符、控制器、弯音、速度/拍号和工程内嵌 MIDI 工具 | **Available** | `qq-daddy-slim` | 纯标准库 SMF 0/1 检查与非破坏性音符移调、力度、量化、音域和通道编辑；不是完整上游编辑器 |
| 音频转 MIDI | 多种识别配置、可编辑 `.qqscore`、ARA/Prism 工作流 | **Partial** | `qq-daddy-slim`、`qq-daddy-models` | 已有音高 provider 协议/后端；完整 Score Editor 和跨模式冻结工作流仍在上游 |
| Prism 参照捕获 | Windows 可选 Prism 对比与可编辑参照 take | **Partial** | `qq-daddy-slim` | 可包装外部安装的 `prism-archive-host.exe`；不捆绑 Prism，也未移植集成编辑器 |
| 分轨输入/输出边界 | WAV/MP3 分轨、格式保持/转换、RF64 与解码检查 | **Available** | `qq-daddy-slim` | `qq_daddy_stem_io.py` 移植了 v1.5.44 边界，并包含取消和防碰撞发布 |
| 分轨引擎与模型目录 | 集成卡拉 OK、整曲、鼓组、MSST/Demucs 工作流 | **Partial** | `qq-daddy-stems`、`qq-daddy-models`、`qq-daddy-runtimes` | Slim 负责后端选择与资源解析；实际 worker、权重和可选 GPU 包单独下载 |
| 音频分析与缩混预检 | 已保存工程的总线/插入/媒体检查与完整试听分析 | **Partial** | `qq-daddy-slim`；共享分析后续进入 `audio-hub-mcp` | 有只读缩混总线和阻塞项检查；未复现上游完整试听与显示分析 |
| 离线 VST3 效果渲染 | 通过原生 host 从已保存状态隔离处理 VST3 | **Planned** | 可选原生 host、`audio-hub-mcp`、适配器仓库 | 当前 Slim 没有捆绑 `QQDaddyHost` 渲染管线；REAPER 自身 CLI 渲染是另一条已可用路径 |
| 离线乐器流式试听 | 连续 VST3 音符/CC 试听与流式指标 | **Planned** | `qq-daddy-slim`、`audio-hub-mcp` | v0.5 分配了 QDS2 协议和指标工作；当前没有集成流式实现 |
| 插件显示与保留历史 | 隔离画面捕获，以及经授权读取受支持插件的历史 | **Planned** | 可选原生 host 与 `audio-hub-mcp` | 需要原生 host/插件配合和授权；不保证任意插件均能对等支持 |
| 完整工程缩混 | Cubase/Nuendo Stereo Out 导出与 REAPER 主输出渲染 | **Partial** | `qq-daddy-slim`；后续 DAW 适配器 | REAPER CLI 渲染已实现；Cubase 有检查/资格逻辑，但没有完整上游 UI 自动化/导出路径 |

## 迁徙、编排与插件音色库

| 产品/功能领域 | QQ-Daddy 上游能力 | qq-daddy-slim 状态 | 目标仓库 | 备注 |
| --- | --- | --- | --- | --- |
| 跨 DAW 工程迁徙 | 多种原生与交换格式间的版本化转换 | **Partial** | `audio-hub-mcp` 与离线适配器 | Slim 有部分同格式编辑器，不是通用编解码器；v0.5 计划显式 payload 和损失报告 |
| Cubase/Nuendo 编排 | 轨道/文件夹身份、嵌套编排、离线处理历史 | **Planned** | `qd-cubase-offline` | 上游 `native_arrange`、图字段和有界处理历史已分配给适配器拆分 |
| 插件扫描/目录 | 本地乐器/效果器发现和参数/状态工具 | **Available** | `qq-daddy-slim`；后续合并到 `plugin-index-mcp` | 标准库 VST3/VST2/CLAP/AAX 扫描、SQLite 目录、moduleinfo 和 NI 元数据支持 |
| 预置解析与注入 | NI/VST3 状态解析和工程预置应用 | **Available** | `qq-daddy-slim`；后续合并到 `plugin-index-mcp` | 已有 NKSF/NKI/VST 预置解析及经过分析的 REAPER/Ardour 注入路径；不透明 4KIN payload 需要捕获宿主状态 |
| Music Wand 手册 | 产品中的音乐知识指导 | **Available** | `qq-daddy-slim`；未来可能集成 `music-rag-mcp` | 管理器中有内嵌数据/查询模块；它不是完整 RAG 服务的替代品 |
| Agent 提示资料包 | 与上游版本/版本类型匹配的 Agent ZIP 和手册 | **Planned** | 独立 prompt-assets 包 | Slim 有 Open Prompt Assets 快捷按钮，但未捆绑完整提示资料包 |

## MCP 与 CLI 接口

| 产品/功能领域 | QQ-Daddy 上游能力 | qq-daddy-slim 状态 | 目标仓库 | 备注 |
| --- | --- | --- | --- | --- |
| Slim stdio MCP 服务器 | 大型上游 MCP/实时控制接口 | **Available** | `qq-daddy-slim` | 21 个本地工具，覆盖设置、插槽、检查、部分 REAPER 创建/渲染和预置规划；见[工具](tools.md) |
| 管理器与格式 CLI | 上游工程和桌面命令接口 | **Available** | `qq-daddy-slim` | 管理器、插槽、MCP 控制、Ableton、Studio One、REAPER、MIDI、音色库、预置和 project-api 命令 |
| 共享音频 MCP hub | 多种上游领域工具 | **Available** | `audio-hub-mcp` | 已有独立 HTTP/stdio 编排器；v0.5 将其收窄为共享编排/分析和适配器发现 |
| 离线/在线 DAW 适配器 | 上游混合的离线/实时工具族 | **Planned** | `qd-<daw>-offline`、`qd-<daw>-online` | 已规定 REAPER、Ardour、SV2、Cubase、Logic、Studio 和可选 XML/mixer 路线；并非所有仓库均已实现 |
| macOS 远程 MCP 客户端 | 平台特定的本地客户端设置 | **Available** | `qq-daddy-mcp-client` | 独立零依赖 stdio-to-HTTP/SSE bridge；仅负责传输，不拥有 DAW 工具 |
| 专业插件索引 MCP | 上游插件/预置工具 | **Partial** | `plugin-index-mcp` | 独立服务已存在，Slim 仍保留计划合并的模块 |

## 打包、发布与 CI 路线

| 产品/功能领域 | QQ-Daddy 上游能力 | qq-daddy-slim 状态 | 目标仓库 | 备注 |
| --- | --- | --- | --- | --- |
| Windows Setup.exe | 一体化 Lite/Full 安装器 | **Available** | `qq-daddy-slim`、`qq-daddy-slim-release` | 小型 Inno Setup x64 安装器、原生启动器、首次环境设置、SHA-256 边车文件 |
| Windows netinstall ZIP | 大型运行时/模型包 | **Available** | `qq-daddy-slim`、`qq-daddy-slim-release` | 干净源码载荷，不捆绑 Python、CUDA 或 ONNX 权重；目录资产版本可能落后于 Setup.exe |
| macOS 按架构 netinstall | 上游 Universal 应用/资源归档 | **Available** | `qq-daddy-slim-macos`、`qq-daddy-slim-release` | 独立 arm64/x86_64 app-bundle ZIP 条目；应用发布不含不变的 ML/GPU 载荷 |
| macOS DMG | 上游平台安装器 | **Planned** | 私有 `qq-daddy-slim-ci` → `qq-daddy-slim-release` | v0.5 把按架构签名 DMG 打包分配给私有发布 CI；当前目录记录的是 ZIP |
| 公开源码 CI | 当前上游工作流已变化/移除 | **Available** | `qq-daddy-slim` | GitHub 托管的 Python 3.15 lint、单元测试、Tk 冒烟、来源检查和 wheel dry-run |
| 发布构建自动化 | 一体化发布打包 | **Partial** | `qq-daddy-slim`、`qq-daddy-slim-release` | 已有 Windows 手动重建/发布辅助；其他公开清单/macOS 工作流仍是占位 |
| 私有签名/原生 CI | 私有构建主机和需要许可证的 DAW 检查 | **Planned** | `qq-daddy-slim-ci`、`audio-mcp-ci`、可选适配器/资源 CI | 私有 workflow-dispatch 打包和限域发布 token；绝不向公开 PR 暴露签名秘密 |
| 统一目录与校验和 | 发布下载和历史哈希 | **Available** | `qq-daddy-slim-release`、`qing-releases` | `index.json` 将平台资产映射到 Release 文件；每个载荷都应带完整 64 位十六进制 SHA-256 边车文件 |
