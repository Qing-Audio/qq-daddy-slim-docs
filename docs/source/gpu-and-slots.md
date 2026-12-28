# GPU and capability slots

QQ Daddy Slim separates optional capabilities into five backends slots. The default is deliberately small: algorithmic pitch, no stem engine, MIDI file support, read-only Ardour XML, and stdlib file dialogs.

```json
{
  "pitch": "pyin-dsp",
  "stems": "disabled",
  "midi": "mido-file",
  "daw_io": "ardour-xml",
  "gui_dnd": "tk-filedialog"
}
```

A backend ID describes a runtime adapter and its dependency plan. It does not guarantee that its external executable, model, DAW, or plug-in is installed. Use **Plan**, **Install**, **Verify**, and **Test Combinations** in the Manager, or the CLI probes below.

## Backend catalog

### `pitch` — audio-to-MIDI and F0 transcription

| Backend | Runtime | Python 3.15 status and requirements |
| --- | --- | --- |
| `pyin-dsp` | In-process Python 3.15 | Default; `numpy`, `scipy`, `soundfile`, `librosa`; algorithmic monophonic F0 without ML weights |
| `torchcrepe` | In-process Python 3.15 | `torch`, `torchaudio`, `torchcrepe`, NumPy/SciPy; optional neural monophonic F0, with MPS where supported |
| `rmvpe` | In-process Python 3.15 | `torch`, NumPy/SciPy; robust vocal F0 selection, model/runtime availability still requires probing |
| `coreml-pitch` | External native CLI | Apple silicon CoreML route; requires `QQ_DADDY_COREML_PITCH_BIN` or the managed `qq-pitch-coreml` executable |
| `basic-pitch-onnx` | Isolated Python 3.11 subprocess | **Deprecated compatibility route** using `onnxruntime` and external `nmp.onnx` |
| `concert-notes-onnx` | Isolated Python 3.11 subprocess | **Deprecated compatibility route** using `onnxruntime` and external `concert-notes.onnx` |
| `disabled` | None | No pitch transcription dependencies |

`fcpe`/`torchfcpe`, `yourmt3+`/`mt3`, `onnx2torch`, OpenVINO, and `tract` have been researched as Python 3.15 candidates but are **not implemented slot adapters**. Do not select them as if they were registered backends.

### `stems` — source separation

| Backend | Runtime | Python 3.15 status and requirements |
| --- | --- | --- |
| `demucs-torch` | In-process Python 3.15 | Demucs 4.1+ with PyTorch/torchaudio; no legacy `diffq` requirement |
| `msst-torch` | In-process Python 3.15 | PyTorch/torchaudio plus MSST support packages and separately obtained checkpoints |
| `audio-separator-subproc` | Isolated Python 3.11 subprocess | Legacy full stem stack; heavy dependencies and external workers/models |
| `onnx-stems-subproc` | Isolated Python 3.11 subprocess | **Deprecated** ONNX worker route; requires legacy runtime and assets |
| `disabled` | None | Default; no stem runtime or model download |

`qq_daddy_stem_io.py` supplies the common WAV/MP3 boundary, RF64 size handling, output verification, cooperative cancellation, and collision-safe publication. It calls the installed stem catalog/engine; it is not itself a bundled separation model.

### `midi` — file and live-port I/O

| Backend | Runtime | Python 3.15 status and requirements |
| --- | --- | --- |
| `mido-file` | In-process Python 3.15 | Default; pure-Python MIDI file/message handling |
| `coremidi-native` | In-process Python 3.15 | `mido` and `pyobjc-framework-CoreMIDI` on macOS; native live MIDI ports |
| `rtmidi2` | Isolated Python 3.11 subprocess | No Python 3.15 wheel in the verified matrix; use only through legacy isolation |
| `python-rtmidi-subproc` | Isolated Python 3.11 subprocess | Legacy live MIDI route where Python 3.15 wheels are unavailable |
| `disabled` | None | No MIDI backend |

The stdlib `qq_daddy_midi_edit.py` inspector/editor works independently of the optional `mido` slot dependency.

### `daw_io` — project/session integration

| Backend | Runtime | Python 3.15 status and requirements |
| --- | --- | --- |
| `ardour-xml` | In-process Python 3.15 | Default; stdlib-only read-only `.ardour` XML inspection |
| `reaper-rpp` | In-process Python 3.15 | Stdlib `.rpp` text parser; offline editing/render support is provided by separate modules |
| `osc-bridge` | In-process Python 3.15 | `python-osc` UDP bridge; not proof of live write support for every DAW |
| `disabled` | None | Disable DAW integration |

`daw_io` is multi-select. For example, Ardour XML and REAPER RPP can coexist. An empty selection normalizes to `disabled`.

### `gui_dnd` — desktop/browser file input

| Backend | Runtime | Python 3.15 status and requirements |
| --- | --- | --- |
| `tk-filedialog` | In-process Python 3.15 | Default; stdlib Tk/ttk file dialogs using the interpreter's bundled Tcl/Tk |
| `tkinterdnd2` | In-process Python 3.15 | `tkinterdnd2>=0.7.0`; native drag-and-drop verified with Tk 9.1/tkdnd 2.10.3 |
| `web-upload` | In-process Python 3.15 | Localhost Web UI using stdlib HTTP; no external CDN |
| `disabled` | None | Headless CLI/MCP only |

## Presets and verification

