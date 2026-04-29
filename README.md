# codex-bug-journal-skill

一个工程化的 Codex Skill：让 Codex 在每次修复 bug、解决报错、修改配置、修复构建失败、修复测试失败后，自动把解决过程沉淀为“编程错题本”。

## 功能

- 自动记录 Codex 每次解决 bug 的过程
- 记录问题现象、关键报错、根因、修改文件、验证命令、最终方案、防止再犯
- 支持 Markdown 文件落地
- 支持每日 bug 日报生成
- 支持全局安装到 `~/.codex/skills/bug-journal`
- 支持项目内通过 `AGENTS.md` 强制启用
- 带 GitHub Actions 校验

## 仓库结构

```text
codex-bug-journal-skill/
├── bug-journal/
│   ├── SKILL.md
│   ├── scripts/
│   │   ├── buglog.py
│   │   └── daily_report.py
│   ├── references/
│   │   └── journal-schema.md
│   └── assets/
│       └── templates/
│           ├── daily-template.md
│           └── case-template.md
├── examples/
│   ├── AGENTS.example.md
│   └── sample-daily.md
├── .github/workflows/validate.yml
├── install.py                           # Windows/Linux 通用安装脚本
├── uninstall.py                         # Windows/Linux 通用卸载脚本
├── install.bat                          # Windows CMD 安装入口
├── uninstall.bat                        # Windows CMD 卸载入口
├── install.ps1                          # Windows PowerShell 安装入口
├── uninstall.ps1                        # Windows PowerShell 卸载入口
├── install.sh                           # Linux/macOS Bash 安装入口
├── uninstall.sh                         # Linux/macOS Bash 卸载入口
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## 安装：Windows / Linux 通用

推荐使用 Python 安装脚本，Windows、Linux、macOS 都能用：

```bash
git clone https://github.com/YOUR_NAME/codex-bug-journal-skill.git
cd codex-bug-journal-skill
python install.py
```

默认安装到：

```text
~/.codex/skills/bug-journal
```

在 Windows 上实际对应类似：

```text
C:\Users\你的用户名\.codex\skills\bug-journal
```

如果你设置了 `CODEX_HOME`，会安装到：

```text
$CODEX_HOME/skills/bug-journal
```

### Windows PowerShell

```powershell
python install.py
```

或者：

```powershell
.\install.ps1
```

如果 PowerShell 阻止脚本执行，可以用：

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

### Windows CMD

```bat
install.bat
```

### Linux / macOS

```bash
python3 install.py
```

也可以继续使用：

```bash
bash install.sh
```

## 一步安装并给项目复制 AGENTS.md

Windows / Linux 通用：

```bash
python install.py --project /path/to/your-project --with-agents
```

Windows 示例：

```powershell
python install.py --project D:\work\your-project --with-agents
```

Linux 示例：

```bash
python3 install.py --project /raid3/your-project --with-agents
```

## 在项目里启用

如果没有使用 `--with-agents`，可以手动复制模板。

Windows PowerShell：

```powershell
Copy-Item examples\AGENTS.example.md D:\work\your-project\AGENTS.md
```

Linux：

```bash
cp examples/AGENTS.example.md /path/to/your-project/AGENTS.md
```

然后以后让 Codex 修问题时，可以说：

```text
按照 AGENTS.md 处理，修完后使用 bug-journal 记录本次解决过程。
```

或者：

```text
修复这个问题，完成后使用 bug-journal 记录。
```

## Codex 生成的记录位置

```text
bug-notes/daily/YYYY-MM-DD.md
```

示例：

```text
bug-notes/daily/2026-04-29.md
```

## 手动记录

也可以手动调用脚本：

```bash
python3 ~/.codex/skills/bug-journal/scripts/buglog.py \
  --title "Docker Compose 修改端口后 restart 不生效" \
  --status "Resolved" \
  --type "Docker/Compose" \
  --symptom "修改 nginx 端口后，页面访问仍然是旧端口" \
  --error "docker ps 中端口映射未变化" \
  --cause "docker compose restart 只重启旧容器，不会重新创建端口映射" \
  --solution "使用 docker compose up -d 重新创建容器" \
  --files "docker-compose.yml: 修改 ports 配置" \
  --verify "docker compose up -d && docker ps，新端口生效" \
  --prevent "修改 ports、volumes、networks 后不要只 restart" \
  --tags "Docker,Compose,Nginx"
```

## 生成日报

```bash
python3 ~/.codex/skills/bug-journal/scripts/daily_report.py
```

输出：

```text
bug-notes/reports/YYYY-MM-DD-report.md
```

## 推荐工作流

```text
1. 你正常让 Codex 修代码
2. Codex 读取项目 AGENTS.md
3. Codex 根据任务触发 bug-journal skill
4. Codex 完成修复
5. Codex 记录解决过程
6. 你每天或每周用 daily_report.py 生成复盘
```

## 敏感信息

默认要求 Codex 和脚本都不要记录：

- 密码
- token
- secret
- access key
- private key
- cookie
- authorization header
- 数据库真实密码
- 生产环境敏感地址

## 卸载

Windows / Linux 通用：

```bash
python uninstall.py
```

Windows PowerShell：

```powershell
.\uninstall.ps1
```

Windows CMD：

```bat
uninstall.bat
```

Linux / macOS：

```bash
python3 uninstall.py
```

或者：

```bash
bash uninstall.sh
```

## License

MIT
