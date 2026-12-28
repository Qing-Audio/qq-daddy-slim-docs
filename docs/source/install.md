# Install and first launch

## 1. Choose the package that exists today

Download artifacts from [qq-daddy-slim-release](https://github.com/Qing-Audio/qq-daddy-slim-release/releases), then compare each file with its `<asset>.sha256` sidecar before running it.

| Platform | Current catalog route | Important status |
| --- | --- | --- |
| Windows x64 | `QQ-Daddy-Slim-<version>-Windows-x64-Setup.exe` | Stable catalog version is `0.3.0`; user-level installation is supported |
| Windows x64 portable source | `QQ-Daddy-Slim-Windows-netinstall-x64.zip` | Published netinstall entry currently references the `v0.1.0` asset |
| macOS Apple silicon | `QQ-Daddy-Slim-macOS-netinstall-arm64.zip` | Catalog currently references the `v0.1.0` ZIP and installs `QQ Daddy Slim.app` |
| macOS Intel | `QQ-Daddy-Slim-macOS-netinstall-x86_64.zip` | Separate x86_64 ZIP; do not substitute the arm64 package |
| macOS DMG | Per-arch `.dmg` is in the planned private release-CI route | **Planned, not a confirmed current catalog artifact** |

Windows ARM64 packaging is accepted by the packaging script, but no current stable Windows ARM64 catalog entry is documented here. Mixed/universal architecture packages are intentionally rejected unless a packager explicitly overrides the guard.

## 2. Windows

### Setup.exe

1. Download the x64 Setup.exe and its `.sha256` file.
2. Verify the hash in PowerShell:

   ```powershell
   Get-FileHash .\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe -Algorithm SHA256
   Get-Content .\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe.sha256
   ```

   The hexadecimal values must match exactly.
3. Run Setup.exe. The Inno Setup package defaults to `QQ Daddy Slim` under the selected program-files location, supports a low-privilege install, and can create desktop and Start Menu shortcuts.
4. Start **QQ Daddy Slim**. If no environment is configured, use the first-open setup screen or **QQ Daddy Slim Env Setup** (`qq-daddy-slim.exe --setup`).
5. Select or create a Python 3.15 environment, choose slots, then use **Plan**, **Install**, and **Verify**.

For managed unattended installation, the catalog uses:

```powershell
.\QQ-Daddy-Slim-0.3.0-Windows-x64-Setup.exe /VERYSILENT /NORESTART
```

### Netinstall ZIP

1. Extract the complete ZIP; do not run scripts from inside the ZIP preview.
2. Open PowerShell in the extracted `QQ-Daddy-Slim` directory.
3. Create the environment and launch the Tk Manager:

   ```powershell
   $venv = "$env:LOCALAPPDATA\QQ-Daddy-Slim\venv"
   .\windows\bootstrap-env.ps1 -VenvDir $venv
   .\windows\launch.ps1
   ```

`bootstrap-env.ps1` writes `env-config.json` with `QQ_DADDY_CORE_VENV` and `QQ_DADDY_VENV_PATH`. It prefers `py -3`, then `python`, then `python3`; install Python 3.15+ if none is available. The script creates the venv but does not itself install every optional audio/ML package—use the Manager or CLI plan for those.

## 3. macOS

### Published per-arch netinstall ZIP

Choose **arm64** for Apple silicon or **x86_64** for Intel. Verify the ZIP against its sidecar, extract it fully, and place `QQ Daddy Slim.app` in `~/Applications` (no `sudo` required) or another user-writable applications folder. The catalog's `app-bundle` install contract expects that exact app name.

The legacy shell bundle helper remains available for compatible source checkouts:

```bash
macos/install-slim.sh --variant netinstall --arch arm64 --prefix "$HOME/Applications"
```

For a new native build, use the dedicated `qq-daddy-slim-macos` repository rather than the legacy generated app directory:

```bash
swift build
swift test
./scripts/build-app.sh
```

This produces `dist/QQ Daddy Slim Wrapper.app`. The wrapper probes official Python 3.15.3 and bundled Tcl/Tk, configures mirrors, manages the shared venv, and launches `qq_daddy_manager_tk.py`.

### DMG route

A future release may provide separate arm64 and x86_64 `.dmg` files from the private `qq-daddy-slim-ci` packaging repository. If such an artifact is published and cataloged, mount the DMG, drag **QQ Daddy Slim.app** to Applications, unmount the DMG, and verify the SHA-256 before first launch. **Do not treat this planned DMG route as an available download today.**

The older `netinstall/install.sh` path is a CPython 3.11 compatibility installer with `--profile core|stems|full`, `--arch`, `--prefix`, `--with-models`, `--dry-run`, and `--verify`. It is distinct from the Python 3.15-first native wrapper; use it only when that legacy runtime is intended.

## 4. Python 3.15 venv and custom locations

The primary core environment is Python 3.15.3 with working Tcl/Tk. Keep legacy ONNX or `python-rtmidi` dependencies in a separate Python 3.11 worker rather than downgrading the core environment.

### Windows PowerShell

```powershell
$venv = "D:\QingAudio\venvs\qq-daddy-core"
py -3.15 -m venv $venv
& "$venv\Scripts\python.exe" -m pip install -e ".\env[pitch-dsp,midi-file,daw-osc,gui-tk]"
.\windows\bootstrap-env.ps1 -VenvDir $venv
```

The last command records the existing custom venv without recreating it. `QQ_DADDY_CORE_PYTHON`, `QQ_DADDY_VENV_PATH`, `--venv`, and the Manager path picker can override discovery. Stem-specific overrides include `QQ_DADDY_STEM_PYTHON`, `QQ_DADDY_STEM_ENGINE`, and `QQ_DADDY_STEM_ROOT`.

### macOS or Linux shell

```bash
python3.15 -m venv /path/to/venvs/qq-daddy-core
PY=/path/to/venvs/qq-daddy-core/bin/python
"$PY" -m pip install -e './env[pitch-dsp,midi-file,daw-osc,gui-tk]'
```

With `uv`, `uv venv --python 3.15 /path/to/venvs/qq-daddy-core` is also supported. On Apple silicon, the native CoreMIDI extra is `midi-coremidi`; heavy `pitch-torch` and `stems-torch` extras are optional and large.

## 5. Tk Manager and Web UI

From the application/source directory:

```bash
python src/qq_daddy_manager_tk.py --venv /path/to/venvs/qq-daddy-core
python src/qq_daddy_gui.py
python src/qq_daddy_gui.py --no-browser
```

- **Tk Manager** provides environment selection, CN mirror controls, five slot selectors, Plan/Install/Verify/Test Combinations, logs, library/preset tools, and MCP controls.
- **Web UI** listens only on `127.0.0.1:8766`, uses no external CDN, and provides a browser alternative for feature selection, environment diagnostics, slots, packaging, and read-only Ardour inspection. POST routes require the per-session CSRF token.
- **CLI parity** is available through `python src/qq_daddy_manager.py status|mirrors|slots|plan|install|verify|test-matrix`.

## 6. CN mirror policy

CN mirrors are enabled by default. The Manager shuffles a pool containing Tsinghua TUNA, Aliyun, USTC, Tencent Cloud, Huawei Cloud, and BFSU, then fails over across the pool before official PyPI. Use `--no-cn` or the GUI control to select official upstreams explicitly.

| Resource | First choice | Fallback/integrity |
| --- | --- | --- |
| Python wheels | Randomized CN PyPI pool | `https://pypi.org/simple` after CN failover |
| Hugging Face models | `https://hf-mirror.com` (`HF_ENDPOINT`) | `https://huggingface.co`; manifest SHA-256 |
| Qing Audio models/stems/runtimes | Public Qing Audio release assets when no CN equivalent exists | User-supplied local path/mirror; SHA-256 is fail-closed unless explicitly overridden |
| Python installer | Official python.org installer or an available trusted mirror | Official upstream; verify signature/hash |

A mirror changes download location, not package or model licensing. Review [GPU and slots](gpu-and-slots.md) before downloading large or redistribution-restricted assets.
