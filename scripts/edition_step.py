#!/usr/bin/env python
"""규격버전 이행 — «한 판씩» 밟게 하는 진행 관리자 (`SDD` §3.15·§3.17·§3.18).

🔴 이 도구는 절차를 «밟지» 않는다.
   이행 절차는 «이 파일을 저 이름으로 바꾸고 절 번호를 한 칸 민다» 처럼 판단이 섞인
   일이라 기계가 못 한다 — v8.188 의 절 이동에서 정규식 하나가 저장소를 절반
   망가뜨린 적이 있다. 밟는 것은 AI 이고(OC-0025 6단계) 커밋은 사람이다(WP-3.11).

이 도구가 잡는 것은 «양쪽 끝» 이다
  시작 전  — 여기서 시작해도 되나 (트리가 깨끗한가 · 지금 어느 판인가)
  마친 뒤  — 여기까지 왔다 (그 판을 설정에 적는다)
  🔴 끝을 기계가 잡으면 «짝이 갈릴» 수 없다 — 그것이 SR-94 의 최소 장치다.

세 모드
  (기본)          지금 상태 — 저장된 규격버전 · 남은 구간 · 트리 청결
  --next          다음 밟을 판 «하나» 와 그 실행 절차   (트리가 깨끗해야 한다)
  --done vN.N     그 판을 마쳤다고 설정에 적는다        (트리는 더러운 것이 정상이다)

규격 저장소는 «찾지» 않는다 (SR-84 · gen_tags.spec_dict 와 같은 방식)
  이 도구가 규격 저장소 «안» 에 살고 scripts/ 는 배포되지 않는다.
  그 저장소가 없으면 이 도구 자체가 없다 — 그래서 설정 자리를 두지 않는다.

사용
  python scripts/edition_step.py --root <대상 저장소>
  python scripts/edition_step.py --root <대상 저장소> --next
  python scripts/edition_step.py --root <대상 저장소> --done v8.190
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_migration_table as M            # noqa: E402  구간·이행표 — SSOT
from check_docs import CONFIG_NAME, EDITION_KEY, _config_data   # noqa: E402


def spec_root() -> Path:
    """규격 저장소 — 도구 «자기 자리» 에서 얻는다 (SR-84)."""
    return Path(__file__).resolve().parent.parent


def stored(root: Path) -> str:
    """그 저장소가 «따라온» 규격버전. 없으면 빈 문자열 — «모름» 이지 «최신» 이 아니다."""
    return str(_config_data(root).get(EDITION_KEY, "")).strip()


def record(root: Path, version: str) -> None:
    """그 «열쇠만» 바꿔 다시 쓴다 — 이 파일은 사람이 쓰는 자리다(`SDD` §5.1).

    🔴 통째로 만들지 않는다 — 다른 열쇠를 잃으면 그 저장소의 검사 설정이 사라진다.
    """
    p = root / CONFIG_NAME
    data = _config_data(root) if p.is_file() else {}
    data[EDITION_KEY] = version
    body = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    p.write_bytes(body.encode("utf-8"))     # 🔴 write_text 는 Windows 에서 CRLF 가 된다


def dirty(root: Path) -> list[str] | None:
    """미커밋 변경. None 이면 git 을 못 읽었다 — «모른다» 와 «깨끗하다» 를 가른다."""
    try:
        p = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"],
                           cwd=str(root), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=20)
    except Exception:
        return None
    if p.returncode != 0:
        return None
    return [l[3:].strip() for l in p.stdout.splitlines() if l.strip()]


def remaining(root: Path) -> list[str]:
    """저장된 판 «다음» 부터 최신까지 — 「이행 없음」은 빠진다."""
    cur = stored(root)
    return M.span(spec_root(), cur) if cur else []


def procedure(version: str) -> str:
    """이행표에서 그 판의 실행 절차 칸."""
    return M.existing(spec_root() / M.TABLE_REL).get(version, "").strip()


def show(root: Path) -> int:
    cur = stored(root)
    print(f"[edition] 대상 {root.name}")
    if not cur:
        print(f"  🔴 규격버전이 없다 — `{CONFIG_NAME}` 의 `{EDITION_KEY}` 를 적는다")
        print("     없는 것은 «최신» 이 아니라 «모름» 이다 — 밟을 구간을 뽑을 수 없다")
        return 1
    rest = remaining(root)
    print(f"  저장된 규격버전  {cur}")
    print(f"  남은 판          {len(rest)}개" + (f" — 다음은 {rest[0]}" if rest else " (최신이다)"))
    d = dirty(root)
    print("  작업 트리        " + ("(git 을 못 읽었다)" if d is None
                                   else "깨끗하다" if not d else f"미커밋 {len(d)}건"))
    return 0


def nxt(root: Path) -> int:
    cur = stored(root)
    if not cur:
        return show(root)
    d = dirty(root)
    if d:
        print(f"[edition] 🔴 작업 트리가 더럽다 — 미커밋 {len(d)}건")
        print("  되돌림이 «사람의 미커밋 작업» 까지 지운다 — 먼저 커밋하거나 치운다")
        return 1
    rest = remaining(root)
    if not rest:
        print(f"[edition] 밟을 것이 없다 — 이미 최신이다 ({cur})")
        return 0
    v = rest[0]                              # 🔴 «하나만» 낸다 — 몰아 밟으면 한 커밋이 커진다
    print(f"[edition] 다음 판 {v}   (남은 {len(rest)}개 중 하나)")
    proc = procedure(v)
    print(f"  실행 절차: {proc}" if proc else
          "  🔴 실행 절차 칸이 비었다 — 이행표를 먼저 채운다")
    print(f"  마치면:    edition_step.py --root {root} --done {v}")
    return 0


def done(root: Path, version: str) -> int:
    known = {M.fmt(v) for v in M.versions(spec_root())}
    if version not in known:
        print(f"[edition] 🔴 그런 판이 없다: {version}", file=sys.stderr)
        return 2
    record(root, version)
    print(f"[edition] 규격버전을 적었다: {version} → {CONFIG_NAME}")
    rest = remaining(root)
    print(f"  남은 판 {len(rest)}개" + (f" — 다음은 {rest[0]}" if rest else " (최신이다)"))
    print("  🔴 지금이 커밋할 때다 — 절차·버전 기록·검사가 «한 커밋» 에 든다(SR-94)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--next", action="store_true", dest="nxt")
    ap.add_argument("--done", metavar="vN.N")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    if a.done:
        return done(root, a.done)
    return nxt(root) if a.nxt else show(root)


if __name__ == "__main__":
    raise SystemExit(main())
