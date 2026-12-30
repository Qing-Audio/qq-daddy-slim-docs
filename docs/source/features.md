# Full feature matrix

This matrix compares QQ-Daddy upstream 1.5.44-era capabilities with the current Slim source. **Available** means the named Slim implementation exists, within the limits in the notes. **Partial** means a narrower subset or an integration with missing pieces. **Planned** means a documented route without a complete current implementation. **Not in scope** means it is not assigned to the current Slim/v0.5 implementation route.

```{note} Read the notes, not just the status
A format can be detectable without being readable, readable without being writable, and writable without supporting upstream's full arrangement, plug-in, or transfer semantics. Source availability also does not replace real-DAW validation or third-party licensing checks.
```

## Product shell and management UI

| Product/feature domain | QQ-Daddy upstream capability | qq-daddy-slim status | Target repo | Notes |
| --- | --- | --- | --- | --- |
| Main desktop product | Full Lite/Full desktop app, Score Editor, transfer, stem UI | **Partial** | `qq-daddy-slim` | Slim supplies operations/manager interfaces, not the complete upstream product UI |
| Tk Manager | Legacy bundled application settings | **Available** | `qq-daddy-slim` | Pure stdlib Tk/ttk manager for venvs, mirrors, slots, logs, library tools, and MCP controls |
| Localhost Web UI | Upstream desktop-oriented workflow | **Available** | `qq-daddy-slim` | `127.0.0.1:8766`, stdlib HTTP, no external CDN, CSRF-protected POST routes |
| Custom core/stem venv | Primarily fixed or bundled legacy paths | **Available** | `qq-daddy-slim` | CLI flags, bootstrap scripts, `env-config.json`, installer/launcher state, and environment overrides |
| CN mirror failover | Conventional upstream dependency downloads | **Available** | `qq-daddy-slim` | Randomized six-mirror PyPI pool, HF mirror default, official fallback, SHA-256 policy |
| English/zh-CN application UI | Bilingual upstream application | **Available** | `qq-daddy-slim` | Live Tk/Web locale controls; this trilingual manual does not imply a Japanese application UI |
| Modular asset architecture | Monolithic app/resource bundles | **Available** | `qq-daddy-slim`, `qq-daddy-models`, `qq-daddy-stems`, `qq-daddy-runtimes` | Application, models, workers, and GPU/runtime inputs have separate repositories and release cadence |
| Source provenance and licensing | Current upstream NC Source-Share license and third-party notices | **Partial** | `qq-daddy-slim`, each derived repo | `docs/provenance.md` records the v1.5.44 `stem_io` port; Slim root licensing remains an owner decision and model rights are separate |

## Five capability slots

| Product/feature domain | QQ-Daddy upstream capability | qq-daddy-slim status | Target repo | Notes |
| --- | --- | --- | --- | --- |
| `pitch` slot | Integrated transcription models and Score Editor | **Partial** | `qq-daddy-slim`, `qq-daddy-models` | Backend registry supports pYIN, TorchCREPE, RMVPE, CoreML CLI, deprecated ONNX workers, and disabled; full editor parity is absent |
| `stems` slot | Full edition bundles engines and stem resources | **Partial** | `qq-daddy-slim`, `qq-daddy-stems`, `qq-daddy-models` | Native Demucs/MSST selections and legacy subprocess options exist; engines/models remain external and optional |
| `midi` slot | MIDI file/live-port support in the monolithic runtime | **Available** | `qq-daddy-slim` | `mido-file`, macOS CoreMIDI, isolated legacy rtmidi backends, and disabled are registered |
| `daw_io` slot | Format-specific upstream readers/writers and live adapters | **Available** | `qq-daddy-slim` | Multi-select Ardour XML, REAPER RPP, OSC bridge, or disabled; this is a backend selector, not full DAW parity |
| `gui_dnd` slot | Desktop file input and editor UI | **Available** | `qq-daddy-slim` | Stdlib file dialog, localhost web upload, `tkinterdnd2`, or headless/disabled |
| Slot persistence and matrix tests | Not exposed as a modular backend matrix | **Available** | `qq-daddy-slim` | JSON persistence, package resolution, validation, availability probes, presets, and `test-matrix` |

## DAW formats and project files

