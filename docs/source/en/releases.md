# Releases and version history

## Distribution route

QQ Daddy Slim separates source verification, native packaging, public artifact hosting, and catalog publication:

```text
qq-daddy-slim / qq-daddy-slim-macos source
        │ public GitHub-hosted source CI
        ▼
manual build or private *-ci packaging (pinned source)
        │ artifact + full SHA-256 sidecar
        ▼
Qing-Audio/qq-daddy-slim-release
        │ reviewed version/size/hash/source update
        ▼
Qing-Audio/qing-releases/index.json
        │ catalog validation
        ▼
qing-access compatible auto-install clients
```

- **Public source CI** runs tests on GitHub-hosted runners without release/signing secrets. Slim currently has Python 3.15 lint, unit tests, a Linux Tk smoke test, provenance check, and wheel dry-run.
- **Native packaging** creates the Windows Setup.exe/netinstall ZIP and macOS per-arch app bundles without bundling models, PyTorch, or CUDA/cuDNN.
- **`qq-daddy-slim-release`** is the single Slim artifact host. Every payload should have a matching `<asset>.sha256` sidecar.
- **`qing-releases/index.json`** records the user-facing product version, platform, byte size, full SHA-256, install type, source repository, release tag, and asset name. A catalog entry is not validated merely because an asset exists.

The Windows `windows/manual-rebuild.ps1` helper can run focused tests, rebuild the launcher/installer, report bytes/hash, optionally reinstall, and optionally publish through `gh`. Release operators still need to update and validate `qing-releases`; the helper does not make catalog review unnecessary.

## Current catalog artifacts

The local catalog identifies product stable version **0.3.0**, but several sources still point to v0.1.0 assets. This distinction matters when selecting a download.

| Catalog platform | Product stable version | Current source tag and asset | Install contract |
| --- | --- | --- | --- |
| `windows-x64` | `0.3.0` | `v0.3.0` → `QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe` | Silent EXE with `/VERYSILENT /NORESTART` |
| `windows-x64-netinstall` | `0.3.0` | `v0.1.0` → `QQ-Daddy-Slim-Windows-netinstall-x64.zip` | Extract archive and bootstrap manually |
| `darwin-arm64` | `0.3.0` | `v0.1.0` → `QQ-Daddy-Slim-macOS-netinstall-arm64.zip` | Install `QQ Daddy Slim.app` as an app bundle |
| `darwin-x64` | `0.3.0` | `v0.1.0` → `QQ-Daddy-Slim-macOS-netinstall-x86_64.zip` | Install `QQ Daddy Slim.app` as an app bundle |
| macOS DMG | — | No current catalog entry documented here | **Planned** per-arch private-CI route |

Do not infer that macOS received all 0.3.0 source changes merely because the product-level stable version says 0.3.0. Read the source tag and asset name, review the release notes, and verify the exact downloaded bytes.

## Verify SHA-256

Run verification from the directory containing both the artifact and its sidecar.

### macOS or Linux

```bash
shasum -a 256 -c QQ-Daddy-Slim-macOS-netinstall-arm64.zip.sha256
```

On systems with GNU coreutils, `sha256sum -c <asset>.sha256` is equivalent. The expected line ends with `OK` for the exact asset filename.

### Windows PowerShell

```powershell
Get-FileHash .\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe -Algorithm SHA256
Get-Content .\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe.sha256
```

Compare the complete 64-character lowercase/uppercase-insensitive hexadecimal digest. Stop if the file is missing, truncated, different, or lacks a trustworthy sidecar. Slim's managed asset download path is fail-closed by default; bypassing verification with an explicit override is not a normal installation recommendation.

## Private `*-ci` packaging route

The v0.5 route assigns sensitive or self-hosted packaging to private CI repositories:

| Private repository | Planned responsibility | Publication |
| --- | --- | --- |
| `qq-daddy-slim-ci` | Windows Setup.exe/netinstall and macOS arm64/x86_64 DMG builds with sidecars | `qq-daddy-slim-release`, then optional reviewed `qing-releases` update |
| `audio-mcp-ci` | Build the MCP wheelhouse from pinned adapter/hub tags and validate `SHA256SUMS.txt` | `audio-mcp-releases` |
| `daw-adapters-ci` (optional) | Headless/live integration checks on licensed DAW hosts | Status only; no public artifact required |
| `qq-daddy-assets-ci` (optional) | Validate model/stem/runtime manifests, hashes, and notices | Relevant asset release and checksum report |

These repositories should use `workflow_dispatch` or controlled internal tags, not public pull-request triggers. Signing and release credentials must be scoped to the target release repository and must never be exposed to forked PR jobs. The private **macOS DMG route is planned**, not a statement that signed DMGs already exist.

## Slim version history

This table combines the local release catalog, available local artifacts, and source history. A source-development row is not a published stable release.

| Version/route | Status | Main content |
| --- | --- | --- |
| **0.1.0** | Published asset baseline | Initial Slim netinstall architecture, Windows native launcher/Inno Setup, custom venv support, per-arch macOS ZIPs, Windows netinstall ZIP, SHA-256 sidecars; still the source tag for current macOS and Windows netinstall catalog assets |
| **0.2.0** | Local artifact/history | First-run venv setup, revised MCP controls, split Library Viewer tabs, preset injection and host controls; local Windows Setup artifact exists but is not the current stable catalog entry |
| **0.3.0** | Current Windows stable catalog version | MCP startup fix, zh-CN layout adjustments, Copy CLI, auto-update work, REAPER create/render, and manual rebuild flow |
| **0.4.0 development source** | Newer than the stable catalog; not listed as a stable release here | Subsequent source work includes NCHAN sidechain parity, optional Prism host wrapper, Cubase/lossless REAPER editor work, logging improvements, bundled MCP wheel updates, and the v1.5.44 stem I/O boundary |
| **v0.5.x route** | Planned | Pinned upstream backports, `qd-<daw>-offline`/`qd-<daw>-online` split, guarded offline/online tool names, modular automation, and dedicated private release CI |

Upstream QQ-Daddy **1.5.44** at `cbba6dc` is a migration reference, not a QQ Daddy Slim version. Its current license policy and third-party model restrictions must be evaluated per migrated file and asset; see [GPU and slots](gpu-and-slots.md).

## Release review checklist

1. Pin the application and native-shell source revisions; do not build from a floating branch.
2. Run source tests and record actual exit codes.
3. Confirm that no model weights, CUDA packs, credentials, private signing material, or unrelated dirty files entered the package.
4. Produce separate architecture artifacts and reject accidental universal/mixed payloads.
5. Generate and independently verify full 64-hex SHA-256 sidecars.
6. Upload only to `qq-daddy-slim-release` (or the appropriate unified MCP/asset release host).
7. Update `qing-releases/index.json` with the real version, bytes, hash, source tag, asset, and install contract; do not leave stale metadata unintentionally.
8. From the `qing-releases` checkout, run its validator and review the result:

   ```bash
   python scripts/validate_index.py index.json
   ```

9. Test the catalog install path on each claimed platform and keep planned assets out of the stable catalog until they actually exist.
