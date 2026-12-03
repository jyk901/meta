---
name: summarize-note
description: 지정한 노트를 읽고 두세 문장으로 요약해 frontmatter의 summary 필드에 기록한다. "노트 요약", "이 노트 정리해줘", "/summarize-note" 요청에 사용.
---

# 노트 요약

1. 인자로 받은 제목의 노트를 찾는다. 없으면 `python3 scripts/vault.py search "<제목>"`으로 후보를 찾아 가장 가까운 것을 쓴다.
2. 본문을 읽고 한국어 두세 문장(최대 200자)으로 요약한다. 새 주장은 넣지 않는다.
3. frontmatter에 `summary:` 가 있으면 값을 바꾸고, 없으면 `tags:` 다음 줄에 추가한다. 본문은 손대지 않는다.
4. 요약문을 그대로 보고한다.