| Product/feature domain | QQ-Daddy upstream capability | qq-daddy-slim status | Target repo | Notes |
| --- | --- | --- | --- | --- |
| DAW format registry | Broad native/exchange format project API | **Available** | `qq-daddy-slim` | Detection registry covers 13 format IDs using extensions, bundle structure, and selected magic bytes |
| Ableton Live `.als` | Arrangement read/edit, media relink, transfer, limited preview | **Partial** | `qq-daddy-slim`; later `qd-xml-session-offline` | Stdlib inspection plus dry-run-default tempo and track-rename editing; full upstream arrangement/device transfer is not ported |
| Ardour `.ardour` | Session inspection and selected upstream edits | **Partial** | `qq-daddy-slim`; later `qd-ardour-offline` | Read-only XML session adapter and mix/preset-related helpers; general session writing and live OSC control are not complete |
| Cubase/Nuendo `.cpr`/`.npr` | Native project creation/editing, notes, mixer, arrangement, transfer | **Partial** | `qq-daddy-slim`; later `qd-cubase-offline` | RIF2/RIFX inspection, track/timing/event inventory, mixdown helpers, and UI-decoupled safety logic; full native writer and Pattern decoding are missing |
| REAPER offline `.rpp` | Create/read/edit projects, embedded MIDI, transfer, headless render | **Partial** | `qq-daddy-slim`; later `qd-reaper-offline` | Inspection, creation, safe tempo/track edits, preset operations, and `reaper.exe -renderproject` exist; complete upstream editing/transfer coverage does not |
| REAPER online | Opt-in REAPER 7 ReaScript live read/write with guarded tokens | **Planned** | `qd-reaper-online` | v0.5 assigns the upstream Lua mailbox bridge to a new online adapter; it is not a current Slim live-control tool |
| Logic Pro `.logicx` | Native read/write subsets, arrangement transfer, audit and media checks | **Planned** | `qd-logic-offline` | Slim currently has format/bundle detection; the v0.5 read-only suite remains to be split from upstream |
| Studio One/Fender `.song` | Native inspection/editing, notes/clips, template transfer, experimental MCU | **Partial** | `qq-daddy-slim`; later `qd-studio-offline` | Safe ZIP/XML inspection and track rename exist; full note/clip/template writing and online MCU are not ported |
| FL Studio `.flp` | Native create/read/edit and playlist/pattern transfer | **Not in scope** | `QQ-Daddy`; future adapter unassigned | Slim detects the format only; no current v0.5 FL adapter is assigned |
| Pro Tools `.ptx` and AAF | Experimental timeline/audio interchange | **Not in scope** | `QQ-Daddy`; future adapter unassigned | Detection only in Slim; upstream interoperability is experimental and no Slim writer is planned in v0.5 |
| ACE Studio `.acep` | Project conversion to/from selected Steinberg/DAWproject formats | **Not in scope** | `QQ-Daddy`; future adapter unassigned | Detection only in Slim; vocal synthesis and singer-state reconstruction are separate problems |
| Bitwig `.bwproject` | Native read-only inspection and limited experimental live control | **Not in scope** | `QQ-Daddy`; future adapter unassigned | Slim detection does not provide native arrangement editing |
| DAWproject exchange | Read/edit selected clips, notes, mix fields, markers, automation | **Partial** | `qq-daddy-slim`; optional `qd-xml-session-offline` | Generic XML/ZIP inspection is present; upstream's full editable exchange mapping is not ported |

## MIDI, audio, models, and rendering

| Product/feature domain | QQ-Daddy upstream capability | qq-daddy-slim status | Target repo | Notes |
| --- | --- | --- | --- | --- |
| Standard MIDI inspection/editing | Note, controller, bend, tempo/meter, and project-embedded MIDI tools | **Available** | `qq-daddy-slim` | Pure stdlib SMF 0/1 inspection and non-destructive note transpose, velocity, quantization, range, and channel edits; not the whole upstream editor |
| Audio-to-MIDI transcription | Multiple recognition profiles, editable `.qqscore`, ARA/Prism workflows | **Partial** | `qq-daddy-slim`, `qq-daddy-models` | Pitch provider protocol/backends exist; the complete Score Editor and cross-mode freeze workflow remain upstream |
| Prism reference capture | Optional Windows Prism comparison and editable reference take | **Partial** | `qq-daddy-slim` | Optional wrapper for an externally installed `prism-archive-host.exe`; Prism is not bundled and the integrated editor is not ported |
| Stem input/output boundary | WAV/MP3 separation, format preservation/conversion, RF64 and decode checks | **Available** | `qq-daddy-slim` | `qq_daddy_stem_io.py` ports the v1.5.44 boundary with cancellation and collision-safe publication |
| Stem engines and model catalog | Integrated karaoke, song, drum, MSST/Demucs workflows | **Partial** | `qq-daddy-stems`, `qq-daddy-models`, `qq-daddy-runtimes` | Slim selects backends and resolves assets; actual workers, weights, and optional GPU packs are downloaded separately |
| Audio analysis and mixdown preflight | Saved-project bus/insert/media checks and full preview analysis | **Partial** | `qq-daddy-slim`; shared analysis later in `audio-hub-mcp` | Read-only mixdown bus and blocker inspection exists; complete upstream listening and display analysis is not reproduced |
| Offline VST3 effect render | Isolated VST3 processing from saved state using native host binaries | **Planned** | Optional native host, `audio-hub-mcp`, adapter repos | No current Slim bundled `QQDaddyHost` render pipeline; REAPER's own CLI render is a separate available path |
| Offline instrument streaming | Continuous VST3 note/CC preview and streaming metrics | **Planned** | `qq-daddy-slim`, `audio-hub-mcp` | v0.5 assigns the QDS2 protocol and metrics work; a current integrated streaming implementation is not present |
| Plug-in displays and retained history | Isolated display capture plus permission-dependent history from supported plug-ins | **Planned** | Optional native host and `audio-hub-mcp` | Requires native host/plug-in cooperation and permission; no promise of parity for arbitrary plug-ins |
| Full project mixdown | Cubase/Nuendo Stereo Out export and REAPER master render | **Partial** | `qq-daddy-slim`; later DAW adapters | REAPER CLI render is implemented; Cubase has inspection/eligibility logic but not the complete upstream UI automation/export path |

