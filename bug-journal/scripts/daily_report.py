#!/usr/bin/env python3
import argparse
import datetime as dt
import re
from collections import Counter
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate a simple Markdown daily report from bug-notes/daily/YYYY-MM-DD.md"
    )
    parser.add_argument("--project-root", default=".", help="Repository root, defaults to current directory")
    parser.add_argument("--date", default="", help="Date YYYY-MM-DD, defaults to today")
    return parser.parse_args()


def section_value(entry: str, title: str) -> str:
    pattern = rf"### {re.escape(title)}\n(.*?)(?=\n### |\n---|\Z)"
    match = re.search(pattern, entry, flags=re.S)
    if not match:
        return ""
    return match.group(1).strip()


def main():
    args = parse_args()
    date = args.date or dt.datetime.now().strftime("%Y-%m-%d")
    root = Path(args.project_root).resolve()

    daily_file = root / "bug-notes" / "daily" / f"{date}.md"
    report_dir = root / "bug-notes" / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    report_file = report_dir / f"{date}-report.md"

    if not daily_file.exists():
        raise SystemExit(f"Daily file not found: {daily_file}")

    text = daily_file.read_text(encoding="utf-8")

    entries = re.split(r"\n(?=## \d{2}:\d{2} - )", text)
    entries = [e.strip() for e in entries if re.match(r"## \d{2}:\d{2} - ", e.strip())]

    statuses = Counter()
    tags = Counter()
    titles = []

    for entry in entries:
        first_line = entry.splitlines()[0]
        title = re.sub(r"^## \d{2}:\d{2} - ", "", first_line).strip()
        titles.append(title)

        status = section_value(entry, "Status") or "Unknown"
        statuses[status] += 1

        raw_tags = section_value(entry, "Tags")
        for tag in re.split(r"[,/，、\s]+", raw_tags):
            tag = tag.strip()
            if tag and tag not in {"未提供", "Other"}:
                tags[tag] += 1

    solved = statuses.get("Resolved", 0) + statuses.get("已解决", 0)
    unsolved = statuses.get("Unresolved", 0) + statuses.get("未解决", 0)
    partial = statuses.get("Partially resolved", 0) + statuses.get("部分解决", 0)

    title_lines = "\n".join(f"{i+1}. {t}" for i, t in enumerate(titles)) or "无"
    tag_lines = "\n".join(f"- {tag}: {count}" for tag, count in tags.most_common()) or "无"
    status_lines = "\n".join(f"- {status}: {count}" for status, count in statuses.items()) or "无"

    report = f"""# {date} Codex Bug Daily Report

## Overview

- Total issues recorded: {len(entries)}
- Resolved: {solved}
- Partially resolved: {partial}
- Unresolved: {unsolved}

## Status distribution

{status_lines}

## Issues

{title_lines}

## Frequent tags

{tag_lines}

## Review notes

- Review unresolved and partially resolved items first.
- For repeated tags, consider adding a checklist or project rule to AGENTS.md.
- If verification is often missing, require Codex to run or explicitly explain verification before recording.

## Source

Generated from:

```text
{daily_file}
```
"""

    report_file.write_text(report, encoding="utf-8")
    print(str(report_file))


if __name__ == "__main__":
    main()
