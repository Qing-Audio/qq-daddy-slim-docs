# 发布与版本历史

## 分发路线

QQ Daddy Slim 将源码验证、原生打包、公开资产托管和目录发布分开：

```text
qq-daddy-slim / qq-daddy-slim-macos 源码
        │ GitHub 托管的公开源码 CI
        ▼
手动构建或私有 *-ci 打包（固定源码）
        │ 构建产物 + 完整 SHA-256 边车文件
        ▼
Qing-Audio/qq-daddy-slim-release
        │ 审核版本/大小/哈希/来源更新
        ▼
Qing-Audio/qing-releases/index.json
        │ 目录验证
        ▼
兼容 qing-access 的自动安装客户端
```

- **公开源码 CI** 在 GitHub 托管 runner 上运行测试，不持有发布/签名秘密。Slim 当前包含 Python 3.15 lint、单元测试、Linux Tk 冒烟测试、来源检查和 wheel dry-run。
- **原生打包**生成 Windows Setup.exe/netinstall ZIP 和 macOS 按架构 App bundle，不捆绑模型、PyTorch 或 CUDA/cuDNN。
- **`qq-daddy-slim-release`** 是 Slim 的统一资产托管仓库。每个载荷都应有对应的 `<资产名>.sha256` 边车文件。
- **`qing-releases/index.json`** 记录面向用户的产品版本、平台、字节数、完整 SHA-256、安装类型、来源仓库、Release 标签和资产名。资产存在并不代表目录条目已经验证。

Windows 的 `windows/manual-rebuild.ps1` 辅助脚本可运行重点测试、重建启动器/安装器、报告字节数/哈希，并可选择重装或通过 `gh` 发布。发布操作者仍需更新并验证 `qing-releases`，该辅助脚本不能替代目录审核。

## 当前目录资产

本地目录把产品稳定版标为 **0.3.0**，但其中几个来源仍指向 v0.1.0 资产。选择下载时必须注意这一差异。

| 目录平台 | 产品稳定版本 | 当前来源标签与资产 | 安装约定 |
| --- | --- | --- | --- |
| `windows-x64` | `0.3.0` | `v0.3.0` → `QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe` | 使用 `/VERYSILENT /NORESTART` 的静默 EXE |
| `windows-x64-netinstall` | `0.3.0` | `v0.1.0` → `QQ-Daddy-Slim-Windows-netinstall-x64.zip` | 解压归档并手动引导 |
| `darwin-arm64` | `0.3.0` | `v0.1.0` → `QQ-Daddy-Slim-macOS-netinstall-arm64.zip` | 以 app bundle 形式安装 `QQ Daddy Slim.app` |
| `darwin-x64` | `0.3.0` | `v0.1.0` → `QQ-Daddy-Slim-macOS-netinstall-x86_64.zip` | 以 app bundle 形式安装 `QQ Daddy Slim.app` |
| macOS DMG | — | 本文未记录当前目录条目 | **计划中**的按架构私有 CI 路线 |

不能因为产品级稳定版写着 0.3.0，就推断 macOS 已获得全部 0.3.0 源码变化。请阅读来源标签和资产名、查看发布说明，并验证实际下载的字节。

## 验证 SHA-256

请在同时包含构建产物和边车文件的目录中运行验证。

### macOS 或 Linux

```bash
shasum -a 256 -c QQ-Daddy-Slim-macOS-netinstall-arm64.zip.sha256
```

在带 GNU coreutils 的系统上，`sha256sum -c <资产名>.sha256` 等价。对于准确的资产文件名，预期输出以 `OK` 结尾。

### Windows PowerShell

```powershell
Get-FileHash .\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe -Algorithm SHA256
Get-Content .\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe.sha256
```

比较完整的 64 位十六进制摘要，大小写不影响比较。若文件缺失、被截断、不一致或没有可信边车文件，请停止。Slim 的受管资源下载默认失败即拒绝；通过显式覆盖绕过验证不是常规安装建议。