## Transfer, arrangement, and plug-in libraries

| Product/feature domain | QQ-Daddy upstream capability | qq-daddy-slim status | Target repo | Notes |
| --- | --- | --- | --- | --- |
| Cross-DAW project transfer | Versioned conversion across multiple native and exchange formats | **Partial** | `audio-hub-mcp` plus offline adapters | Slim has selected same-format editors, not a universal codec; v0.5 plans explicit payloads and loss reports |
| Cubase/Nuendo arrangement | Track/folder identity, nested arrangement, offline processing history | **Planned** | `qd-cubase-offline` | Upstream `native_arrange`, graph fields, and bounded processing history are assigned to the adapter split |
| Plug-in scan/catalog | Local instrument/effect discovery and parameter/state tooling | **Available** | `qq-daddy-slim`; consolidate into `plugin-index-mcp` | Stdlib VST3/VST2/CLAP/AAX scanner, SQLite catalog, moduleinfo and NI metadata support |
| Preset parsing and injection | NI/VST3 state parsing and project preset application | **Available** | `qq-daddy-slim`; consolidate into `plugin-index-mcp` | NKSF/NKI/VST preset parsing and analyzed REAPER/Ardour injection paths exist; opaque 4KIN payloads require captured host state |
| Music Wand manual | Music knowledge guidance in the product | **Available** | `qq-daddy-slim`; possible future `music-rag-mcp` integration | Embedded data/query module is available in the Manager; it is not a replacement for a full RAG service |
| Agent prompt pack | Upstream edition-matched Agent ZIP and manuals | **Planned** | Separate prompt-assets package | Slim has an Open Prompt Assets shortcut but does not bundle a complete prompt pack |

## MCP and CLI surfaces

| Product/feature domain | QQ-Daddy upstream capability | qq-daddy-slim status | Target repo | Notes |
| --- | --- | --- | --- | --- |
| Slim stdio MCP server | Large upstream MCP/live-control surface | **Available** | `qq-daddy-slim` | 21 local tools for setup, slots, inspection, selected REAPER creation/render, and preset planning; see [Tools](tools.md) |
| Manager and format CLIs | Upstream project and desktop command surfaces | **Available** | `qq-daddy-slim` | Manager, slots, MCP control, Ableton, Studio One, REAPER, MIDI, library, preset, and project-api commands |
| Shared audio MCP hub | Multiple upstream domain tools | **Available** | `audio-hub-mcp` | Existing sibling HTTP/stdio orchestrator; v0.5 narrows it to shared orchestration/analysis and adapter discovery |
| Offline/online DAW adapters | Mixed upstream offline/live tool families | **Planned** | `qd-<daw>-offline`, `qd-<daw>-online` | REAPER, Ardour, SV2, Cubase, Logic, Studio, and optional XML/mixer routes are specified; not all repos are implemented |
| Remote macOS MCP client | Platform-specific local client setups | **Available** | `qq-daddy-mcp-client` | Separate zero-dependency stdio-to-HTTP/SSE bridge; transport client only, not a DAW tool owner |
| Specialist plug-in index MCP | Upstream plug-in/preset tools | **Partial** | `plugin-index-mcp` | Sibling service exists, while Slim still carries modules scheduled for consolidation |

## Packaging, release, and CI route

