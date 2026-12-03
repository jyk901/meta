#!/usr/bin/env bash
# Obsidian 볼트에 Claude 설정 키트를 설치한다.
# 사용: bash setup.sh <볼트 경로>
#   - 볼트가 없으면 새로 만든다.
#   - 이미 있는 파일은 덮어쓰지 않는다(.bak 없이 건너뜀).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
VAULT="${1:-}"
if [ -z "$VAULT" ]; then
  echo "사용법: bash setup.sh <볼트 경로>" >&2
  exit 1
fi
mkdir -p "$VAULT"
VAULT="$(cd "$VAULT" && pwd)"

copy_if_missing() {  # src dst
  if [ -e "$2" ]; then
    echo "건너뜀(이미 있음): ${2#$VAULT/}"
  else
    mkdir -p "$(dirname "$2")"
    cp "$1" "$2"
    echo "복사: ${2#$VAULT/}"
  fi
}

# 템플릿 폴더 전체를 파일 단위로 복사(숨김 폴더 .claude 포함)
( cd "$HERE/vault-template" && find . -type f ) | while IFS= read -r f; do
  f="${f#./}"
  copy_if_missing "$HERE/vault-template/$f" "$VAULT/$f"
done
# 보조 CLI
copy_if_missing "$HERE/scripts/vault.py" "$VAULT/scripts/vault.py"
chmod +x "$VAULT/scripts/vault.py"
# 빈 폴더 보장
for d in "00 Inbox" "10 Daily" "20 Notes" "30 Projects" "90 Templates"; do mkdir -p "$VAULT/$d"; done

echo
echo "설치 완료: $VAULT"
echo "다음 단계:"
echo "  1) Obsidian에서 'Open folder as vault'로 위 폴더를 연다."
echo "  2) 터미널에서:  cd \"$VAULT\" && claude"
echo "  3) Claude에게 '/daily-note' 또는 '/process-inbox' 를 시켜 본다."