| Preset | Main selection |
| --- | --- |
| `py315-minimal` | Pitch/stems/MIDI disabled, Ardour XML, Tk file dialog |
| `py315-dsp` | pYIN, no stems, mido, Ardour XML, Tk file dialog |
| `py315-full-torch` | TorchCREPE, MSST, mido, Ardour XML, Tk file dialog |
| `hybrid-apple-silicon` | CoreML pitch CLI, MSST, CoreMIDI, Ardour XML, Tk file dialog |
| `legacy-py311-onnx` | Deprecated Basic Pitch ONNX, legacy audio-separator, legacy rtmidi, Ardour XML, tkinterdnd2 |

```bash
python src/qq_daddy_manager.py slots --preset py315-dsp
python src/qq_daddy_manager.py plan --preset py315-dsp
python src/qq_daddy_manager.py slots --preset py315-dsp --probe
python src/qq_daddy_manager.py test-matrix --no-probe
python src/qq_daddy_manager.py verify --preset py315-dsp
```

A successful schema validation only says the IDs and combinations are known. A runtime probe additionally checks interpreter imports, required native CLIs, and model paths. Test combinations with `--no-probe` when you need an offline structural check.

## Python 3.15 core versus isolated Python 3.11

Keep these environments separate:

| Environment | Purpose | Rule |
| --- | --- | --- |
| Python 3.15.3 core | Tk/Web Manager, stdlib tools, DSP, native PyTorch/MPS/CoreMIDI backends | Primary host; use official Python with working Tcl/Tk |
| Python 3.11 legacy worker | Old ONNX, rtmidi, or audio-separator dependencies | Optional compatibility subprocess, not the core venv |
| Separate MCP environment | `audio-hub-mcp` and sibling MCP dependencies | Keep its own supported Python/ABI; communicate over stdio/HTTP/CLI rather than mixing site-packages |

The verified compatibility work found no Python 3.15 wheels for `onnxruntime`, `python-rtmidi`, or legacy `diffq`. Therefore:

- **ONNX Runtime is deprecated for the Slim core.** Do not compile it silently into the Python 3.15 host.
- Prefer pYIN, TorchCREPE, Demucs, MSST, CoreML, or mido/CoreMIDI as appropriate.
- Use a Python 3.11 subprocess only when an exact legacy model/workflow requires it and its assets/license are available.
- `onnx2torch`, OpenVINO, and `tract` are migration candidates, not completed adapters. Numerical parity must be tested per model before replacing a legacy backend.

Useful overrides include `QQ_DADDY_CORE_PYTHON`, `QQ_DADDY_STEM_PYTHON`, `QQ_DADDY_STEM_ENGINE`, `QQ_DADDY_VENV_PATH`, and `QQ_DADDY_STEM_ROOT`. The legacy `QQ_DADDY_PITCH_MODEL`, `QQ_DADDY_DRUM_MODEL`, `QQ_DADDY_DRUM6_MODEL`, and `QQ_DADDY_SONG_MODELS` variables select explicit model paths where supported.

## GPU and persistent asset repositories

| Repository | Content | GPU/runtime guidance |
| --- | --- | --- |
| `qq-daddy-models` | Model manifests and on-demand assets such as `concert-notes.onnx`, `nmp.onnx`, and stem checkpoint references | Models are not bundled in Slim; prefer CN/HF mirrors where pinned and verify full SHA-256 values |
| `qq-daddy-stems` | `worker-arm64`, `worker-x86_64`, stem runtime manifests and engine packages | Match worker architecture and engine; workers and runtimes are separate downloads |
| `qq-daddy-runtimes` | Optional Windows CUDA/cuDNN packs, CI Python inputs, SDK references, optional wheels | CUDA/cuDNN is optional and external; do not copy it into the core app package |
| `qq-daddy-slim` | Application, backend registry, environment resolver, stem I/O boundary | Contains no promise that every backend supports GPU acceleration |

On Apple silicon, native PyTorch builds may use **MPS** for supported TorchCREPE/Demucs/MSST operations. On Windows, CUDA and cuDNN versions must match the selected PyTorch/engine build and GPU driver. CPU remains a valid fallback for supported engines. GPU availability does not remove model compatibility, memory, or licensing checks.

## Licenses and provenance

Licensing is per source file and per asset, not inherited automatically from a repository name or download mirror.

- `src/qq_daddy_stem_io.py` is derived from QQ-Daddy v1.5.44 at pinned commit `cbba6dc` and carries `LicenseRef-Qing-Audio-NC-Source-Share-1.0`. `docs/provenance.md` records the source and change notice.
- The Qing Audio Non-Commercial Source-Share License 1.0 prohibits commercial use and includes corresponding-source, attribution/change-notice, and share-alike requirements. It is not an OSI-approved open-source license.
- The Slim source checkout's provenance document states that adding a root license remains an owner decision. Do not label all Slim code MIT, BSD, GPL, or Apache based on the documentation template.
- Model weights, sample libraries, DAW/plug-in binaries, SDKs, CUDA/cuDNN, and other third-party components retain their own terms. Some model redistribution rights require confirmation; do not bundle or republish unverified weights.
- The BSD license included with this manual's Furo template covers the template as identified there. It does **not** relicense QQ-Daddy-derived application code or third-party models.

Before distributing a derived adapter or release, record the source commit/tag, preserve required notices and corresponding source, classify third-party content separately, and stop for owner confirmation when provenance or redistribution rights are unclear.
