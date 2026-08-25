#!/usr/bin/env python
"""표면 검사기 — 바뀐 문장을 외부 검토자에게 묻고 답을 대조한다.

설계: `SDD` §1(범주 `D`) · §3.11 · §3.11.1 — `documents/SDD/rule_monitoring/`
판정 기록: `Decisions/0021_surface_check_by_external_model.md`

흐름
    바뀐 줄 → 층·문서 판정 → 항목 고르기 → 프롬프트 → 외부 호출 → 대조 → 보고

🔴 기본은 꺼져 있다. 이 저장소에서 처음으로 «밖» 을 부르는 장치라
   연결·인증·몫이 없으면 안 돈다. 다른 검사기는 오프라인에서도 돌고,
   그 성질을 잃으면 «검사를 안 돌리는 습관» 이 생긴다([SR-45]).

🔴 못 돌면 «조용히» 지나가지 않는다 — 건너뛴 사실을 남긴다.
   남기지 않으면 검토를 통과한 편집과 구별되지 않는다.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_docs import strip_tags                      # noqa: E402
from gen_surface_prompt import build as build_prompt   # noqa: E402
from surface_candidates import candidates, live_lines  # noqa: E402

STATE = "documents/.surface_state.json"
LAYER_DIR = {"OCD": "OCD", "SyRS": "SyRS", "SDD": "SDD"}
THIS_FILE = re.compile(r"^\|\s*\**이 파일\**\s*\|(.+?)\|\s*$")
ENTRY = re.compile(r"^\|\s*\**진입점\**\s*\|.*?\]\(([^)]+)\)")


# ── 층·문서 판정 (`SDD` §3.11.1) ─────────────────────────────────
def resolve_layer(rel: str) -> str | None:
    """층은 «경로» 가 정한다 — `type` 은 문서 종류이지 층이 아니다."""
    parts = Path(rel).as_posix().split("/")
    if len(parts) < 2 or parts[0] != "documents":
        return None
    for layer, folder in LAYER_DIR.items():
        if parts[1] == folder:
            return layer
    return None


def resolve_document(root: Path, rel: str) -> str:
    """판정 단위 — 폴더가 된 문서의 조각이면 «진입점» 을 따라 올라간다."""
    p = root / rel
    if not p.exists():
        return rel
    for line in p.read_text(encoding="utf-8", errors="replace").splitlines()[:30]:
        m = ENTRY.match(line.strip())
        if m:
            target = (p.parent / m.group(1)).resolve()
            try:
                return target.relative_to(root.resolve()).as_posix()
            except ValueError:
                return rel
    return rel


def section_coord(root: Path, rel: str) -> str | None:
    """머리글 `이 파일` 행이 말하는 절 좌표 — `SDD §2` 꼴."""
    p = root / rel
    if not p.exists():
        return None
    for line in p.read_text(encoding="utf-8", errors="replace").splitlines()[:30]:
        m = THIS_FILE.match(line.strip())
        if m:
            return re.sub(r"[`*]", "", strip_tags(m.group(1))).strip()
    return None


# ── 증분 (`SDD` §3.11) ───────────────────────────────────────────
def _norm(line: str) -> str:
    """숨은 번호를 지운 «내용» — 닻만 심긴 줄을 다시 묻지 않는다."""
    return strip_tags(line).strip()


def _key(line: str) -> str:
    return hashlib.sha1(_norm(line).encode("utf-8")).hexdigest()[:12]


def load_state(root: Path) -> dict:
    p = root / STATE
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def save_state(root: Path, state: dict) -> None:
    (root / STATE).write_text(
        json.dumps(state, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
        encoding="utf-8")


def new_lines(root: Path, rel: str, state: dict) -> list[tuple[int, str]]:
    """지난번에 안 본 «내용» 줄만. 빈 줄은 세지 않는다."""
    text = (root / rel).read_text(encoding="utf-8", errors="replace")
    seen = set(state.get(rel, []))
    return [(n, l) for n, l in live_lines(text) if _norm(l) and _key(l) not in seen]


def mark_seen(root: Path, rel: str, state: dict) -> None:
    text = (root / rel).read_text(encoding="utf-8", errors="replace")
    state[rel] = sorted({_key(l) for _, l in live_lines(text) if _norm(l)})


# ── 대조 (`SDD` §3.11 · `ADR-0021` §2.1) ─────────────────────────
BLOCK = re.compile(r"ITEM\s+(\S+)\s+JUDGE\s+(\S+)\s+LINES\s+([^\n]*)", re.S)


def verify(root: Path, doc_rel: str, layer: str, asked: list[str], answer: str) -> list[tuple]:
    """(항목, 등급, 말) — 등급은 `오류` · `표시` · `통과`."""
    text = (root / doc_rel).read_text(encoding="utf-8", errors="replace")
    lines = live_lines(text)
    lo, hi = (lines[0][0], lines[-1][0]) if lines else (0, 0)
    cand = candidates(text, layer)
    got = {m.group(1): (m.group(2), m.group(3)) for m in BLOCK.finditer(answer)}
    out = []
    for item in asked:
        if item not in got:
            out.append((item, "오류", "답이 없다")); continue
        judge, raw = got[item]
        nums = [int(x) for x in re.findall(r"L(\d+)", raw)]
        if judge == "Yes" and not nums:
            out.append((item, "오류", "Yes 인데 근거 줄이 없다")); continue
        bad = [n for n in nums if not (lo <= n <= hi)]
        if bad:
            out.append((item, "오류", f"그 문서에 없는 줄 {bad}")); continue
        if item in cand:
            off = [n for n in nums if n not in cand[item]]
            if off:
                # 🔴 기각이 아니다 — 정규식이 못 본 것을 보게 하려고 부른 것이다.
                out.append((item, "표시", f"후보 밖 {off} — 정규식이 못 본 자리일 수 있다"))
                continue
        out.append((item, "통과", judge))
    return out


# ── 기동 ─────────────────────────────────────────────────────────
def run_external(cmd: list[str], prompt: str, timeout: int) -> tuple[bool, str]:
    """못 돌면 (False, 사유) — 막지 않는다([SR-27])."""
    try:
        r = subprocess.run(cmd + [f"--print={prompt}"], capture_output=True,
                           text=True, timeout=timeout, encoding="utf-8", errors="replace")
    except (OSError, subprocess.TimeoutExpired) as e:
        return False, f"부르지 못했다 — {type(e).__name__}"
    if r.returncode != 0:
        return False, f"검토자가 실패했다 — exit {r.returncode}"
    return True, r.stdout


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--file", required=True, help="바뀐 파일 (저장소 상대경로)")
    ap.add_argument("--cmd", help="검토자 명령. 없으면 «건너뛴다»")
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--dry-run", action="store_true", help="프롬프트만 낸다")
    a = ap.parse_args()

    root = a.root.resolve()
    layer = resolve_layer(a.file)
    if not layer:
        print(f"[표면] 사슬 문서가 아니다 — 건너뛴다 ({a.file})")
        return 0

    doc = resolve_document(root, a.file)
    state = load_state(root)
    fresh = new_lines(root, a.file, state)
    if not fresh:
        print(f"[표면] 새로 볼 줄이 없다 — 건너뛴다 ({a.file})")
        return 0

    coord = section_coord(root, a.file)
    prompt = build_prompt(root, layer, doc)
    if coord:
        prompt += f"\n\n## 이번에 바뀐 자리\n\n{coord} — 줄 {[n for n, _ in fresh][:20]}\n"

    if a.dry_run:
        print(prompt)
        return 0
    if not a.cmd:
        # 🔴 조용히 지나가지 않는다 ([SR-45]).
        print(f"[표면] 검토자가 설정되지 않았다 — {a.file} 의 {len(fresh)}줄이 «검토 없이» 지나갔다")
        return 0

    ok, out = run_external(a.cmd.split(), prompt, a.timeout)
    if not ok:
        print(f"[표면] {out} — {a.file} 의 {len(fresh)}줄이 «검토 없이» 지나갔다")
        return 0

    asked = re.findall(r"^([A-Z]\d)\s+\(", prompt, re.M)
    result = verify(root, doc, layer, asked, out)
    bad = [r for r in result if r[1] != "통과"]
    yes = [r for r in result if r[1] == "통과" and r[2] == "Yes"]
    for item, grade, why in bad + yes:
        print(f"  [{grade}] {item} — {why}")
    mark_seen(root, a.file, state)
    save_state(root, state)
    print(f"[표면] {a.file} — 물음 {len(asked)} · 지적 {len(bad) + len(yes)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
