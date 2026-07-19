#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""변경 계약 검사 — "여기를 고치면 저기도 고쳐야 한다"를 바뀐 파일에 맞춰 알려준다.

문제: 체크리스트를 문서에 적어 두면 **읽고도 적용 범위를 오판**한다(실제로 두 번 발생).
      전체 목록을 매번 읽게 하면 신호가 묻혀 아무도 안 본다.
해법: git 으로 **무엇이 바뀌었는지** 보고 **해당되는 항목만** 띄운다.
      이미 함께 고친 곳은 ✅ 로 접고, **안 고친 곳만** 남긴다.

규칙은 코드가 아니라 `documents/change_contract.yaml` 에 있다 —
이 스크립트에는 프로젝트 지식이 없으므로 **다른 저장소에 그대로 복사해 쓸 수 있다**
(규칙 파일만 그 저장소에 맞게 쓰면 된다).

원본(SSOT): ai_agent_skills/skills/change-contract/scripts/check_change_contract.py
  이 파일은 그 사본이다. **여기서 고치지 말고 원본을 고친 뒤 다시 복사**한다 —
  안 그러면 프로젝트마다 엔진이 갈라진다(이 저장소가 늘 경계하는 드리프트).

사용:
    python scripts/check_change_contract.py                 # 커밋 안 한 변경(HEAD 대비)
    python scripts/check_change_contract.py --base main     # 브랜치 전체
    python scripts/check_change_contract.py --all           # 규칙 전체 보기(조건 무시)
    python scripts/check_change_contract.py --json          # 기계 판독

종료 코드: 0 = 남은 항목 없음 / 1 = 확인할 항목 있음(경고 — 렌더·빌드를 막지는 않는다)
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover
    print("PyYAML 이 필요합니다: pip install pyyaml", file=sys.stderr)
    raise SystemExit(2)

ENGINE_VERSION = "0.1.0"          # 원본과 대조용 — 원본을 고치면 올린다
DEFAULT_CONTRACT = "documents/change_contract.yaml"


