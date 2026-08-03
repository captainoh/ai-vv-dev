#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""문서 신선도(provenance staleness) 검사 — 근거가 바뀌었는데 문서가 안 고쳐진 경우를 짚는다.

각 .md 프런트매터의 `source:`(그 글의 근거가 된 코드·문서 경로)를 sha256 으로 해시해
기준선(baseline)과 비교한다. 근거가 바뀌면 그 문서를 STALE 로 표시한다.

  🔴 기계는 «바뀌었다» 까지만 말한다. 그래서 고쳐야 하는지는 AI·사람이 문맥을 읽어 정한다
     (SyRS SR-34 · SR-28 의 boundary 안). 설계는 rule_monitoring_design.md §4.2.

  🔴 mtime 이 아니라 «내용» 해시를 쓴다 — git checkout 이 파일 시각을 전부 현재로 리셋하므로,
     브랜치를 한 번 오가면 모든 문서가 STALE 이 되어 경보가 통째로 무의미해진다.

  🔴 `source:` 를 안 적은 문서는 이 층에 «보이지 않는다» — 침묵은 「신선함」이 아니다.
     관계는 문맥이라 기계가 유도할 수 없어 AI 가 선언한다.

출처 — 🔴 이 파일은 «복사» 다 (2026-08-03).
  원본: md_to_video/scripts/check_doc_staleness.py (그쪽 CLAUDE.md 가 이름으로 부르고 있어 지울 수 없다)
  바꾼 것은 기본값 둘(--root · --scan)과 이 머리말뿐이고 **판정 로직은 그대로**다.
  두 벌이 갈라지지 않게 하려면 한쪽만 고치지 말 것. 해소 계획은 SDD §4.2 「복사」 절에 있다.

동작:
  --update : 현재 근거 해시를 기준선(<root>/documents/.doc_provenance.json)에 기록·갱신
  (기본)   : 현재 해시를 기준선과 비교 → STALE/MISSING/UNTRACKED 보고. 둘 이상 있으면 exit 1

  🔴 --update 를 hook 이나 CI 에 «자동으로» 걸지 않는다. 그 순간 이 층은 아무것도 못 본다
     (「거짓 신선」 — 문서를 안 고치고 기준선만 갱신하면 최신으로 보인다).

사용:
  python <ai_agent_skills>/scripts/check_doc_staleness.py --root .            # 검사
  python <ai_agent_skills>/scripts/check_doc_staleness.py --root . --update   # 기준선 생성·갱신
  python <ai_agent_skills>/scripts/check_doc_staleness.py --root . --json     # 기계 판독
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

DEFAULT_SCAN = ["documents"]                          # 이 저장소는 문서 루트 하나다
DEFAULT_BASELINE = "documents/.doc_provenance.json"   # 🔴 .doccheck.json 과 자리가 다르다(SDD §4.2)


def frontmatter_lines(text: str) -> list[str] | None:
    """파일 선두의 `---`…`---` 블록 줄들을 반환(없으면 None).

    legacy 한글 머리글(`갱신:` 안에 콜론·백틱 등)이 섞여 있어 **전체 YAML 파싱은 취약**하다.
    그래서 블록만 떼어내고, 필요한 `source:` 키는 라인 단위로만 뽑는다(§parse_source).
    """
    if not text.startswith("---"):
        return None
    lines = text.splitlines()
    if lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i]
    return None


def parse_source(fm: list[str]) -> list[str]:
    """프런트매터 줄들에서 최상위 `source:` 값만 추출. 블록 리스트/인라인 리스트/단일 모두 지원."""
    out: list[str] = []
    i, n = 0, len(fm)
    while i < n:
        m = re.match(r"^source:\s*(.*)$", fm[i])  # 최상위 키(들여쓰기 없음)만
        if not m:
            i += 1
            continue
        inline = m.group(1).strip()
        if inline:  # `source: a` 또는 `source: [a, b]`
            if inline.startswith("[") and inline.endswith("]"):
                out += [s.strip().strip("'\"") for s in inline[1:-1].split(",") if s.strip()]
            else:
                out.append(inline.strip("'\""))
            i += 1
            continue
        # 블록 리스트: 뒤따르는 들여쓴 `- 경로` 줄들
        j = i + 1
        while j < n:
            lm = re.match(r"^\s+-\s*(.+)$", fm[j])
            if not lm:
                break
            out.append(lm.group(1).strip().strip("'\""))
            j += 1
        i = j
    return out


