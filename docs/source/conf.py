# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html
import os
import posixpath

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Qing Audio — QQ Daddy Slim Manual'
copyright = '2026, Qing Audio'
author = 'Qing Audio'
release = '0.3.0'
version = release
language = 'en'
root_doc = 'manual'
locale_dirs = ['locale/']
gettext_compact = False

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ["sphinx_inline_tabs",
"sphinxext.opengraph",
'sphinx_copybutton',
'myst_parser',
'sphinx.ext.githubpages',
'sphinx_design'
## change required >>>
#'sphinxcontrib.mermaid',
#'sphinx.ext.mathjax',
]
#mathjax_path = 'tex-svg.js'
## change required <<<

# uncomment the two lines upon to have extendsions.
# js file should placed at _static
# download from here:
# https://github.com/mathjax/MathJax/archive/master.zip

myst_enable_extensions = [#
    "amsmath",
    "colon_fence",
    "deflist",
    "dollarmath",
    "fieldlist",
    "html_admonition",
    "html_image",
    "linkify",
    "replacements",
    "smartquotes",
    "strikethrough",
    "substitution",
    "tasklist",
]
source_suffix = {
   '.rst': 'restructuredtext',
   '.txt': 'markdown',
   '.md': 'markdown',
   '': 'markdown',
}

templates_path = ['_templates']
exclude_patterns = ['_build', 'build', '**/__pycache__/**', 'Thumbs.db',
  '.gitignore', '.gitattributes', '.git', 'Makefile',
  '*.py', '*.bat', '*.sh', 'LICENSE',
  'requirements.txt', '*venv',
  'locale/**',
  '.DS_Store', '._*',
  '_static/**', '_templates/**',
]

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'furo'
html_static_path = ['_static']
# Furo's default sidebar plus the built-in language selector template shipped
# by the furo-embeded template. The selector data is filled per page in
# `_install_language_selector` below.
html_sidebars = {
    "**": [
        "sidebar/scroll-start.html",
        "sidebar/brand.html",
        "sidebar/search.html",
        "sidebar/navigation.html",
        "sidebar/ethical-ads.html",
        "sidebar/scroll-end.html",
        "sidebar/variant-selector.html",
        # Last, outside the scrolling navigation area, so it pins to the
        # bottom-left of the sidebar.
        "sidebar/version-language-selector.html",
    ]
}
## change required >>>
html_title = "Qing Audio — QQ Daddy Slim Manual"
html_last_updated_fmt = ''
html_css_files = [
        "footer.css",
        "version-language-selector.css",
        "language-selector-bottom.css",
        "print-expand.css",
        "progress.css",
]
html_js_files = [
        "print-expand.js",
]
html_theme_options = {
    # github config here,
    "source_repository": "https://github.com/Qing-Audio/qq-daddy-slim-docs",
    "source_branch": "main",
    "source_directory": "docs/source/",
    # key navigation
    "navigation_with_keys": True,
    # gitlab config here,
    #"source_view_link": "https://gitlab.change.this/OWNER/REPO/-/blob/main/docs/source/{filename}",
}
highlight_language = 'text'
#html_logo = '_static/logo.svg'
#html_favicon = '_static/frameworker.svg'
ogp_site_url = 'https://qing-audio.github.io/qq-daddy-slim-docs/'
#ogp_image = '_static/logo.svg'
#ogp_image_alt = 'site logo'
ogp_site_name = 'Qing Audio — QQ Daddy Slim Manual'
ogp_use_first_image = True
## change required <<<

# -- Options for EPUB / LaTeX output -----------------------------------------
# Exclude web search page and HTML-only CSS/JS, and expand interactive widgets
epub_exclude_files = ['search.html']