# ─────────────────────────────────────────────────────────────────────────────
# git
# ─────────────────────────────────────────────────────────────────────────────
def _git(root: Path, *args: str) -> str:
    r = subprocess.run(["git", *args], cwd=str(root), capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    return r.stdout if r.returncode == 0 else ""


def changed_files(root: Path, base: str | None) -> list[str]:
    """바뀐 파일 목록(저장소 상대경로, `/` 구분)."""
    if base:
        out = _git(root, "diff", "--name-only", f"{base}...HEAD")
    else:
        # 커밋 안 한 변경 + 스테이지 + 추적되지 않는 새 파일
        out = (_git(root, "diff", "--name-only", "HEAD")
               + _git(root, "ls-files", "--others", "--exclude-standard"))
    return sorted({ln.strip().replace("\\", "/") for ln in out.splitlines() if ln.strip()})


def changed_text(root: Path, path: str, base: str | None) -> str:
    """그 파일에서 **바뀐 줄 + 그 변경을 감싸는 함수 이름**을 이어 붙인다(심볼 판정용).

    ⚠ 바뀐 줄만 보면 안 된다. 함수 **안**의 한 줄을 고치면 함수 이름은 변경 줄에 안 나온다
      (설정 키 추가가 정확히 그 형태다 — merge_config_defaults 안에 한 줄 추가).
      git 은 `-U0` 의 hunk 헤더에 `@@ … @@ def foo(...)` 로 감싸는 함수를 적어 주므로 그것을 함께 본다.
    """
    rng = [f"{base}...HEAD"] if base else ["HEAD"]
    diff = _git(root, "diff", "-U0", *rng, "--", path)
    if not diff:                       # 새 파일(추적 안 됨) → 전체를 바뀐 것으로 본다
        p = root / path
        try:
            return p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return ""
    out = []
    for ln in diff.splitlines():
        if ln.startswith("@@"):
            out.append(ln.split("@@")[-1])                       # hunk 헤더의 함수 문맥
        elif ln[:1] in "+-" and not ln.startswith(("+++", "---")):
            out.append(ln[1:])
    return "\n".join(out)


# ─────────────────────────────────────────────────────────────────────────────
# 규칙 판정
# ─────────────────────────────────────────────────────────────────────────────
def _tracked(root: Path, path: str) -> bool:
    r = subprocess.run(["git", "ls-files", "--error-unmatch", path], cwd=str(root),
                       capture_output=True, text=True)
    return r.returncode == 0


def _mtime(root: Path, path: str) -> float:
    try:
        return (root / path).stat().st_mtime
    except OSError:
        return 0.0


def _matches(patterns: list[str], files: list[str]) -> list[str]:
    hit = []
    for pat in patterns or []:
        pat = pat.replace("\\", "/")
        for f in files:
            if f == pat or fnmatch.fnmatch(f, pat) or (pat.endswith("/**") and f.startswith(pat[:-3])):
                hit.append(f)
    return sorted(set(hit))


def evaluate(root: Path, contract: dict, files: list[str], base: str | None,
             force_all: bool = False) -> list[dict[str, Any]]:
    """조건에 걸린 규칙만 돌려준다. 각 then 항목에 '이미 고쳤는가'를 표시한다."""
    out = []
    for rule in contract.get("rules") or []:
        when = rule.get("when") or {}
        trig = _matches(when.get("files") or [], files)
        if not force_all:
            if not trig:
                continue
            symbols = when.get("symbols") or []
            content = when.get("content") or []
            if symbols or content:
                # 그 파일의 **바뀐 부분**에 단서가 있어야 한다 — 무관한 수정에 매번 뜨면 아무도 안 본다
                blob = "\n".join(changed_text(root, f, base) for f in trig)
                if symbols and not any(s in blob for s in symbols):
                    continue
                if content and not any(c in blob for c in content):
                    continue
        # 트리거 파일 중 가장 최근 수정 시각 — git 이 못 보는 경로의 판정 기준
        trig_mtime = max((_mtime(root, f) for f in trig), default=0.0)
        items = []
        for t in rule.get("then") or []:
            p = (t.get("path") or "").replace("\\", "/")
            if _matches([p], files):
                state = "done"                     # git 이 '이번에 바뀜'을 확인해 줬다
            elif p.startswith("(") or "*" in p:
                state = "manual"                   # (해당 문서) 처럼 경로가 특정되지 않음
            elif not (root / p).exists():
                state = "todo"
            elif _tracked(root, p):
                state = "todo"                     # 추적 중인데 안 바뀌었다 → 진짜 미완료
            else:
                # gitignore 대상(예: layout B 의 wiki/) — git 으로는 알 수 없어 수정 시각으로 본다
                state = "done_guess" if _mtime(root, p) >= trig_mtime else "todo"
            items.append({**t, "path": p, "state": state, "done": state in ("done", "done_guess")})
        out.append({"id": rule.get("id"), "title": rule.get("title"),
                    "triggered_by": trig, "items": items, "note": rule.get("note")})
    return out


# ─────────────────────────────────────────────────────────────────────────────
# 출력
# ─────────────────────────────────────────────────────────────────────────────
def report(results: list[dict], files: list[str], show_done: bool) -> int:
    if not files:
        print("[변경계약] 바뀐 파일이 없습니다.")
        return 0
    print(f"[변경계약] 바뀐 파일 {len(files)}개 · 걸린 규칙 {len(results)}개\n")
    if not results:
        print("  해당하는 규칙이 없습니다.")
        return 0

    pending = 0
    for r in results:
        todo = [i for i in r["items"] if not i["done"]]
        done = [i for i in r["items"] if i["done"]]
        mark = "✔" if not todo else "⚠"
        print(f"  {mark} [{r['id']}] {r['title']}")
        print(f"      ← {', '.join(r['triggered_by'][:3])}"
              + (f" 외 {len(r['triggered_by']) - 3}개" if len(r["triggered_by"]) > 3 else ""))
        for i in todo:
            pending += 1
            tag = "  (사람 판단)" if i["state"] == "manual" else ""
            print(f"      ⬜ {i['path']}{tag}")
            for line in (i.get("what") or "").strip().splitlines():
                print(f"           {line}")
            if i.get("guard"):
                print(f"           ↳ 가드: {i['guard']}")
        if show_done:
            for i in done:
                why = "이번 변경에 포함됨" if i["state"] == "done" else "git 밖 — 수정 시각으로 추정"
                print(f"      ✅ {i['path']}  ({why})")
        elif done:
            guessed = sum(1 for i in done if i["state"] == "done_guess")
            extra = f" (그중 {guessed}개는 수정 시각 추정)" if guessed else ""
            print(f"      ✅ 이미 함께 고친 곳 {len(done)}개{extra}")
        if r.get("note"):
            for line in r["note"].strip().splitlines():
                print(f"      · {line}")
        print()

    if pending:
        print(f"확인할 항목 {pending}개. 이미 했다면 무시해도 된다 — 이 검사는 **경보이지 차단이 아니다**.")
    else:
        print("남은 항목 없음.")
    return 1 if pending else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="변경 계약 검사")
    ap.add_argument("--root", default=None, help="저장소 루트(기본: 이 스크립트의 부모의 부모)")
    ap.add_argument("--contract", default=None, help=f"규칙 파일(기본: {DEFAULT_CONTRACT})")
    ap.add_argument("--base", default=None, help="비교 기준 브랜치/커밋(예: main). 생략 시 커밋 안 한 변경")
    ap.add_argument("--all", action="store_true", help="조건을 무시하고 규칙 전체를 본다")
    ap.add_argument("--show-done", action="store_true", help="이미 고친 항목도 펼쳐 본다")
    ap.add_argument("--json", action="store_true", help="JSON 출력")
    a = ap.parse_args()

    root = Path(a.root).resolve() if a.root else Path(__file__).resolve().parent.parent
    cpath = Path(a.contract) if a.contract else (root / DEFAULT_CONTRACT)
    if not cpath.exists():
        print(f"[변경계약] 규칙 파일이 없습니다: {cpath}", file=sys.stderr)
        return 2
    contract = yaml.safe_load(cpath.read_text(encoding="utf-8")) or {}

    files = changed_files(root, a.base) if not a.all else []
    results = evaluate(root, contract, files, a.base, force_all=a.all)

    if a.json:
        print(json.dumps({"files": files, "rules": results}, ensure_ascii=False, indent=2))
        return 0
    if a.all:
        print(f"[변경계약] 규칙 {len(results)}개 (조건 무시)\n")
        for r in results:
            print(f"  [{r['id']}] {r['title']}")
            for i in r["items"]:
                g = f"  ↳ 가드: {i['guard']}" if i.get("guard") else "  ↳ 가드 없음(자동화 후보)"
                print(f"      - {i['path']}{g}")
            print()
        return 0
    return report(results, files, a.show_done)


if __name__ == "__main__":
    raise SystemExit(main())
