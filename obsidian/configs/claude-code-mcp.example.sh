#!/usr/bin/env bash
# Claude Code(터미널)에 Obsidian MCP 서버를 등록하는 예시.
# 사전 조건: Obsidian에 "Local REST API" 커뮤니티 플러그인 설치·활성화, API Key 복사, uv(uvx) 설치.
# 사용: OBSIDIAN_API_KEY=발급받은키 bash claude-code-mcp.example.sh
set -euo pipefail
: "${OBSIDIAN_API_KEY:?OBSIDIAN_API_KEY 환경변수를 지정하세요}"
claude mcp add obsidian \
  -e OBSIDIAN_API_KEY="$OBSIDIAN_API_KEY" \
  -e OBSIDIAN_HOST=127.0.0.1 \
  -e OBSIDIAN_PORT=27124 \
  -- uvx mcp-obsidian
echo "등록 완료. claude 실행 후 /mcp 로 상태를 확인하세요."