## 私有 `*-ci` 打包路线

v0.5 路线把涉及秘密或自托管 runner 的打包分配给私有 CI 仓库：

| 私有仓库 | 计划职责 | 发布目标 |
| --- | --- | --- |
| `qq-daddy-slim-ci` | 构建 Windows Setup.exe/netinstall 与 macOS arm64/x86_64 DMG 及边车文件 | `qq-daddy-slim-release`，之后可选经过审核的 `qing-releases` 更新 |
| `audio-mcp-ci` | 从固定适配器/hub 标签构建 MCP wheelhouse 并验证 `SHA256SUMS.txt` | `audio-mcp-releases` |
| `daw-adapters-ci`（可选） | 在持有许可证的 DAW 主机上进行 headless/live 集成检查 | 仅状态；无需公开构建产物 |
| `qq-daddy-assets-ci`（可选） | 验证模型/分轨/运行时清单、哈希和声明 | 相关资源 Release 与校验报告 |

这些仓库应使用 `workflow_dispatch` 或受控内部标签，而不是公开 PR 触发器。签名与发布凭据必须限域到目标发布仓库，绝不能暴露给 fork PR 任务。私有 **macOS DMG 路线仍是计划**，不表示签名 DMG 已经存在。

## Slim 版本历史

下表综合本地发布目录、可用的本地构建产物和源码历史。源码开发行不表示已发布稳定版。

| 版本/路线 | 状态 | 主要内容 |
| --- | --- | --- |
| **0.1.0** | 已发布资产基线 | 初始 Slim netinstall 架构、Windows 原生启动器/Inno Setup、自定义 venv、按架构 macOS ZIP、Windows netinstall ZIP、SHA-256 边车文件；仍是当前 macOS 与 Windows netinstall 目录资产的来源标签 |
| **0.2.0** | 本地构建产物/历史 | 首次启动 venv 设置、改进 MCP 控件、拆分 Library Viewer 标签页、预置注入和宿主控制；本地存在 Windows Setup 构建产物，但不是当前稳定目录条目 |
| **0.3.0** | 当前 Windows 稳定目录版本 | MCP 启动修复、zh-CN 布局调整、Copy CLI、自动更新工作、REAPER 创建/渲染和手动重建流程 |
| **0.4.0 开发源码** | 新于稳定目录；本文未列为稳定发布 | 后续源码包括 NCHAN sidechain 对齐、可选 Prism host 包装器、Cubase/无损 REAPER 编辑工作、日志改进、捆绑 MCP wheel 更新和 v1.5.44 分轨 I/O 边界 |
| **v0.5.x 路线** | 计划中 | 固定上游回移、`qd-<daw>-offline`/`qd-<daw>-online` 拆分、受保护离线/在线工具名称、模块化自动化和专用私有发布 CI |

上游 QQ-Daddy **1.5.44**（`cbba6dc`）是迁移参考，不是 QQ Daddy Slim 版本。其当前许可证政策和第三方模型限制必须按移植文件与资源逐项评估；见 [GPU 与插槽](gpu-and-slots.md)。

## 发布审核清单

1. 固定应用与原生外壳源码版本，不要从浮动分支构建。
2. 运行源码测试并记录真实退出码。
3. 确认软件包中没有模型权重、CUDA 包、凭据、私有签名材料或无关的脏文件。
4. 生成独立架构产物并拒绝意外的 Universal/混合载荷。
5. 生成并独立验证完整 64 位十六进制 SHA-256 边车文件。
6. 仅上传到 `qq-daddy-slim-release`（或相应的统一 MCP/资源发布仓库）。
7. 用真实版本、字节数、哈希、来源标签、资产和安装约定更新 `qing-releases/index.json`；避免无意中保留过期元数据。
8. 在 `qing-releases` 检出中运行其验证器并检查结果：

   ```bash
   python scripts/validate_index.py index.json
   ```

9. 在每个声明支持的平台上测试目录安装路径；计划中的资产在实际存在之前不得放入稳定目录。
