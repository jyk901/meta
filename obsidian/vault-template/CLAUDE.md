# Obsidian 볼트 작업 규칙 (Claude용)

이 폴더는 Obsidian 볼트입니다. 모든 노트는 Markdown(.md)이며 Obsidian이 그대로 읽습니다.
Claude는 이 파일의 규칙에 따라 노트를 읽고, 만들고, 고칩니다.

## 폴더 구조
- `00 Inbox/`     : 아직 정리하지 않은 메모. 빠르게 적고 나중에 분류.
- `10 Daily/`     : 일일 노트. 파일명 `YYYY-MM-DD.md`.
- `20 Notes/`     : 정리된 개념·지식 노트(영구 노트). 한 노트에 한 주제.
- `30 Projects/`  : 진행 중인 프로젝트별 폴더.
- `90 Templates/` : 템플릿. Claude는 새 노트를 만들 때 이 템플릿을 따른다.
- `.obsidian/`    : Obsidian 설정. **Claude는 이 폴더를 수정하지 않는다.**

## 노트 작성 규칙
1. 모든 노트는 YAML frontmatter로 시작한다.
   ```
   ---
   title: 노트 제목
   created: YYYY-MM-DD
   tags: [태그1, 태그2]
   ---
   ```
2. 다른 노트를 가리킬 때는 반드시 위키링크 `[[노트 제목]]`을 쓴다. 상대경로 링크는 쓰지 않는다.
3. 제목(H1)은 frontmatter의 `title`과 같게 하고, 파일명은 제목과 같게 한다. 파일명에 `/ \ : * ? " < > |` 는 쓰지 않는다.
4. 태그는 frontmatter의 `tags`에만 쓴다. 본문 `#태그`는 쓰지 않는다.
5. 노트를 새로 만들면 마지막에 `## 관련 노트` 섹션을 두고 관련 노트 2개 이상을 `[[ ]]`로 연결한다. 관련 노트가 없으면 "없음"이라고 적는다.
6. 기존 노트를 고칠 때는 본문 의미를 바꾸지 말고, 사용자가 요청한 범위만 수정한다. frontmatter의 `created`는 바꾸지 않는다.
7. 긴 노트(300줄 이상)는 통째로 다시 쓰지 말고 필요한 부분만 편집한다.
8. 일일 노트는 `90 Templates/Daily.md` 템플릿을, 일반 노트는 `90 Templates/Note.md` 템플릿을 따른다.

## 삭제·이동 규칙
- 노트 삭제는 사용자가 파일명을 지정해 명시적으로 요청했을 때만 한다.
- 노트를 이동하거나 이름을 바꾸면, `python3 scripts/vault.py backlinks "<옛 제목>"`으로 백링크를 찾아 모두 새 제목으로 고친다.

## 도구
볼트 안의 `scripts/vault.py`는 표준 라이브러리만 쓰는 보조 CLI다. Obsidian이 꺼져 있어도 동작한다.
`python3`가 없는 Windows에서는 `python3` 대신 `python`으로 실행한다.
- `python3 scripts/vault.py search "<검색어>"`      : 본문·제목 검색
- `python3 scripts/vault.py backlinks "<노트 제목>"` : 해당 노트를 가리키는 노트 목록
- `python3 scripts/vault.py orphans`                 : 들어오는 링크가 없는 노트
- `python3 scripts/vault.py broken`                  : 존재하지 않는 노트를 가리키는 링크
- `python3 scripts/vault.py daily [YYYY-MM-DD]`      : 일일 노트 생성(이미 있으면 경로만 출력)
- `python3 scripts/vault.py new "<제목>" [--folder "20 Notes"] [--tags a,b]` : 템플릿으로 새 노트 생성
- `python3 scripts/vault.py tags`                    : 태그별 노트 수

## 자주 하는 작업 (스킬)
- `/daily-note`     : 오늘 일일 노트를 만들고 어제 미완료 할 일을 옮긴다.
- `/process-inbox`  : `00 Inbox/`의 메모를 읽어 정리된 노트로 옮기고 링크를 건다.
- `/summarize-note` : 지정한 노트를 요약해 frontmatter `summary`에 쓴다.
- `/link-notes`     : 지정한 노트와 관련 있는 기존 노트를 찾아 `## 관련 노트`에 연결한다.

## 언어
노트와 답변은 한국어로 쓴다. 코드와 파일명은 그대로 둔다.
