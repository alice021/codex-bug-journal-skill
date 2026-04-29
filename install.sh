#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_DIR="${SCRIPT_DIR}/bug-journal"
TARGET_DIR="${CODEX_HOME:-$HOME/.codex}/skills/bug-journal"

if [ ! -d "$SOURCE_DIR" ]; then
  echo "Source skill folder not found: $SOURCE_DIR" >&2
  exit 1
fi

mkdir -p "$(dirname "$TARGET_DIR")"
rm -rf "$TARGET_DIR"
cp -R "$SOURCE_DIR" "$TARGET_DIR"

chmod +x "$TARGET_DIR/scripts/buglog.py" || true
chmod +x "$TARGET_DIR/scripts/daily_report.py" || true

echo "Installed bug-journal skill to:"
echo "$TARGET_DIR"
echo
echo "Next step:"
echo "Copy examples/AGENTS.example.md into your project as AGENTS.md"