# -- Multilingual layout (English is the source language) --------------------
# Each language is built into its own output directory from the same sources;
# Sphinx loads translated strings from locale/<language>/LC_MESSAGES.
LANGUAGES = (
    {
        "code": "en",
        "name": "English",
        "prefix": "",
        "browser_tags": ["en"],
    },
    {
        "code": "zh_CN",
        "name": "简体中文",
        "prefix": "zh_CN",
        "browser_tags": ["zh", "zh-CN", "zh_CN"],
    },
    {
        "code": "ja_JP",
        "name": "日本語",
        "prefix": "ja_JP",
        "browser_tags": ["ja", "ja-JP", "ja_JP"],
    },
)
FALLBACK_LANGUAGE = "en"
DOCS_VERSION = os.environ.get("DOCS_VERSION", "main")
DOCS_INCLUDE_V05 = os.environ.get("DOCS_INCLUDE_V05", "true").lower() in {
    "1",
    "true",
    "yes",
}
DOC_VERSIONS = (
    {"code": "main", "name": "Latest (main)", "prefix": "", "home": "manual"},
) + (
    ({"code": "v0.5", "name": "v0.5", "prefix": "v0.5", "home": "index"},)
    if DOCS_INCLUDE_V05
    else ()
)
if DOCS_VERSION not in {item["code"] for item in DOC_VERSIONS}:
    raise ValueError(f"Unsupported DOCS_VERSION: {DOCS_VERSION}")


def _version_language_urls(version, page):
    """Return page URLs for every language in a documentation version."""
    return {
        lang["code"]: posixpath.join(
            version["prefix"], lang["prefix"], f"{page}.html"
        )
        for lang in LANGUAGES
    }


# Replace the normal root document with the upstream browser-language landing
# page. The manual itself remains available as manual.html in each language.
html_additional_pages = {"index": "version-landing.html"}
html_context = {
    "version_landing": {
        "title": project,
        "description": "Choose a language and documentation version.",
        "fallback_language": FALLBACK_LANGUAGE,
        "redirect_seconds": 10,
        "languages": [
            {
                "code": lang["code"],
                "name": lang["name"],
                "browser_tags": list(lang["browser_tags"]),
            }
            for lang in LANGUAGES
        ],
        "default_title": "Latest (main)",
        "default_urls": _version_language_urls(DOC_VERSIONS[0], "manual"),
        "versions": [
            {
                "name": version["name"],
                "ref": version["code"],
                "url": _version_language_urls(version, version["home"])["en"],
                "language_urls": _version_language_urls(version, version["home"]),
            }
            for version in DOC_VERSIONS
        ],
    }
}


def _install_language_selector(app, pagename, templatename, context, doctree):
    """Populate the sidebar language and version switcher for the current page."""
    language_code = app.config.language or FALLBACK_LANGUAGE
    current_lang = next(
        (lang for lang in LANGUAGES if lang["code"] == language_code),
        LANGUAGES[0],
    )
    current_version = next(item for item in DOC_VERSIONS if item["code"] == DOCS_VERSION)
    found = set(getattr(app.env, "found_docs", ()) or ())
    page = pagename if pagename in found else root_doc
    current_path = posixpath.join(
        current_version["prefix"],
        current_lang["prefix"],
        app.builder.get_target_uri(pagename),
    )
    current_dir = posixpath.dirname(current_path) or "."
    languages = []
    for lang in LANGUAGES:
        if lang["code"] == current_lang["code"]:
            url = "#"
        else:
            target_path = posixpath.join(
                current_version["prefix"],
                lang["prefix"],
                app.builder.get_target_uri(page),
            )
            url = posixpath.relpath(target_path, current_dir)
        languages.append(
            {
                "code": lang["code"],
                "name": lang["name"],
                "url": url,
                "current": lang["code"] == current_lang["code"],
                "browser_tags": list(lang["browser_tags"]),
            }
        )
    versions = []
    for version in DOC_VERSIONS:
        target = version["home"] if page == root_doc else page
        if version["code"] == current_version["code"]:
            url = "#"
        else:
            target_path = posixpath.join(
                version["prefix"],
                current_lang["prefix"],
                app.builder.get_target_uri(target),
            )
            url = posixpath.relpath(target_path, current_dir)
        versions.append(
            {
                "code": version["code"],
                "name": version["name"],
                "url": url,
                "current": version["code"] == current_version["code"],
            }
        )
    context["version_language_selector"] = {
        "languages": languages,
        "versions": versions,
        "source_url": f"https://github.com/Qing-Audio/qq-daddy-slim-docs/tree/{DOCS_VERSION}",
        "source_name": "GitHub repository",
    }


