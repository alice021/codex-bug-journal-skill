# AGENTS.md

## Codex Bug Journal Rule

Every time you complete one of the following tasks, use the `bug-journal` skill:

- fix a bug
- resolve an error
- modify configuration to solve a problem
- fix a failed build
- fix a failed test
- debug Docker, Kubernetes, Nginx, MySQL, Java, Spring Boot, frontend, CI/CD, Prometheus, or Grafana issues

## Required output

Append a journal entry to:

```text
bug-notes/daily/YYYY-MM-DD.md
```

The entry must include:

1. Problem symptom
2. Key error
3. Root cause
4. Changes made
5. Verification
6. Final solution
7. How to avoid next time
8. Tags

## Security

Do not record passwords, tokens, secrets, access keys, private keys, cookies, or production-sensitive information. Redact them before writing.
