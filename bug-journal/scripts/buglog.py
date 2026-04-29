#!/usr/bin/env python3
import argparse
import datetime as dt
import re
from pathlib import Path


SECRET_PATTERNS = [
    (re.compile(r'(?i)(password\s*[=:]\s*)([^\s,;]+)'), r'\1<REDACTED_PASSWORD>'),
    (re.compile(r'(?i)(token\s*[=:]\s*)([^\s,;]+)'), r'\1<REDACTED_TOKEN>'),
    (re.compile(r'(?i)(secret\s*[=:]\s*)([^\s,;]+)'), r'\1<REDACTED_SECRET>'),
    (re.compile(r'(?i)(api[_-]?key\s*[=:]\s*)([^\s,;]+)'), r'\1<REDACTED_API_KEY>'),
    (re.compile(r'(?i)(authorization:\s*bearer\s+)([^\s]+)'), r'\1<REDACTED_TOKEN>'),
]


def redact(value: str) -> str:
    if not value:
        return ""
    text = value
    for pattern, repl in SECRET_PATTERNS:
        text = pattern.sub(repl, text)
    return text


def normalize(value: str) -> str:
    value = redact(value or "").strip()
    return value if value else "未提供"


def parse_args():
    parser = argparse.ArgumentParser(
        description="Append a Codex bug-journal entry to bug-notes/daily/YYYY-MM-DD.md"
    )
    parser.add_argument("--title", required=True, help="Problem title")
    parser.add_argument("--status", default="Resolved", help="Resolved / Partially resolved / Unresolved")
    parser.add_argument("--type", default="", help="Problem category")
    parser.add_argument("--symptom", default="", help="Problem symptom")
    parser.add_argument("--error", default="", help="Key error")
    parser.add_argument("--cause", default="", help="Root cause")
    parser.add_argument("--solution", default="", help="Final solution")
    parser.add_argument("--files", default="", help="Changed files and notes")
    parser.add_argument("--verify", default="", help="Verification commands and result")
    parser.add_argument("--prevent", default="", help="How to avoid next time")
    parser.add_argument("--tags", default="", help="Comma-separated tags")
    parser.add_argument("--project-root", default=".", help="Repository root, defaults to current directory")
    parser.add_argument("--date", default="", help="Override date YYYY-MM-DD")
    return parser.parse_args()


def main():
    args = parse_args()

    now = dt.datetime.now()
    date = args.date or now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M")

    project_root = Path(args.project_root).resolve()
    out_dir = project_root / "bug-notes" / "daily"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_file = out_dir / f"{date}.md"

    if not out_file.exists():
        out_file.write_text(f"# {date} Codex Bug Journal\n\n", encoding="utf-8")

    type_section = f"\n### Type\n{normalize(args.type)}\n" if args.type else ""

    entry = f"""
## {time} - {redact(args.title)}

### Status
{normalize(args.status)}
{type_section}
### Problem symptom
{normalize(args.symptom)}

### Key error
{normalize(args.error)}

### Root cause
{normalize(args.cause)}

### Changes made
{normalize(args.files)}

### Verification
{normalize(args.verify)}

### Final solution
{normalize(args.solution)}

### How to avoid next time
{normalize(args.prevent)}

### Tags
{normalize(args.tags)}

---
"""

    with out_file.open("a", encoding="utf-8") as f:
        f.write(entry)

    print(str(out_file))


if __name__ == "__main__":
    main()