def _make_admonition(title_nodes, body_nodes):
    """Build a static admonition node from title and body nodes."""
    from docutils import nodes

    admonition = nodes.admonition("", classes=["admonition", "note"])
    admonition += nodes.title("", "", *title_nodes)
    admonition.extend(body_nodes)
    return admonition


def setup(app):
    """Strip HTML-only assets from EPUB and expand interactive widgets for EPUB/LaTeX."""
    from docutils import nodes
    from sphinx.transforms.post_transforms import SphinxPostTransform

    class ExpandInteractiveWidgetsTransform(SphinxPostTransform):
        """Convert dropdowns, tabs, and carousels into expanded static blocks for EPUB/LaTeX."""

        default_priority = 10

        def run(self, **kwargs):
            if self.app.builder.name not in ("epub", "latex"):
                return

            try:
                from sphinx_inline_tabs._impl import TabContainer
            except ImportError:
                TabContainer = ()

            # 1. Expand sphinx-inline-tabs ({tab})
            if TabContainer:
                for node in list(self.document.findall(TabContainer)):
                    children = list(node.children)
                    label_nodes = list(children[0].children) if children else [nodes.Text("Tab")]
                    body_nodes = list(children[1].children) if len(children) > 1 else []
                    node.replace_self(_make_admonition(label_nodes, body_nodes))

            # 2. Expand sphinx-design components ({dropdown}, {tab-set}, {card-carousel})
            for node in list(self.document.findall(nodes.container)):
                comp = node.get("design_component")
                if comp == "dropdown":
                    children = list(node.children)
                    if node.get("has_title") and children and isinstance(children[0], nodes.rubric):
                        title_nodes = list(children[0].children)
                        body_nodes = [c for c in children[1:] if not isinstance(c, nodes.system_message)]
                    else:
                        title_nodes = [nodes.Text("Details")]
                        body_nodes = children
                    node.replace_self(_make_admonition(title_nodes, body_nodes))

                elif comp == "tab-set":
                    expanded = nodes.container("")
                    for item in list(node.children):
                        if item.get("design_component") == "tab-item":
                            item_children = list(item.children)
                            label_nodes = (
                                list(item_children[0].children)
                                if item_children and isinstance(item_children[0], nodes.rubric)
                                else [nodes.Text("Tab")]
                            )
                            body_nodes = list(item_children[1].children) if len(item_children) > 1 else []
                            expanded += _make_admonition(label_nodes, body_nodes)
                        else:
                            expanded += item
                    node.replace_self(expanded)

                elif comp == "card-carousel":
                    plain = nodes.container("", *node.children)
                    node.replace_self(plain)

    def _configure_non_html_builders(app):
        if app.builder.name == 'epub':
            html_only_assets = (
                'footer.css',
                'version-language-selector.css',
                'language-selector-bottom.css',
                'print-expand.css',
                'progress.css',
                'print-expand.js',
            )
            app.builder._css_files[:] = [
                css for css in app.builder._css_files
                if not str(css.filename).endswith(html_only_assets)
            ]
            app.builder._js_files[:] = [
                js for js in app.builder._js_files
                if not str(js.filename).endswith(html_only_assets)
            ]

    app.add_post_transform(ExpandInteractiveWidgetsTransform)
    app.connect('builder-inited', _configure_non_html_builders)
    app.connect('html-page-context', _install_language_selector)
