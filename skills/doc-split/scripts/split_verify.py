#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""나눈 뒤 확인 — 한 문서를 여러 파일로 나눈 «뒤» 에 도는 2차 확인 ([DD-SK-01]<!--r359949656133-->).

AI 가 스스로 맞대 본 «뒤» 에 돈다. 셋을 이 차례로 맞댄다.
  1 문장       [SR-161]<!--r690593101575--> — 나누기 전 문장이 나뉜 파일에 빠짐없이 그대로 있나
  2 검사의 답  [SR-162]<!--r108548886091--> — 지적 · 사슬 셈 · 시험이 나누기 전과 같은가(늘거나 줄거나 빈 답)
  3 근거 이음  [SR-163]<!--r928261620781--> — 그 문서를 근거로 건 문서가 나뉜 파일 전부를 근거로 갖나

🔴 나눈 것을 커밋하기 «전» 에 돈다 — 나누기 전 상태는 `--base` 커밋(기본 HEAD)을 임시 작업 트리로 펼쳐 읽는다.
   나누기 전 사본을 손으로 남기지 않는다 — 사본은 그것이 무엇과 같은지를 다시 보장해야 한다.
🔴 판정 엔진은 «부르기만» 한다 — 문서 검사기 · 사슬 집계 · 신선도의 근거 목록. 같은 판정을 두 벌 갖지 않는다.
   두 트리를 «같은 엔진» 으로 읽으므로 차이는 문서에서만 난다.
🔴 고치지 않는다 — 짚기만 한다. 고치는 것은 AI 이고, 받아들이는 것은 사람이다.

사용:
  python <ai_agent_skills>/skills/doc-split/scripts/split_verify.py --root <저장소> --entry <진입 파일>
      [--original <나누기 전 경로>] [--base HEAD] [--engine <ai_agent_skills>/scripts]

종료 코드: 0 차이 없음 · 1 사람이 볼 차이가 있다(«틀렸다» 가 아니다) · 2 인자나 git 오류
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DOCS = "documents"
SIMILAR = 0.6          # «바뀐 줄» 문턱 — 낱말 하나만 바뀐 줄은 넘고, 다른 줄은 못 넘는다(시험이 정한다)
SHOW = 12              # 한 갈래에서 찍는 줄 수 — 나머지는 개수만

# ── 줄 고르기 ─────────────────────────────────────────────────────────────
# 🔴 참조 Tag 는 «열쇠만» 남긴다 — 별명과 경로는 나눈 뒤 참조 맞추기(`--sync-refs`)가 다시 쓴다.
REF_LINK = re.compile(r"\[[^\]\n]*\]\([^)\n]*\)(<!--[rt]\d{12}-->)")
REF_BARE = re.compile(r"\[[^\]\n]*\](<!--[rt]\d{12}-->)")
# 열쇠 없는 링크는 앞머리 `../` · `./` 만 벗긴다 — 나뉜 파일은 한 단 깊어 상대 깊이가 바뀐다.
PLAIN_LINK = re.compile(r"(\[[^\]\n]*\]\()(?:\.\.?/)+")
DEPTH = re.compile(r"(?:\.\./)+")
SKIP = re.compile(r"^\s*$"                                   # 빈 줄
                  r"|^\s*\|?(\s*:?-+:?\s*\|)+\s*(:?-+:?)?\s*$"  # 표 구분 줄 — `|---|` · `|:-:|`
                  r"|^\s*(-{3,}|\*{3,}|_{3,})\s*$")          # 가로줄


class Fail(Exception):
    """인자나 git 이 답하지 못했다 — 종료 코드 2."""


def norm(line: str) -> str:
    s = REF_LINK.sub(r"\1", line.rstrip())
    s = REF_BARE.sub(r"\1", s)
    return PLAIN_LINK.sub(r"\1", s)


def body_lines(text: str) -> list[tuple[int, str, str]]:
    """frontmatter 를 뺀 본문 — (줄 번호, 원문, 고른 줄). 맞대지 않는 줄은 뺀다."""
    lines = text.replace("\r\n", "\n").split("\n")
    start = 0
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                start = i + 1
                break
    out = []
    for i in range(start, len(lines)):
        if not SKIP.match(lines[i]):
            out.append((i + 1, lines[i].rstrip(), norm(lines[i])))
    return out


