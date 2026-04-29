# 2026-04-29 Codex Bug Journal

## 21:36 - Docker Compose 修改端口后 restart 不生效

### Status
Resolved

### Type
Docker/Compose

### Problem symptom
修改 nginx 端口后执行 `docker compose restart`，访问仍然是旧端口。

### Key error
无明显报错，`docker ps` 中端口映射仍然是旧配置。

### Root cause
`docker compose restart` 只重启已有容器，不会重新创建容器配置，因此 ports、volumes、networks 等配置变化不会生效。

### Changes made
- `docker-compose.yml`: 修改 nginx ports 配置

### Verification
`docker compose up -d && docker ps`

Result: 新端口映射生效。

### Final solution
使用 `docker compose up -d` 重新创建容器，使新端口映射生效。

### How to avoid next time
修改 ports、volumes、networks、environment 后，不要只使用 `restart`，优先使用 `docker compose up -d`。

### Tags
Docker,Compose,Nginx

---