| Product/feature domain | QQ-Daddy upstream capability | qq-daddy-slim status | Target repo | Notes |
| --- | --- | --- | --- | --- |
| Windows Setup.exe | Monolithic Lite/Full installers | **Available** | `qq-daddy-slim`, `qq-daddy-slim-release` | Small Inno Setup x64 installer, native launcher, first-run environment setup, SHA-256 sidecar |
| Windows netinstall ZIP | Large runtime/model bundles | **Available** | `qq-daddy-slim`, `qq-daddy-slim-release` | Clean source payload without bundled Python, CUDA, or ONNX weights; catalog asset version can lag Setup.exe |
| macOS per-arch netinstall | Universal upstream application/resource archives | **Available** | `qq-daddy-slim-macos`, `qq-daddy-slim-release` | Separate arm64/x86_64 app-bundle ZIP entries; no immutable ML/GPU payload in the app release |
| macOS DMG | Upstream platform installers | **Planned** | Private `qq-daddy-slim-ci` → `qq-daddy-slim-release` | v0.5 assigns signed per-arch DMG packaging to private release CI; current catalog documents ZIPs |
| Public source CI | Upstream workflows changed/removed in current source | **Available** | `qq-daddy-slim` | GitHub-hosted Python 3.15 lint, unit tests, Tk smoke test, provenance check, and wheel dry-run |
| Release build automation | Monolithic release packaging | **Partial** | `qq-daddy-slim`, `qq-daddy-slim-release` | Manual Windows rebuild/publish helper exists; additional public manifest/macOS workflows remain placeholders |
| Private signing/native CI | Private build hosts and licensed DAW checks | **Planned** | `qq-daddy-slim-ci`, `audio-mcp-ci`, optional adapter/assets CI | Private workflow-dispatch packaging and scoped release tokens; never expose signing secrets to public PRs |
| Unified catalog and checksums | Release downloads and historical hashes | **Available** | `qq-daddy-slim-release`, `qing-releases` | `index.json` maps platform artifacts to release assets; every payload should have a full 64-hex SHA-256 sidecar |

## Cross-DAW & Host Feature Matrix

Summary of current and planned capabilities across supported DAWs, vocal hosts, and instrument engines (`v0.7` baseline with deferred items flagged as `Planned (v0.8)`).

| Capability | REAPER 7 | Ardour 9 | Cubase 11–16 | Logic Pro | Ableton Live | Studio One | Synthesizer V Studio 2 | Kontakt 8 / Komplete Kontrol (NI) |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Inspect / Parse Session | Yes | Yes | Partial | Planned (v0.8) | Partial | Partial | Yes | Partial |
| Lossless Copy-on-Write Edit | Yes | Partial | Partial | Planned (v0.8) | Partial | Partial | Yes | Partial |
| Create Project / Template | Yes | Partial | Partial | Planned (v0.8) | No | No | Yes | N/A |
| Offline Headless Render | Yes | Partial | No | No | No | No | Yes | Yes (via REAPER) |
| Live Online Bridge / MCP | Yes | Yes | Partial | No | No | No | Partial | Partial |
| Stem Export / Split | Yes | Partial | Partial | No | No | No | Partial | N/A |
| VST3 Harvest / Inject | Yes | Partial | Partial | No | No | No | Yes | Yes |
| VST2 / Built-in Harvest (ReaPlugs) | Yes | Partial | No | No | No | No | N/A | Partial |
| Native Preset / Chunk Builder | Yes | Partial | No | No | No | No | Yes | Yes |
| MIDI / Notes Read & Write | Yes | Partial | Partial | Planned (v0.8) | Partial | Partial | Yes | Planned (v0.8) |
| Automation Read & Write | Partial | Partial | Partial | Planned (v0.8) | No | No | Partial | No |
| `qd-session-ir` Lowering | Yes | Partial | Partial | Planned (v0.8) | Partial | Partial | Partial | N/A |
| 2-ch Stereo Default Guard | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Dark / Follow-System UI & Note Tools | Yes (Slim Tk) | Yes (Slim Tk) | Yes (Slim Tk) | Yes (Slim Tk) | Yes (Slim Tk) | Yes (Slim Tk) | Yes (Slim Tk) | Yes (Slim Tk) |

```{note} Reading this matrix
- **Yes** = implemented and verified in the current `v0.7` toolchain (CLI/MCP or host integration).
- **Partial** = inspection, subset editing, or external host assistance exists, without full upstream parity.
- **Planned (v0.8)** = documented route scheduled for `v0.8` or adapter split; see `v0.8-route.md`.
- **No** / **N/A** = not currently implemented or not applicable to that host type.
```
