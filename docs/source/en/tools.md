# MCP and CLI tools

## Local Slim MCP server

`src/qq_daddy_mcp.py` is a pure-stdlib JSON-RPC 2.0 stdio server implementing MCP protocol `2024-11-05`. It currently exposes **21 tools**. Most are read-only or planning operations; `reaper_create_rpp` writes a new project and `reaper_render_cli` launches an installed REAPER process.

A client configuration should use paths appropriate to the local installation, not another user's hardcoded directories:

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

Run the server directly only for stdio diagnostics; it expects JSON-RPC messages on standard input:

```bash
python src/qq_daddy_mcp.py --workspace /path/to/audio-workspace
```

### Environment, features, and slots

| MCP tool | Purpose |
| --- | --- |
| `features_list` | List optional features, dependencies, per-architecture sizes, and checksum status |
| `features_plan` | Resolve a transitive feature download plan, defaulting to CN mirrors |
| `env_status` | Report resolved core/stem Python interpreters, workspace venv, and persistent asset paths |
| `pitch_backends` | List and probe pitch providers, with optional preferred selection |
| `manager_status` | Inspect the shared Python 3.15 environment and saved Manager state |
| `manager_plan` | Build a slot/profile dependency plan and randomized mirror failover chain |
| `manager_slots` | List, validate, or probe the five capability slots |
| `manager_test_matrix` | Validate built-in slot presets and optionally probe their runtime availability |

### Project, DAW, MIDI, and mixdown inspection

| MCP tool | Purpose |
| --- | --- |
| `project_formats` | List project-api adapters and their declared read/write status |
| `daw_detect` | Detect one project format or list all 13 registry entries |
| `project_diagnose` | Run allowlisted, aggregate-only diagnostics and SHA-256 consistency checks |
| `mixdown_inspect` | Inspect a saved mixdown plan for bus/layout, insert, RIFF, and safety blockers |
| `ardour_inspect` | Parse an `.ardour` XML session read-only |
| `reaper_inspect` | Inspect `.rpp` tempo, tracks, FX, items, markers, and regions read-only |
| `midi_inspect` | Inspect SMF structure, tempo map, tracks, and note counts read-only |
| `xml_session_inspect` | Inspect supported XML-based `.als`, `.dawproject`, `.ardour`, and `.xml` files read-only |
| `cpr_inspect` | Inspect Cubase/Nuendo `.cpr`/`.npr` RIF2/RIFX timing, tracks, and event counts read-only |

### REAPER output and preset planning

| MCP tool | Purpose | Side effect |
| --- | --- | --- |
| `reaper_create_rpp` | Create a renderable `.rpp` with tracks, MIDI/WAV items, markers, sends, FX chunks, and render bounds | Writes the requested output file and reports tag/chunk checks |
| `reaper_render_cli` | Run `reaper.exe -renderproject`, validate non-empty WAV output, and flag silence | Starts a local REAPER subprocess and writes rendered media |
| `komplete_preset_parse` | Parse NI/VST preset metadata or captured state and explain opaque Kontakt/Battery payloads | Read-only; may request a host-state capture workflow |
| `preset_inject_plan` | Analyze captured NI states or inspect one source before offline REAPER/Ardour injection | Planning/read-only; actual injection is exposed through CLI modules |

The local MCP server does **not** expose every CLI editor as an MCP tool. In particular, use the CLI for Ableton/Studio One surgical edits, general MIDI edits, and actual preset injection.

## Command-line surfaces

All commands below run from the `qq-daddy-slim` source/application directory with the intended Python environment selected.

### Manager, slots, and MCP control

```bash
python src/qq_daddy_manager.py status
python src/qq_daddy_manager.py mirrors
python src/qq_daddy_manager.py slots --preset py315-dsp
python src/qq_daddy_manager.py plan --preset py315-dsp
python src/qq_daddy_manager.py install --preset py315-dsp --dry-run
python src/qq_daddy_manager.py verify --preset py315-dsp
python src/qq_daddy_manager.py test-matrix --no-probe
```

Global `--venv` selects a custom environment. `slots --set pitch=torchcrepe` and similar overrides change one backend; `daw_io` also supports multiple selections. `macos-wrapper status|build|test|launch` manages the sibling Swift wrapper when that repository is available.

```bash
python src/qq_daddy_slots.py list
python src/qq_daddy_slots.py validate --preset py315-dsp
python src/qq_daddy_slots.py probe --preset py315-dsp --python /path/to/venv/bin/python
python src/qq_daddy_slots.py test-matrix --no-probe
```

The `audio-hub-mcp` process controller provides `status`, `start`, `stop`, and `config`:

```bash
python src/qq_daddy_mcp_control.py status
python src/qq_daddy_mcp_control.py start --workspace /path/to/audio-workspace
python src/qq_daddy_mcp_control.py config
python src/qq_daddy_mcp_control.py stop
```

The default HTTP target is `127.0.0.1:4830`. Keep it on loopback where possible. For a macOS client, prefer SSH port forwarding over exposing the server to a LAN; pass authentication tokens through a protected environment/configuration mechanism, never in documentation or committed files.

### Project and offline format tools

