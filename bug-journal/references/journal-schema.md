# Bug Journal Schema

## Fields

| Field | Required | Description |
|---|---:|---|
| time | yes | Local time when the entry is recorded |
| title | yes | Short title of the problem |
| status | yes | Resolved / Partially resolved / Unresolved |
| type | no | Category such as Docker/Compose, Java/MyBatis |
| symptom | yes | What the user observed |
| error | no | Key error message or failed behavior |
| root_cause | yes | Confirmed or inferred cause |
| changed_files | no | Files changed and why |
| verification | yes | Commands run and results |
| solution | yes | Final solution or current workaround |
| prevent_again | yes | Practical rules to avoid repeat |
| tags | no | Search tags |

## Storage

Default path:

```text
bug-notes/daily/YYYY-MM-DD.md
```

Daily report output:

```text
bug-notes/reports/YYYY-MM-DD-report.md
```

## Sensitivity

Secrets must be redacted before storage.
