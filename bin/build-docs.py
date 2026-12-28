#!/usr/bin/env python3
"""Build each translated documentation edition into its own site directory."""

import subprocess
import sys
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "source"
BUILD = ROOT / "docs" / "build"
LANGUAGES = ("en", "zh_CN", "ja_JP")


def main():
    for language in LANGUAGES:
        output = BUILD / "html"
        if language != "en":
            output /= language
        doctrees = BUILD / "doctrees" / language
        environment = os.environ.copy()
        environment.setdefault("DOCS_VERSION", "main")
        command = [
            sys.executable,
            "-m",
            "sphinx",
            "-b",
            "html",
            "-E",
            "-D",
            f"language={language}",
            "-d",
            str(doctrees),
            str(SOURCE),
            str(output),
        ]
        subprocess.run(command, cwd=ROOT, env=environment, check=True)


if __name__ == "__main__":
    main()