def compare_text(before: list[tuple[int, str, str]],
                 after: list[tuple[int, str, str]]) -> tuple[list, list]:
    """[SR-161]<!--r690593101575--> — (빠진 줄, 바뀐 줄). 나눈 뒤에만 있는 줄은 짚지 않는다.

    🔴 «같은 횟수 이상» 을 센다 — 같은 줄이 둘이면 둘이 다 있어야 한다.
    모자란 줄은 나눈 뒤에 «남는» 줄 가운데 낱말이 가장 닮은 것을 찾는다 — 한 줄은 한 번만 짝짓는다.
    """
    lack = Counter(n for _, _, n in before) - Counter(n for _, _, n in after)
    spare = Counter(n for _, _, n in after) - Counter(n for _, _, n in before)
    raw_of = {}
    for _, raw, n in after:
        raw_of.setdefault(n, raw)
    missing, changed = [], []
    for no, raw, n in before:
        if lack[n] <= 0:
            continue
        lack[n] -= 1
        words = n.split()
        best, best_r = None, 0.0
        for cand, cnt in spare.items():
            if cnt <= 0:
                continue
            r = difflib.SequenceMatcher(None, words, cand.split(), autojunk=False).ratio()
            if r > best_r:
                best, best_r = cand, r
        if best is not None and best_r >= SIMILAR:
            spare[best] -= 1
            gone = list((Counter(words) - Counter(best.split())).elements())
            came = list((Counter(best.split()) - Counter(words)).elements())
            changed.append((no, raw, raw_of[best], gone, came))
        else:
            missing.append((no, raw))
    return missing, changed


# ── 검사의 답 ─────────────────────────────────────────────────────────────

def finding_keys(findings: list[dict], names: list[str]) -> Counter:
    """지적을 «자리를 지우고» 센다 — 나누면 경로와 줄 번호가 바뀐다.

    원본 · 진입 파일 · 나뉜 파일의 경로를 한 이름으로 바꾸고 줄 번호를 버린 (코드, 경로, 메시지) 다.
    """
    def sub(s: str) -> str:
        for x in names:
            s = s.replace(x, "<나눈 문서>")
        return DEPTH.sub("", s)          # 나뉜 파일은 한 단 깊다 — 링크를 말하는 지적의 `../` 를 벗긴다
    return Counter((f.get("code", ""), sub(str(f.get("path", ""))), sub(str(f.get("message", ""))))
                   for f in findings)


def split_names(rels: list[str]) -> list[str]:
    """지적 안에서 나눈 문서를 가리킬 수 있는 표기들 — 긴 것부터 바꾼다(짧은 것이 긴 것을 먼저 먹지 않게)."""
    names = set()
    for r in rels:
        names.add(r)
        if r.startswith(DOCS + "/"):
            names.add(r[len(DOCS) + 1:])
        base = r.rsplit("/", 1)[-1]
        if base.lower() != "readme.md":
            names.add(base)
    return sorted(names, key=len, reverse=True)


def compare_counter(before: Counter, after: Counter) -> tuple[list, list]:
    return sorted((after - before).elements()), sorted((before - after).elements())


def compare_chain(before: dict, after: dict) -> list[tuple[str, str, str, list]]:
    """사슬 셈 — 단마다 사라진 것과 생긴 것. (갈래, 단, «사라짐»|«생김», 목록)."""
    out = []
    for kind in ("items", "taken"):
        b, a = before.get(kind, {}), after.get(kind, {})
        for layer in sorted(set(b) | set(a)):
            lost = sorted(set(b.get(layer, [])) - set(a.get(layer, [])))
            got = sorted(set(a.get(layer, [])) - set(b.get(layer, [])))
            if lost:
                out.append((kind, layer, "사라짐", lost))
            if got:
                out.append((kind, layer, "생김", got))
    return out


