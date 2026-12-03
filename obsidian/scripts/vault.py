#!/usr/bin/env python3
"""Obsidian 볼트 보조 CLI (표준 라이브러리만 사용).

볼트 루트에 scripts/vault.py 로 두고 실행한다. Obsidian이 꺼져 있어도 동작한다.
    python3 scripts/vault.py search "검색어"
    python3 scripts/vault.py backlinks "노트 제목"
    python3 scripts/vault.py orphans
    python3 scripts/vault.py broken
    python3 scripts/vault.py daily [YYYY-MM-DD]
    python3 scripts/vault.py new "제목" [--folder "20 Notes"] [--tags a,b]
    python3 scripts/vault.py tags
"""
import argparse
import datetime as dt
import os
import re
import sys

ROOT = os.environ.get("VAULT_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".obsidian", ".git", ".claude", ".trash", "node_modules", "scripts", "90 Templates"}
SKIP_FILES = {"CLAUDE.md"}
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
FRONT_TAGS = re.compile(r"^tags:\s*\[(.*?)\]", re.M)


def iter_notes():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for f in files:
            if f.endswith(".md") and f not in SKIP_FILES:
                yield os.path.join(base, f)


def title_of(path):
    return os.path.splitext(os.path.basename(path))[0]


def read(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def rel(path):
    return os.path.relpath(path, ROOT)


def cmd_search(args):
    q = args.query.lower()
    hits = 0
    for p in iter_notes():
        text = read(p)
        if q in title_of(p).lower():
            print(f"[제목] {rel(p)}")
            hits += 1
            continue
        for i, line in enumerate(text.splitlines(), 1):
            if q in line.lower():
                print(f"{rel(p)}:{i}: {line.strip()[:120]}")
                hits += 1
    if not hits:
        print("검색 결과 없음")


def link_index():
    """{노트 제목: {링크 대상 제목 집합}}"""
    idx = {}
    for p in iter_notes():
        idx[title_of(p)] = {m.strip() for m in WIKILINK.findall(read(p))}
    return idx


def cmd_backlinks(args):
    target = args.title.strip()
    found = [src for src, links in link_index().items() if target in links]
    if not found:
        print(f"'{target}'을(를) 가리키는 노트 없음")
    for t in sorted(found):
        print(t)


def cmd_orphans(_args):
    idx = link_index()
    linked = set().union(*idx.values()) if idx else set()
    orphans = sorted(t for t in idx if t not in linked)
    print(f"고아 노트 {len(orphans)}개")
    for t in orphans:
        print(t)


def cmd_broken(_args):
    idx = link_index()
    titles = set(idx)
    n = 0
    for src, links in sorted(idx.items()):
        for l in sorted(links):
            if l not in titles:
                print(f"{src} -> [[{l}]] (없음)")
                n += 1
    if n == 0:
        print("깨진 링크 없음")


def template(name):
    p = os.path.join(ROOT, "90 Templates", name)
    if os.path.exists(p):
        return read(p)
    return "---\ntitle: {{title}}\ncreated: {{date}}\ntags: [{{tags}}]\n---\n\n# {{title}}\n\n## 관련 노트\n- 없음\n"


def write_new(path, content):
    if os.path.exists(path):
        print(f"이미 있음: {rel(path)}")
        return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
    print(f"생성: {rel(path)}")
    return True


def cmd_daily(args):
    day = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    yesterday = day - dt.timedelta(days=1)
    body = (template("Daily.md")
            .replace("{{date}}", day.isoformat())
            .replace("{{yesterday}}", yesterday.isoformat())
            .replace("{{title}}", day.isoformat()))
    write_new(os.path.join(ROOT, "10 Daily", f"{day.isoformat()}.md"), body)


def cmd_new(args):
    title = args.title.strip()
    if re.search(r'[\\/:*?"<>|]', title):
        sys.exit('제목에 \\ / : * ? " < > | 는 쓸 수 없습니다')
    body = (template("Note.md")
            .replace("{{title}}", title)
            .replace("{{date}}", dt.date.today().isoformat())
            .replace("{{tags}}", ", ".join(t.strip() for t in args.tags.split(",") if t.strip())))
    write_new(os.path.join(ROOT, args.folder, f"{title}.md"), body)


def cmd_tags(_args):
    counts = {}
    for p in iter_notes():
        m = FRONT_TAGS.search(read(p)[:1000])
        if not m:
            continue
        for t in (x.strip().strip("'\"") for x in m.group(1).split(",")):
            if t:
                counts[t] = counts.get(t, 0) + 1
    for t, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"{n:4d}  {t}")
    if not counts:
        print("태그 없음")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search"); s.add_argument("query"); s.set_defaults(fn=cmd_search)
    s = sub.add_parser("backlinks"); s.add_argument("title"); s.set_defaults(fn=cmd_backlinks)
    sub.add_parser("orphans").set_defaults(fn=cmd_orphans)
    sub.add_parser("broken").set_defaults(fn=cmd_broken)
    s = sub.add_parser("daily"); s.add_argument("date", nargs="?"); s.set_defaults(fn=cmd_daily)
    s = sub.add_parser("new"); s.add_argument("title"); s.add_argument("--folder", default="20 Notes"); s.add_argument("--tags", default=""); s.set_defaults(fn=cmd_new)
    sub.add_parser("tags").set_defaults(fn=cmd_tags)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
