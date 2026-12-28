# QQ Daddy Slim 手册

QQ Daddy Slim 是 QQ Daddy 的模块化版本：它以轻量产品外壳管理 Python 环境、选择音频与机器学习后端、检查并编辑受支持的工程文件，同时连接本地或远程 MCP 工具。频繁变化的应用代码与体积庞大、更新缓慢的模型、分轨引擎、GPU 库和发布输入被拆分到不同仓库。

```{important} 状态基线
本手册依据 `qq-daddy-slim` 源码 `3cc93ee`、QQ-Daddy 上游源码 `c5a5cf1` 以及编写时的本地发布目录。**Available（可用）**仅表示 Slim 源码中已有实现，不代表所有 DAW、插件、模型或操作系统都已验证。[完整功能矩阵](features.md)会明确标注 **Partial（部分实现）**、**Planned（计划中）**和 **Not in scope（不在范围内）**。
```

## 选择版本

| 版本 | 适用场景 | 运行时与资源 |
| --- | --- | --- |
| **Lite** | 不需要分轨资源的上游 QQ Daddy | 捆绑旧版 Python 运行时和音高模型；提供工程迁徙与音频转 MIDI |
| **Full** | 包含分轨功能的上游一体化 QQ Daddy | 应用与资源下载较大；Windows 可选 CUDA/cuDNN |
| **Slim** | 模块化安装、按需选择后端、小体积应用包、MCP/CLI 工作流 | 核心优先使用 Python 3.15；可选隔离的 Python 3.11 兼容 worker；模型、分轨和 GPU 包单独下载 |

Slim 并不表示已经与上游 QQ Daddy 功能完全一致。目前它实现了部分实用离线工具，并新增插槽管理、Tk 管理器、localhost Web UI、自定义环境位置和小型 stdio MCP 服务器。

## 架构拆分

| 仓库 | 职责 | 更新节奏 |
| --- | --- | --- |
| `qq-daddy-slim` | Tk/Web 管理器、环境与插槽解析、纯标准库工程/MIDI/预置工具、本地 MCP host、打包脚本 | 频繁的应用版本 |
| `qq-daddy-slim-macos` | 原生 SwiftUI 应用与 Python 3.15/Tk 引导包装器 | macOS 外壳更新 |
| `qq-daddy-models` | 持久化模型清单和按需模型资源 | 少量、独立的资源版本 |
| `qq-daddy-stems` | 分轨 worker 包与运行时清单 | 少量、按平台划分的资源版本 |
| `qq-daddy-runtimes` | Windows 可选 CUDA/cuDNN、CI Python 输入、SDK 引用 | 仅运行时或 SDK 变化时更新 |
| `audio-hub-mcp` 与 `qd-*` 适配器 | 共享 MCP 编排，以及计划中的 DAW 离线/在线适配器拆分 | 独立工具版本 |
| `qq-daddy-slim-release` → `qing-releases/index.json` | 公开构建产物、SHA-256 边车文件与自动安装目录 | 经过检查的发布流程 |

这种拆分避免在每次应用发布中重复捆绑不变的模型、分轨运行时、CUDA 库和两种 CPU 架构，同时建立清晰的来源与校验边界。

## 快速入口

- [安装与首次启动](install.md)——Windows Setup.exe/netinstall、macOS 包、Python 3.15、自定义 venv 与镜像。
- [完整功能矩阵](features.md)——上游能力、当前 Slim 状态与目标仓库对照。
- [MCP 与 CLI 工具](tools.md)——21 个本地 MCP 工具、命令行接口与适配器路线。
- [GPU 与能力插槽](gpu-and-slots.md)——五个插槽、后端选择、Python 隔离、模型与许可证。
- [发布与版本历史](releases.md)——发布流程、校验和验证与已知软件包版本。
- [语言选择](../index.md)——English、简体中文、日本語。

```{toctree}
:hidden:
:maxdepth: 2

install
features
tools
gpu-and-slots
releases
```