def run_findings(engine: Path, tree: Path) -> list[dict]:
    p = subprocess.run([sys.executable, "-X", "utf8", str(engine / "check_docs.py"),
                        "--root", str(tree), "--json"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    try:
        return json.loads(p.stdout or "[]")
    except json.JSONDecodeError as e:
        raise Fail(f"문서 검사기의 답을 못 읽었다 ({tree}): {e} — {(p.stderr or '')[:200]}") from e


def run_chain(engine: Path, tree: Path) -> dict:
    """사슬 집계 생성기의 «모으는 함수» 를 그 트리에서 부른다 — 따로 돌려 모듈 상태가 섞이지 않게 한다."""
    p = subprocess.run([sys.executable, "-X", "utf8", __file__, "--_chain", str(tree),
                        "--engine", str(engine)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode != 0:
        raise Fail(f"사슬 셈을 못 했다 ({tree}): {(p.stderr or p.stdout)[:300]}")
    return json.loads(p.stdout)


def chain_dump(engine: Path, tree: Path) -> dict:
    sys.path.insert(0, str(engine))
    import gen_traceability as G  # noqa: PLC0415
    data = G.collect(tree, tree / DOCS)
    return {kind: {layer: sorted(map(str, v)) for layer, v in d.items()} for kind, d in data.items()}


FAILED = re.compile(r"^(?:FAILED|ERROR) (\S+)")


def run_tests(tree: Path) -> tuple[set[str] | None, str]:
    """(실패한 시험, 건너뛴 까닭). 시험이 없으면 None 과 까닭을 낸다 — 건너뛴 것을 조용히 넘기지 않는다."""
    if not (tree / "tests").is_dir():
        return None, "시험이 없다(tests/)"
    p = subprocess.run([sys.executable, "-X", "utf8", "-m", "pytest", "tests", "-q",
                        "-p", "no:cacheprovider"],
                       cwd=tree, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (p.stdout or "") + (p.stderr or "")
    if "No module named pytest" in out:
        return None, "pytest 가 없다"
    return {m.group(1) for m in map(FAILED.match, out.splitlines()) if m}, ""


# ── 근거 이음 ─────────────────────────────────────────────────────────────

def covers(src: str, path: str) -> bool:
    s = src.replace("\\", "/").rstrip("/")
    return path == s or path.startswith(s + "/")


def broken_citers(before: dict[str, list[str]], after: dict[str, list[str]],
                  original: str, split_rels: list[str]) -> list[tuple[str, list[str]]]:
    """[SR-163]<!--r928261620781--> — 나누기 전 원본을 근거로 건 문서 가운데 나뉜 파일 일부가 근거 밖인 것.

    🔴 지금 근거는 신선도 검사기가 «읽는 대로» 받는다 — 짝 폴더가 덧붙은 목록이다([DD-RM-64]<!--r206470931883-->).
    """
    inside = set(split_rels) | {original}
    out = []
    for doc, srcs in sorted(before.items()):
        if doc in inside or not any(covers(s, original) for s in srcs):
            continue
        now = after.get(doc)
        if now is None:
            out.append((doc, ["근거 선언이 사라졌다"]))
            continue
        lost = [f for f in split_rels if not any(covers(s, f) for s in now)]
        if lost:
            out.append((doc, lost))
    return out


# ── git ───────────────────────────────────────────────────────────────────

def git(cwd: Path, *args: str) -> str:
    p = subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if p.returncode != 0:
        raise Fail(f"git {' '.join(args)} — {(p.stderr or '').strip()[:300]}")
    return p.stdout


def outside_changes(top: Path, base: str, prefix: str, keep: set[str]) -> list[str]:
    """나누기 «밖» 의 변경 — 진입 파일 · 나뉜 파일 · 참조 맞추기가 고친 링크 밖.

    🔴 링크만 바뀐 파일은 뺀다 — 고른 줄로 맞대 같으면 참조 맞추기가 한 일이다.
       사전(`Tag.md`)과 기준선(`.json`)은 나누기마다 바뀌므로 뺀다.
    """
    names = set(git(top, "diff", "--name-only", base).split("\n"))
    names |= set(git(top, "ls-files", "--others", "--exclude-standard").split("\n"))
    out = []
    for n in sorted(x for x in names if x):
        if not n.startswith(prefix):
            continue
        rel = n[len(prefix):]
        base_name = rel.rsplit("/", 1)[-1]
        if rel in keep or base_name in ("Tag.md", "Tag_external.md") or \
                (rel.startswith(DOCS + "/") and rel.endswith(".json")):
            continue
        if rel.endswith(".md") and (top / n).is_file():
            try:
                old = git(top, "show", f"{base}:{n}")
            except Fail:
                old = None
            if old is not None:
                new = (top / n).read_text(encoding="utf-8", errors="replace")
                if [x for _, _, x in body_lines(old)] == [x for _, _, x in body_lines(new)]:
                    continue
        out.append(rel)
    return out


# ── 몸통 ──────────────────────────────────────────────────────────────────

def find_engine(given: str | None) -> Path:
    """판정 엔진 자리 — 주지 않으면 이 파일 위로 올라가며 `scripts/check_docs.py` 를 찾는다.

    🔴 절대경로를 박지 않는다(SR-10). copy 로 배포된 자리에서는 못 찾으므로 `--engine` 을 준다.
    """
    cands = [Path(given)] if given else [up / "scripts" for up in Path(__file__).resolve().parents]
    for c in cands:
        if (c / "check_docs.py").is_file() and (c / "check_doc_staleness.py").is_file():
            return c.resolve()
    raise Fail("판정 엔진을 못 찾았다 — --engine <ai_agent_skills>/scripts 를 준다")


def split_set(root: Path, entry: Path) -> list[Path]:
    folder = entry.parent if entry.name.lower() == "readme.md" else entry.with_suffix("")
    if not folder.is_dir():
        raise Fail(f"나뉜 파일의 폴더가 없다: {folder.relative_to(root).as_posix()}/")
    return [entry] + sorted(p for p in folder.rglob("*.md") if p != entry)


def rel_of(root: Path, p: Path) -> str:
    return p.resolve().relative_to(root).as_posix()


def head(items: list, fmt) -> list[str]:
    lines = [fmt(x) for x in items[:SHOW]]
    if len(items) > SHOW:
        lines.append(f"      … {len(items) - SHOW}건 더")
    return lines


def verify(root: Path, entry_arg: str, original_arg: str | None, base: str, engine: Path) -> int:
    root = root.resolve()
    entry = (root / entry_arg).resolve()
    if not entry.is_file():
        raise Fail(f"진입 파일이 없다: {entry_arg}")
    top = Path(git(root, "rev-parse", "--show-toplevel").strip()).resolve()
    prefix = root.relative_to(top).as_posix()
    prefix = "" if prefix == "." else prefix + "/"
    files = split_set(root, entry)
    rels = [rel_of(root, p) for p in files]
    original = (original_arg or rel_of(root, entry)).replace("\\", "/")

    tmp = Path(tempfile.mkdtemp(prefix="split_verify_"))
    wt = tmp / "before"
    # 🔴 줄끝을 바꾸지 않고 펼친다 — `core.autocrlf` 가 켜진 장치에서는 나누기 전 트리만 CRLF 가 되어
    #    줄끝 검사(`검사 E5`)가 «나누기 전에만» 울었다(2026-10-29 실측). 저장소의 `.gitattributes` 는 그대로 산다.
    git(top, "-c", "core.autocrlf=false", "worktree", "add", "--detach", "-q", str(wt), base)
    try:
        before_root = wt / prefix if prefix else wt
        orig_file = before_root / original
        if not orig_file.is_file():
            raise Fail(f"나누기 전 원본이 {base} 에 없다: {original} — 원래 경로를 --original 로 준다")
        return report(root, top, prefix, base, engine, before_root, orig_file, original, files, rels)
    finally:
        subprocess.run(["git", "-C", str(top), "worktree", "remove", "--force", str(wt)],
                       capture_output=True)
        shutil.rmtree(tmp, ignore_errors=True)
        subprocess.run(["git", "-C", str(top), "worktree", "prune"], capture_output=True)


def report(root: Path, top: Path, prefix: str, base: str, engine: Path, before_root: Path,
           orig_file: Path, original: str, files: list[Path], rels: list[str]) -> int:
    print(f"[나눈 뒤 확인] {rels[0]} — 나누기 전: {base}:{original} · 나뉜 파일 {len(files) - 1}개")
    keep = set(rels) | {original}
    outside = outside_changes(top, base, prefix, keep)
    if outside:
        print(f"  ⚠ 나누기 밖의 변경 {len(outside)} — 그 차이도 아래에 함께 나온다(나누기는 꼴만 바꾼다)")
        print("\n".join(head(outside, lambda x: f"      {x}")))
    diffs = 0

    # 1 · 문장
    before = body_lines(orig_file.read_text(encoding="utf-8", errors="replace"))
    after = [x for f in files for x in body_lines(f.read_text(encoding="utf-8", errors="replace"))]
    missing, changed = compare_text(before, after)
    diffs += len(missing) + len(changed)
    print(f"\n1) 문장 — 빠진 줄 {len(missing)} · 바뀐 줄 {len(changed)}")
    print("\n".join(head(missing, lambda x: f"   빠진 줄  L{x[0]}: {x[1][:90]}")))
    print("\n".join(head(changed, lambda x: (
        f"   바뀐 줄  L{x[0]}: {x[1][:90]}\n"
        f"            빠진 낱말: {' '.join(x[3]) or '-'} · 들어온 낱말: {' '.join(x[4]) or '-'}"))))

    # 2 · 검사의 답 — 두 트리를 같은 엔진으로, 동시에 읽는다
    with ThreadPoolExecutor(max_workers=6) as ex:
        fb, fa = ex.submit(run_findings, engine, before_root), ex.submit(run_findings, engine, root)
        cb, ca = ex.submit(run_chain, engine, before_root), ex.submit(run_chain, engine, root)
        tb, ta = ex.submit(run_tests, before_root), ex.submit(run_tests, root)
        names = split_names(sorted(keep))
        more, less = compare_counter(finding_keys(fb.result(), names), finding_keys(fa.result(), names))
        chain = compare_chain(cb.result(), ca.result())
        (t_before, _), (t_after, why) = tb.result(), ta.result()
    diffs += len(more) + len(less) + len(chain)
    print(f"\n2) 검사의 답 — 지적 늘어남 {len(more)} · 줄어듦 {len(less)} · 사슬 셈 차이 {len(chain)}")
    print("\n".join(head(more, lambda k: f"   + {k[0]} {k[1]} — {k[2][:80]}")))
    print("\n".join(head(less, lambda k: f"   - {k[0]} {k[1]} — {k[2][:80]}")))
    print("\n".join(head(chain, lambda c: f"   {c[0]} {c[1]} {c[2]}: {' · '.join(c[3][:8])}"
                                          + (" …" if len(c[3]) > 8 else ""))))
    if t_after is None:
        print(f"   시험 — 건너뜀: {why}")
    else:
        new_fail = sorted(t_after - (t_before or set()))
        diffs += len(new_fail)
        print(f"   시험 — 나눈 뒤에만 실패 {len(new_fail)}")
        print("\n".join(head(new_fail, lambda x: f"      {x}")))
    if less:
        print("   🔴 줄어든 지적은 «그 문서를 읽던 검사가 나뉜 파일을 못 읽는다» 일 수 있다 — 오류 없이 빈 답이다")

    # 3 · 근거 이음 — 신선도 검사기가 읽는 대로
    sys.path.insert(0, str(engine))
    import check_doc_staleness as S  # noqa: PLC0415
    broken = broken_citers(S.collect_source_docs(before_root, [DOCS]),
                           S.collect_source_docs(root, [DOCS]), original, rels)
    diffs += len(broken)
    print(f"\n3) 근거 이음 — 끊긴 문서 {len(broken)}")
    print("\n".join(head(broken, lambda b: f"   {b[0]}\n      근거 밖: {' · '.join(b[1][:4])}"
                                            + (" …" if len(b[1]) > 4 else ""))))

    if diffs:
        print(f"\n[요약] 사람이 볼 차이 {diffs} — «틀렸다» 가 아니다. 늘어난 비율 지적처럼 정당한 차이가 있다")
        return 1
    print("\n[요약] 차이 없음 — 나누기 전과 같은 답이다")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="나눈 뒤 확인 — DD-SK-01")
    ap.add_argument("--root", default=".", help="저장소(문서 루트의 부모) — 절대경로 하드코딩 금지")
    ap.add_argument("--entry", help="나눈 뒤의 진입 파일 (루트 기준)")
    ap.add_argument("--original", help="나누기 전 경로 — 진입 파일 경로를 지키는 꼴이면 생략")
    ap.add_argument("--base", default="HEAD", help="나누기 전 상태의 커밋 (기본 HEAD)")
    ap.add_argument("--engine", help="판정 엔진 폴더 — <ai_agent_skills>/scripts")
    ap.add_argument("--_chain", help=argparse.SUPPRESS)
    a = ap.parse_args()
    try:
        engine = find_engine(a.engine)
        if a._chain:
            print(json.dumps(chain_dump(engine, Path(a._chain)), ensure_ascii=False))
            return 0
        if not a.entry:
            raise Fail("--entry 를 준다")
        return verify(Path(a.root), a.entry, a.original, a.base, engine)
    except Fail as e:
        print(f"[나눈 뒤 확인] {e}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
