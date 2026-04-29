#!/usr/bin/env python3
"""
Cross-platform uninstaller for codex-bug-journal-skill.

Works on:
- Windows PowerShell / CMD
- Linux
- macOS

Usage:
    python uninstall.py
    python uninstall.py --target ~/.codex/skills/bug-journal
"""

import argparse
import os
import shutil
from pathlib import Path


def expand_path(value: str) -> Path:
    return Path(os.path.expandvars(os.path.expanduser(value))).resolve()


def default_codex_home() -> Path:
    env_home = os.environ.get("CODEX_HOME")
    if env_home:
        return expand_path(env_home)
    return Path.home() / ".codex"


def main() -> None:
    parser = argparse.ArgumentParser(description="Uninstall bug-journal Codex skill")
    parser.add_argument(
        "--target",
        default="",
        help="Install target folder. Default: CODEX_HOME/skills/bug-journal or ~/.codex/skills/bug-journal",
    )
    args = parser.parse_args()

    if args.target:
        target_dir = expand_path(args.target)
    else:
        target_dir = default_codex_home() / "skills" / "bug-journal"

    if target_dir.exists():
        shutil.rmtree(target_dir)
        print(f"Removed: {target_dir}")
    else:
        print(f"Skill not installed: {target_dir}")


if __name__ == "__main__":
    main()
