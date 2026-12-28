# Qing Audio — QQ Daddy Slim Manual

The trilingual user and architecture manual for **QQ Daddy Slim**, built with Sphinx, MyST Markdown, Furo, and sphinx-design. The manual is available in English, Simplified Chinese, and Japanese, and distinguishes implemented features from partial, planned, and out-of-scope work.

- Documentation source: `docs/source/`
- Application source: [Qing-Audio/qq-daddy-slim](https://github.com/Qing-Audio/qq-daddy-slim)
- Public downloads: [Qing-Audio/qq-daddy-slim-release](https://github.com/Qing-Audio/qq-daddy-slim-release/releases)
- Documentation template: [brucekomike/furo-embeded](https://github.com/brucekomike/furo-embeded) at `ac7d375`

## Local build

From the repository root, either create the template's shell environment or use your own virtual environment:

```bash
bash bin/venv.sh
python -m pip install -r docs/requirements.txt
make -C docs html
```

`bin/venv.sh` creates `$HOME/.venv` when needed and starts a shell with it activated. To keep everything inside this checkout instead:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r docs/requirements.txt
make -C docs html
```

The browser-language landing page is written to `docs/build/html/index.html`, with the English manual at `docs/build/html/manual.html`. A direct build of all three editions is:

```bash
python bin/build-docs.py
```

### Windows Git Bash notes

Use `python` rather than `python3` if `python3` opens the Microsoft Store stub. Activate the checkout environment with:

```bash
source .venv/Scripts/activate
python -m pip install -r docs/requirements.txt
make -C docs html
```

If `make` is unavailable, run `python bin/build-docs.py` after activation. In Command Prompt, activate with `.venv\Scripts\activate`; in PowerShell, use `.venv\Scripts\Activate.ps1`.

For a live-reloading local server, run `bash bin/live-docs.sh` with the environment activated.

## Enable GitHub Pages

The included Actions workflow deploys with the native GitHub Pages method. After the repository exists on GitHub, authenticate `gh` with an account that can administer repository Pages, inspect the read-only plan, and then apply it:

```bash
bin/enable-gh-pages.sh --repo Qing-Audio/qq-daddy-slim-docs
bin/enable-gh-pages.sh --repo Qing-Audio/qq-daddy-slim-docs --apply
```

The first site deployment still requires a successful run of `.github/workflows/build.yml` on `main`.

## Languages and layout

The manual uses the template's built-in sidebar language switcher
(`docs/source/_templates/sidebar/version-language-selector.html`, populated per page by
`docs/source/conf.py` via the `html-page-context` hook).

- `/` serves the upstream `version-landing.html` template. After a cancellable
  10-second countdown, it opens the latest manual in the browser's preferred
  available language, falling back to English.
- **English is the main edition** and lives at root-relative paths such as
  `manual.html`, `install.html`, and `features.html`; its home source is
  `docs/source/manual.md`.
- **简体中文** and **日本語** are gettext catalogs under
  `docs/source/locale/<language>/LC_MESSAGES/` and deploy below `zh_CN/` and
  `ja_JP/` respectively.
- The selector links between **Latest (main)** and **v0.5** when the `v0.5`
  branch exists on GitHub. Actions skips the archived build and hides its
  selector entry until that branch is published; once available, it places the
  frozen v0.5 site below `/v0.5/`. Untranslated strings fall back to English.

## Translation workflow

After changing English source text, regenerate the message templates and update both
translation catalogs:

```bash
python -m sphinx -b gettext docs/source docs/build/gettext
sphinx-intl update -p docs/build/gettext -d docs/source/locale -l zh_CN -l ja_JP
```

Edit the `msgstr` values in `docs/source/locale/zh_CN/LC_MESSAGES/` and
`docs/source/locale/ja_JP/LC_MESSAGES/`. Keep inline markup, links, and code tokens from
each `msgid` intact. Build all language editions with `python bin/build-docs.py` or
`make -C docs html`.

## Manual status

Content is based on the local `qq-daddy-slim` source at `3cc93ee`, QQ-Daddy upstream source at `c5a5cf1`, the v0.5 route specification, and the current local release catalog. The catalog identifies Windows stable version `0.3.0`; some source features are newer development work, while macOS netinstall entries still point to the published `v0.1.0` assets. Each page labels these differences rather than presenting plans as shipped features.
