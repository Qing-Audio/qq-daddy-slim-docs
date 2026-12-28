# QQ Daddy Slim Manual

QQ Daddy Slim is the modular edition of QQ Daddy: a lightweight product shell for managing a Python environment, selecting audio/ML backends, inspecting and editing supported project files, and connecting local or remote MCP tools. It keeps frequently changing application code separate from large, slowly changing models, stem engines, GPU libraries, and release inputs.

```{important} Status baseline
This manual describes `qq-daddy-slim` source at `3cc93ee`, QQ-Daddy upstream at `c5a5cf1`, and the local release catalog current at the time of writing. **Available** means code exists in the Slim source; it does not mean every DAW, plug-in, model, or operating system has been validated. **Partial**, **Planned**, and **Not in scope** are used explicitly throughout the [feature matrix](features.md).
```

## Choose an edition

| Edition | Intended use | Runtime and assets |
| --- | --- | --- |
| **Lite** | Upstream QQ Daddy without stem-separation resources | Bundled legacy Python runtime and pitch models; project transfer and audio-to-MIDI |
| **Full** | Upstream all-in-one QQ Daddy, including stem separation | Larger application/resource downloads; optional CUDA/cuDNN on Windows |
| **Slim** | Modular setup, selective backends, small application packages, MCP/CLI workflows | Python 3.15-first core; optional isolated Python 3.11 compatibility workers; models, stems, and GPU packs downloaded separately |

Slim is not a claim of feature parity with upstream QQ Daddy. It currently implements a useful subset of the offline tools and adds slot management, a Tk Manager, a localhost Web UI, custom environment locations, and a small stdio MCP server.

## Architecture split

| Repository | Responsibility | Update cadence |
| --- | --- | --- |
| `qq-daddy-slim` | Tk/Web managers, environment and slot resolver, stdlib project/MIDI/preset tools, local MCP host, packaging scripts | Volatile application releases |
| `qq-daddy-slim-macos` | Native SwiftUI app and Python 3.15/Tk bootstrap wrapper | macOS shell updates |
| `qq-daddy-models` | Persistent model manifests and on-demand model assets | Rare, versioned asset releases |
| `qq-daddy-stems` | Stem worker packages and runtime manifests | Rare, platform-specific asset releases |
| `qq-daddy-runtimes` | Optional Windows CUDA/cuDNN, CI Python inputs, SDK references | Runtime/SDK changes only |
| `audio-hub-mcp` and `qd-*` adapters | Shared MCP orchestration and the planned offline/online DAW adapter split | Independent tool releases |
| `qq-daddy-slim-release` → `qing-releases/index.json` | Public artifacts, SHA-256 sidecars, and the auto-install catalog | Gated release publication |

The split avoids re-bundling immutable models, stem runtimes, CUDA libraries, and both CPU architectures in every application release. It also creates explicit provenance and checksum boundaries.

## Quick links

- [Install and first launch](install.md) — Windows Setup.exe/netinstall, macOS packages, Python 3.15, custom venvs, and mirrors.
- [Full feature matrix](features.md) — upstream capability versus current Slim status and target repository.
- [MCP and CLI tools](tools.md) — the 21 local MCP tools, command-line surfaces, and adapter route.
- [GPU and capability slots](gpu-and-slots.md) — all five slots, backend choices, Python isolation, models, and licensing.
- [Releases and version history](releases.md) — publication flow, checksum verification, and known package versions.

Switch the manual language from the language selector at the top of the sidebar. English is the main edition; 简体中文 and 日本語 follow the same structure and links.

```{toctree}
:hidden:
:maxdepth: 2

install
features
tools
gpu-and-slots
releases
zh_CN/index
ja_JP/index
```
