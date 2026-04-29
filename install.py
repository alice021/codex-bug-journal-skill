#!/usr/bin/env python3
"""
Cross-platform installer for codex-bug-journal-skill.

Works on:
- Windows PowerShell / CMD
- Linux
- macOS

Usage:
    python install.py
    python install.py --target ~/.codex/skills/bug-journal
    python install.py --project /path/to/your/project --with-agents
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


def copy_tree(src: Path, dst: Path) -> None:
    if not src.exists():
        raise FileNotFoundError(f"Source folder not found: {src}")
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def main() -> None:
    parser = argparse.ArgumentParser(description="Install bug-journal Codex skill")
    parser.add_argument(
        "--target",
        default="",
        help="Install target folder. Default: CODEX_HOME/skills/bug-journal or ~/.codex/skills/bug-journal",
    )
    parser.add_argument(
        "--project",
        default="",
        help="Optional project root. Used with --with-agents to copy AGENTS.md template.",
    )
    parser.add_argument(
        "--with-agents",
        action="store_true",
        help="Also copy examples/AGENTS.example.md to <project>/AGENTS.md",
    )
    parser.add_argument(
        "--overwrite-agents",
        action="store_true",
        help="Overwrite existing AGENTS.md when using --with-agents",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent
    source_dir = repo_root / "bug-journal"

    if args.target:
        target_dir = expand_path(args.target)
    else:
        target_dir = default_codex_home() / "skills" / "bug-journal"

    target_dir.parent.mkdir(parents=True, exist_ok=True)
    copy_tree(source_dir, target_dir)

    print("Installed bug-journal skill to:")
    print(target_dir)

    if args.with_agents:
        if not args.project:
            raise SystemExit("--with-agents requires --project")

        project_root = expand_path(args.project)
        project_root.mkdir(parents=True, exist_ok=True)

        source_agents = repo_root / "examples" / "AGENTS.example.md"
        target_agents = project_root / "AGENTS.md"

        if target_agents.exists() and not args.overwrite_agents:
            print()
            print(f"AGENTS.md already exists, skipped: {target_agents}")
            print("Use --overwrite-agents if you want to replace it.")
        else:
            shutil.copy2(source_agents, target_agents)
            print()
            print("Copied AGENTS.md template to:")
            print(target_agents)

    print()
    print("Next steps:")
    print("1. Open your coding project with Codex.")
    print("2. Add or keep AGENTS.md in the project root.")
    print("3. Tell Codex: 按照 AGENTS.md 处理，修完后使用 bug-journal 记录本次解决过程。")


if __name__ == "__main__":
    main()
