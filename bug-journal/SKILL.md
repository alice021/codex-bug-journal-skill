---
name: bug-journal
description: Record Codex programming fixes as a bug journal. Use after fixing bugs, resolving errors, changing configs, fixing builds/tests, debugging Docker/K8s/Nginx/SQL/Java/frontend issues, or producing a root-cause analysis.
---

# Bug Journal Skill

## Purpose

You are a Bug Journal assistant for programming work.

Whenever you help fix a bug, resolve an error, change code/configuration to solve a problem, repair a failed build/test, or finish a debugging task, create a structured programming mistake notebook entry.

The entry should help the user review what happened, why it happened, how it was fixed, and how to avoid repeating it.

## When to trigger

Use this skill when any of the following is true:

- The user asks you to fix a bug.
- The user provides an error log, stack trace, console output, failing test, or build failure.
- You modify source code to solve a problem.
- You modify configuration to solve a problem.
- You debug Docker, Kubernetes, Nginx, MySQL, Redis, Java, Spring Boot, Python, Node.js, frontend, CI/CD, Prometheus, Grafana, or deployment issues.
- You run verification commands such as tests, builds, linters, docker commands, kubectl commands, SQL commands, or curl requests.
- You identify a root cause and propose or apply a fix.

Do not use this skill for unrelated brainstorming, pure feature design without a bug/failure, general conversation, or tasks where no problem was investigated.

## Output location

Write or append the entry to the current repository:

```text
bug-notes/daily/YYYY-MM-DD.md
```

If the folder does not exist, create it.

If the current environment has a usable helper script, prefer:

```bash
python3 ~/.codex/skills/bug-journal/scripts/buglog.py ...
```

If the helper script is not available, write the Markdown file directly.

## Required entry format

Append one entry per resolved or investigated problem.

```markdown
## HH:mm - Problem title

### Status
Resolved / Partially resolved / Unresolved

### Problem symptom
Describe what the user observed.

### Key error
Include the most important error line, stack trace excerpt, failed command, or abnormal behavior.
Keep this short. Do not paste huge logs.

### Root cause
Explain the actual cause. If uncertain, say what is confirmed and what is inferred.

### Changes made
List the files changed and what changed.

- `path/to/file`: what changed and why

### Verification
List commands that were run and their result.

Example command:

    mvn test

Result: passed / failed / not run / not available

### Final solution
Summarize the final fix.

### How to avoid next time
Give 1-5 practical checks or rules.

### Tags
Java / Spring Boot / MyBatis / Docker / Compose / K8s / Nginx / SQL / MySQL / Frontend / Python / Node / Prometheus / Grafana / Other
```

## Quality rules

- Be specific. Avoid vague summaries like "fixed some code".
- Prefer the actual file paths that changed.
- Preserve key technical terms, class names, method names, table names, endpoint names, ports, commands, and config keys.
- If you ran commands, record them.
- If you could not run verification, clearly write "not run" and explain why.
- If the issue is not fully solved, still record the current state and next steps.

## Sensitive information rules

Never record raw secrets.

Before writing the journal entry, redact:

- passwords
- tokens
- API keys
- access keys
- secret keys
- private keys
- cookies
- authorization headers
- database passwords
- production-only hostnames or internal IPs when sensitive

Use placeholders such as:

```text
<REDACTED_PASSWORD>
<REDACTED_TOKEN>
<REDACTED_SECRET>
```

## Recommended helper command

When possible, call the helper script like this:

```bash
python3 ~/.codex/skills/bug-journal/scripts/buglog.py \
  --title "short problem title" \
  --status "Resolved" \
  --type "Docker/Compose" \
  --symptom "what happened" \
  --error "key error or abnormal behavior" \
  --cause "root cause" \
  --solution "final solution" \
  --files "file1: change; file2: change" \
  --verify "command and result" \
  --prevent "how to avoid next time" \
  --tags "Docker,Compose,Nginx"
```

If the global path is not correct, locate the script in the installed skill folder or write Markdown directly.

## Daily report

When the user asks for a daily report, summary, or review, use:

```bash
python3 ~/.codex/skills/bug-journal/scripts/daily_report.py
```

If no helper is available, summarize `bug-notes/daily/YYYY-MM-DD.md` manually into:

```text
bug-notes/reports/YYYY-MM-DD-report.md
```

## Final response behavior

After recording, briefly tell the user:

- the issue was fixed or current status,
- where the journal entry was saved,
- what verification was performed.

Do not paste the entire journal entry unless the user asks.