```bash
# Extensible project API: Ardour read support, explicit stubs for unimplemented formats
python src/qq_daddy_project_api.py transfer_formats
python src/qq_daddy_project_api.py summary --path /path/to/session.ardour
python src/qq_daddy_project_api.py query --path /path/to/session.ardour --section routes

# Ableton: inspect, set-tempo, rename-track (edits default to dry-run)
python src/qq_daddy_ableton.py inspect /path/to/set.als
python src/qq_daddy_ableton.py set-tempo /path/to/set.als 120 --out /path/to/copy.als --apply

# Studio One: inspect and copy-safe rename-track
python src/qq_daddy_studio_song.py inspect /path/to/project.song
python src/qq_daddy_studio_song.py rename-track /path/to/project.song Old New --out /path/to/copy.song --apply

# REAPER: safe tempo/rename edits and FX/marker inspection
python src/qq_daddy_reaper_edit.py set-tempo /path/to/project.rpp 120 --out /path/to/copy.rpp --apply
python src/qq_daddy_reaper_edit.py rename-track /path/to/project.rpp Old New --out /path/to/copy.rpp --apply
python src/qq_daddy_reaper_edit.py list-fx /path/to/project.rpp
python src/qq_daddy_reaper_edit.py list-markers /path/to/project.rpp

# Standard MIDI: inspect and write a separately selected output
python src/qq_daddy_midi_edit.py inspect /path/to/notes.mid
python src/qq_daddy_midi_edit.py edit /path/to/notes.mid --out /path/to/edited.mid --transpose 12
```

Check each command's `--help` for exact edit flags. Dry-run defaults, output copies, atomic writes, backups, and readback checks are part of the safety boundary; never assume an unsupported `project_api.py apply` operation will write a file.

### Plug-in libraries and presets

- `qq_daddy_plugins.py` scans and queries local VST3, VST2, CLAP, and AAX catalogs.
- `qq_daddy_lib_parse.py` parses supported local instrument/preset libraries into the plug-in index database.
- `qq_daddy_lib_harvest.py` harvests Ardour, REAPER, and standalone VST3 preset metadata.
- `qq_daddy_nksf_extract.py` extracts NI `.nksf` RIFF/NIKS and `PCHK` information.
- `qq_daddy_preset_inject.py` provides `analyze`, `inspect`, `build-rpp`, `append-rpp`, `replace-rpp`, and `inject-ardour`.

Opaque Kontakt/Battery `4KIN` state cannot be synthesized reliably from generic automation slots. Load the preset in the authorized host, save a session to capture its state, and use that captured state for the documented offline operation. `qq_daddy_prism_host.py` is an optional Python wrapper around an externally installed Prism host, not a bundled Prism download.

## Standalone repositories and the v0.5 adapter route

The architectural direction is a thin `audio-hub-mcp` plus independent DAW adapters. Each adapter owns both CLI and standalone MCP entry points and can run without the hub. **Planned rows below are not claims that all named repositories or tools already exist.**

| Repository or family | Role | Current route/status |
| --- | --- | --- |
| `audio-hub-mcp` | Shared HTTP/stdio MCP server, `audio-hub` CLI, cross-DAW orchestration, analysis, workspace tools, adapter discovery | Existing sibling; thin-hub and `offline|online|both` filtering are part of v0.5 |
| `qd-reaper-offline` | `.rpp` create/read/edit/render and offline automation | Planned extraction from Slim/upstream/Ardour-related tooling |
| `qd-reaper-online` | Opt-in ReaScript Lua mailbox, guarded live controls, undo, online automation | Planned from upstream v1.5.44 |
| `qd-ardour-offline` | `.ardour` inspection, new-session/populate/export CLI | Planned split from existing Ardour tooling |
| `qd-ardour-online` | Ardour HTTP/Lua bridge and guarded live operations | Planned |
| `qd-sv2-offline` / `qd-sv2-online` | Synthesizer V 2 saved-project tools and live mailbox operations | Planned split |
| `qd-cubase-offline` | `.cpr`/`.npr` inspection, mixdown, processing history, arrangement, offline automation | Planned evolution from Cubase/upstream modules |
| `qd-cubase-online` | Future MIDI Remote/DirectAccess control | Planned future work, not current Slim functionality |
| `qd-logic-offline` | Logic read-only inspection, AU inventory, audit, media verification, target comparison | Planned v0.5 extraction |
| `qd-studio-offline` | Studio One/Fender `.song` inspect/edit/compose | Planned; online MCU remains optional/experimental |
| `qd-xml-session-offline` / `qd-mixer1-online` | Optional Ableton/Bitwig/Live XML and mixer SysEx routes | Optional later split |
| `qq-daddy-mcp-client` | Zero-dependency macOS stdio-to-HTTP/SSE client bridge | Existing separate client; does not own DAW tools |
| `plugin-index-mcp` | Standalone plug-in/library/preset index and MCP tools | Existing specialist; Slim scanner/parser/injection consolidation is partial |
| `audio-mcp-releases` / `qing-releases` | Wheel/artifact distribution and unified catalog | Distribution infrastructure, not CLI/MCP tool owners |

### Offline versus online safety contract

- **Offline** tools operate on saved files, use copy-on-write/atomic output where supported, and do not require a running DAW. They cannot see unsaved session edits.
- **Online** tools require an explicitly enabled bridge, read-before-write state, short-lived target tokens, confirmation, and scoped undo. A timeout must not be blindly retried because the original operation may have succeeded.
- CLI names follow `audio-hub offline <daw> <action>` and `audio-hub online <daw> <action>` in the planned route. MCP names use `<daw>_offline_<action>` and `<daw>_online_<action>`; legacy aliases are transitional.
- Project composers belong to offline adapters. The hub coordinates source export, target composition, verification, and explicit loss/unsupported-feature reports rather than pretending to be a lossless universal converter.
