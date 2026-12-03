# Claude로 Obsidian 쓰기 — 설치 키트

Claude(Claude Code 터미널 또는 Claude Desktop)가 내 Obsidian 볼트의 노트를 읽고, 만들고, 정리하게 하는 구성입니다.
볼트에 복사해 넣는 `CLAUDE.md` + 스킬 4개 + 보조 CLI, 그리고 MCP 연동 설정 예시로 이루어져 있습니다.

```
obsidian/
├── setup.sh                      # 볼트에 키트 설치 (macOS/Linux/Git Bash)
├── setup.ps1                     # 볼트에 키트 설치 (Windows PowerShell)
├── vault-template/               # 볼트에 들어갈 파일들
│   ├── CLAUDE.md                 # Claude가 볼트에서 지킬 규칙
│   ├── .claude/settings.json     # 권한(.obsidian 수정 금지, rm 금지 등)
│   ├── .claude/skills/           # /daily-note /process-inbox /summarize-note /link-notes
│   ├── 00 Inbox/ 10 Daily/ 20 Notes/ 30 Projects/ 90 Templates/
│   └── 90 Templates/{Daily,Note}.md
├── scripts/vault.py              # 검색·백링크·고아노트·깨진링크·노트 생성 CLI (표준 라이브러리만)
└── configs/
    ├── claude_desktop_config.example.json   # Claude Desktop + MCP
    └── claude-code-mcp.example.sh           # Claude Code + MCP
```

## 1. 설치 (1분)

```bash
# 저장소를 받은 뒤, 내 볼트 경로를 넣어 실행 (볼트가 없으면 새로 만듦)
bash obsidian/setup.sh ~/Documents/MyVault
```

Windows PowerShell에서는:

```powershell
powershell -ExecutionPolicy Bypass -File .\meta\obsidian\setup.ps1 "$HOME\Documents\MyVault"
```

이미 있는 파일은 건드리지 않고 없는 파일만 복사합니다. 그 다음 Obsidian에서 **Open folder as vault**로 그 폴더를 엽니다.
Windows에서 `python3` 명령이 없으면 `python`으로 바꿔 실행하면 됩니다.

## 2. 사용 방법 A — Claude Code를 볼트 폴더에서 실행 (가장 간단, 권장)

Obsidian 노트는 그냥 Markdown 파일이므로 플러그인 없이도 됩니다.

```bash
cd ~/Documents/MyVault
claude
```

Claude는 볼트 루트의 `CLAUDE.md`를 읽고 규칙(frontmatter, `[[위키링크]]`, 폴더 구조, 삭제 금지)을 따릅니다. 바로 써 볼 수 있는 명령:

| 명령 | 하는 일 |
|---|---|
| `/daily-note` | 오늘 일일 노트 생성 + 어제 미완료 할 일 이월 |
| `/process-inbox` | `00 Inbox/` 메모를 분류해 노트로 옮기고 링크 연결 |
| `/summarize-note "제목"` | 노트 요약을 frontmatter `summary`에 기록 |
| `/link-notes "제목"` | 관련 노트를 찾아 `## 관련 노트`에 연결 |

자연어로도 됩니다. 예: "지난주 데일리 노트에서 '보험' 관련 내용만 모아서 새 노트로 만들어줘".

Claude가 쓰는 보조 CLI는 사람이 직접 써도 됩니다.

```bash
python3 scripts/vault.py search "검색어"
python3 scripts/vault.py backlinks "노트 제목"
python3 scripts/vault.py orphans      # 아무도 링크하지 않는 노트
python3 scripts/vault.py broken       # 없는 노트를 가리키는 링크
python3 scripts/vault.py daily        # 오늘 일일 노트
python3 scripts/vault.py new "제목" --tags a,b
python3 scripts/vault.py tags
```

## 3. 사용 방법 B — Obsidian을 켜 둔 채 실시간 연결 (MCP 플러그인)

Obsidian 안에서 열린 노트·선택 영역을 Claude가 그대로 보게 하려면 커뮤니티 플러그인 **Claude Code**(제작자 iansinnott)를 씁니다.

1. Obsidian → 설정 → 커뮤니티 플러그인 → "Claude Code" 설치·활성화 (기본 포트 22360)
2. 터미널에서 `cd <볼트>` 후 `claude`
3. Claude Code 안에서 `/ide` 입력 → Obsidian 선택

Obsidian을 끄면 연결도 끊기므로, 그때는 방법 A로 계속 쓰면 됩니다. 볼트가 여러 개면 볼트마다 포트를 다르게 지정합니다.

## 4. 사용 방법 C — Claude Desktop 앱에서 쓰기 (Local REST API + MCP)

터미널 없이 Claude Desktop 채팅창에서 볼트를 다루고 싶을 때.

1. Obsidian 커뮤니티 플러그인 **Local REST API** 설치·활성화 → 설정에서 API Key 복사 (기본 포트 27124)
2. `uv` 설치 (`pip install uv` 또는 공식 설치 스크립트)
3. `configs/claude_desktop_config.example.json` 내용을 Claude Desktop 설정 파일에 넣고 API Key를 채움
   - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
   - Windows: `%APPDATA%\Claude\claude_desktop_config.json`
4. Claude Desktop 재시작 → 채팅창 도구 목록에 obsidian이 보이면 성공

Claude Code 터미널에 같은 MCP 서버를 붙이려면:

```bash
OBSIDIAN_API_KEY=발급받은키 bash obsidian/configs/claude-code-mcp.example.sh
```

## 5. 안전장치

- `.claude/settings.json`이 `.obsidian/` 설정 폴더 읽기·쓰기와 `rm` 명령을 막습니다.
- `CLAUDE.md` 규칙상 노트 삭제는 파일명을 지정한 명시적 요청에만, 이름 변경 시에는 백링크를 함께 고칩니다.
- 볼트를 git으로 관리하면 되돌리기가 쉽습니다: 볼트에서 `git init`, `.gitignore`에 `.obsidian/workspace*.json` 추가.

## 6. 커스터마이즈

- 폴더 이름을 바꾸려면 `CLAUDE.md`의 폴더 구조 절과 `scripts/vault.py`의 `daily`/`new` 기본 폴더를 함께 바꿉니다.
- 새 반복 작업은 `.claude/skills/<이름>/SKILL.md` 파일 하나를 추가하면 `/<이름>`으로 호출됩니다.
