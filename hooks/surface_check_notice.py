#!/usr/bin/env python
"""hook `H10` 껍데기 — 사슬 문서를 고쳤으면 표면 검사기를 부른다.

설계: `SDD` §3.11 — `documents/SDD/rule_monitoring/03a_hook_doc.md`

🔴 판정 로직이 «없다» — 껍데기다(`SDD` §1.2).
   바뀐 파일을 골라 `check_surface.py` 에 넘기는 것이 전부다.

🔴 기본은 꺼져 있다. 이 저장소에서 처음으로 «밖» 을 부르는 장치라
   연결·인증·몫이 없으면 안 돈다. 켜는 것은 «장치별» 설정이다 —
   공용 규약에 박으면 다른 기계에서 검사가 통째로 죽는다([SR-45]).

   `<root>/.surface_check.json` 에 이렇게 둔다(`.doccheck.json` 선례).

       {"enabled": true, "cmd": "…/agy.exe --sandbox --model gemini-3.7-flash"}

🔴 막지 않는다([SR-27]) — 어떤 경우에도 `exit 0` 이다.
   막으면 곧 우회되고, 우회가 굳으면 켜 두어도 돌지 않는 장치가 된다.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

CONFIG = ".surface_check.json"
CHAIN = ("documents/OCD/", "documents/SyRS/", "documents/SDD/")


def find_root(start: Path) -> Path | None:
    for p in [start, *start.parents]:
        if (p / "documents").is_dir():
            return p
    return None


def load_config(root: Path) -> dict:
    p = root / CONFIG
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def changed_chain_docs(root: Path) -> list[str]:
    """미커밋 사슬 문서. git 이 없으면 빈 목록이다."""
    try:
        r = subprocess.run(["git", "-C", str(root), "status", "--porcelain"],
                           capture_output=True, text=True, timeout=20,
                           encoding="utf-8", errors="replace")
    except (OSError, subprocess.TimeoutExpired):
        return []
    out = []
    for line in r.stdout.splitlines():
        rel = line[3:].strip().strip('"')
        if rel.endswith(".md") and any(rel.startswith(c) for c in CHAIN):
            out.append(rel)
    return out


def main() -> int:
    try:
        sys.stdin.read()          # Stop hook 은 stdin 을 준다 — 쓰지 않지만 비워야 한다
    except Exception:             # noqa: BLE001 — stdin 이 없어도 계속한다
        pass

    root = find_root(Path.cwd())
    if root is None:
        return 0
    cfg = load_config(root)
    if not cfg.get("enabled"):
        return 0                  # 조용히 — 꺼 둔 것은 결함이 아니다

    docs = changed_chain_docs(root)
    if not docs:
        return 0

    here = Path(__file__).resolve().parent.parent / "scripts" / "check_surface.py"
    said = []
    for rel in docs:
        cmd = [sys.executable, str(here), "--root", str(root), "--file", rel]
        if cfg.get("cmd"):
            cmd += ["--cmd", cfg["cmd"]]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True,
                               timeout=cfg.get("timeout", 240),
                               encoding="utf-8", errors="replace")
        except (OSError, subprocess.TimeoutExpired):
            said.append(f"[표면] {rel} — 검사기를 부르지 못했다. 검토 없이 지나갔다")
            continue
        for line in r.stdout.splitlines():
            if line.strip() and "건너뛴다" not in line:
                said.append(line)

    if said:
        print("\n".join(said), file=sys.stderr)
        return 2                  # 되먹인다 — 막는 것이 아니다
    return 0


if __name__ == "__main__":
    sys.exit(main())