def sha256_of(path: Path) -> str | None:
    if not path.is_file():
        return None
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def collect_source_docs(root: Path, scan_dirs: list[str]) -> dict[str, list[str]]:
    """{문서 상대경로: [근거 상대경로, ...]} — `source:` 프런트매터가 있는 .md 만."""
    result: dict[str, list[str]] = {}
    for d in scan_dirs:
        base = root / d
        if not base.exists():
            continue
        for md in base.rglob("*.md"):
            try:
                fm = frontmatter_lines(md.read_text(encoding="utf-8"))
            except (UnicodeDecodeError, OSError):
                continue
            if not fm:
                continue
            src = parse_source(fm)
            if not src:
                continue
            rel = md.relative_to(root).as_posix()
            result[rel] = src
    return result


def load_baseline(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}


def run(root: Path, scan_dirs: list[str], baseline_path: Path, update: bool, as_json: bool) -> int:
    docs = collect_source_docs(root, scan_dirs)

    if update:
        snapshot: dict[str, dict[str, str | None]] = {}
        for doc, sources in sorted(docs.items()):
            snapshot[doc] = {s: sha256_of(root / s) for s in sources}
        baseline_path.parent.mkdir(parents=True, exist_ok=True)
        baseline_path.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8")
        n_docs = len(snapshot)
        n_src = sum(len(v) for v in snapshot.values())
        print(f"[갱신] 기준선 기록: 문서 {n_docs}개 · 근거 {n_src}개 → {baseline_path.relative_to(root).as_posix()}")
        return 0

    baseline = load_baseline(baseline_path)
    findings = {"ok": [], "stale": [], "missing": [], "untracked": []}
    for doc, sources in sorted(docs.items()):
        base_doc = baseline.get(doc, {})
        for s in sources:
            cur = sha256_of(root / s)
            if cur is None:
                findings["missing"].append((doc, s))
            elif doc not in baseline or s not in base_doc:
                findings["untracked"].append((doc, s))
            elif base_doc.get(s) != cur:
                findings["stale"].append((doc, s))
            else:
                findings["ok"].append((doc, s))

    if as_json:
        print(json.dumps(findings, ensure_ascii=False, indent=2))
    else:
        _print_report(findings)

    return 1 if (findings["stale"] or findings["missing"]) else 0


def _print_report(f: dict) -> None:
    if not any(f.values()):
        print("[신선도] source: 프런트매터를 가진 문서가 없음(추적 대상 0).")
        return
    print(f"[신선도] OK {len(f['ok'])} · STALE {len(f['stale'])} · MISSING {len(f['missing'])} · UNTRACKED {len(f['untracked'])}")
    for doc, s in f["stale"]:
        print(f"  ⚠ STALE     {doc}\n              ← 근거 변경됨: {s} (문서 재검토·갱신 후 --update)")
    for doc, s in f["missing"]:
        print(f"  ✗ MISSING   {doc}\n              ← 근거 없음: {s} (경로 오타 또는 삭제)")
    for doc, s in f["untracked"]:
        print(f"  · UNTRACKED {doc} ← {s} (기준선에 없음: --update 로 등록)")


def main() -> int:
    ap = argparse.ArgumentParser(description="문서 신선도(provenance) 검사 — SyRS SR-34")
    ap.add_argument("--root", default=".", help="프로젝트 루트 (절대경로 하드코딩 금지)")
    ap.add_argument("--scan", nargs="*", default=DEFAULT_SCAN, help=f"스캔 디렉토리(기본: {DEFAULT_SCAN})")
    ap.add_argument("--baseline", default=None, help=f"기준선 JSON 경로(기본: <root>/{DEFAULT_BASELINE})")
    ap.add_argument("--update", action="store_true",
                    help="현재 해시를 기준선에 기록·갱신 — 🔴 문서를 «고친 뒤에만» 돌린다")
    ap.add_argument("--json", action="store_true", help="JSON 출력")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    baseline_path = Path(args.baseline) if args.baseline else (root / DEFAULT_BASELINE)
    return run(root, args.scan, baseline_path, args.update, args.json)


if __name__ == "__main__":
    raise SystemExit(main())
