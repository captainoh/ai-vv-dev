#!/usr/bin/env python
"""hook `H10` 껍데기 — 사슬 문서를 고쳤으면 표면 검사기를 부른다.

설계: `SDD` §3.11 — `documents/SDD/rule_monitoring/03a_hook_doc.md`

🔴 판정 로직이 «없다» — 껍데기다(`SDD` §1.2).
   바뀐 파일을 골라 `check_surface.py` 에 넘기는 것이 전부다.

🔴 «켜고 끄는 스위치» 를 두지 않는다 ([SR-44] · 2026-08-25 정정).
   문서를 고칠 때마다 돌아야 하는데 스위치가 있으면 꺼 둔 채로 굳는다.
   **부를 것이 설정되어 있으면 돈다** — 그것이 유일한 조건이다.

   `<root>/.surface_check.json` 에 검토자를 둔다(`.doccheck.json` 선례).

       {"cmd": "…/agy.exe --sandbox --model gemini-3.7-flash --effort high"}

   경로와 몫이 «장치마다» 달라 설정이 필요한 것이지, 켜고 끄려는 것이 아니다.

🔴 설정이 없어도 «조용히» 넘어가지 않는다 ([SR-45]).
   사슬 문서가 바뀌었는데 부를 것이 없으면 그 사실을 알린다 —
   남기지 않으면 검토를 통과한 편집과 구별되지 않는다.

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
    """🔴 깨진 설정을 «없음» 과 같게 다루지 않는다 (2026-08-25).

    삼키면 사용자는 «켰다» 고 믿는데 장치는 안 돈다 — 이 장치가 막으려는
    바로 그 «조용한 실패» 다. Windows 경로의 역슬래시가 잘못된 escape 가 되어
    실제로 그 경로를 지나갔다.
    """
    p = root / CONFIG
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ValueError(f"{CONFIG} 를 읽지 못했다 — {e}. "
                         "Windows 경로는 «정슬래시» 로 적거나 역슬래시를 두 번 쓴다") from e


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
    try:
        cfg = load_config(root)
    except ValueError as e:
        print(f"[표면] {e}", file=sys.stderr)
        return 2                  # 깨진 설정은 «없음» 이 아니다 — 알린다
    docs = changed_chain_docs(root)
    if not docs:
        return 0                  # 사슬을 안 고쳤다 — 조용한 것이 맞다

    if not cfg.get("cmd"):
        # 🔴 스위치가 아니라 «부를 것이 없다» 는 사실이다 ([SR-45]).
        print(f"[표면] 검토자가 설정되지 않았다 — 사슬 문서 {len(docs)}건이 «검토 없이» 지나간다. "
              f"`{CONFIG}` 에 `cmd` 를 둔다", file=sys.stderr)
        return 2

    here = Path(__file__).resolve().parent.parent / "scripts" / "check_surface.py"
    said = []
    for rel in docs:
        # 🔴 «어긋난 회차» 의 검토자 원문을 남길 자리를 여기서 계산해 넘긴다 (2026-08-26).
        #    검사기가 작업공간을 알 필요가 없다 — `H5` 의 `--log` 와 같은 방식이다.
        #    저장소 «밖» 이라 커밋 소음이 없다. 그 자리가 아니면 그냥 거기 생길 뿐 무해하다.
        cmd = [sys.executable, str(here), "--root", str(root),
               "--file", rel, "--cmd", cfg["cmd"],
               "--log", str(root.parent / ".surface_answers.jsonl")]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True,
                               timeout=cfg.get("timeout", 240),
                               encoding="utf-8", errors="replace")
        except (OSError, subprocess.TimeoutExpired):
            said.append(f"[표면] {rel} — 검사기를 부르지 못했다. 검토 없이 지나갔다")
            continue
        lines = [l for l in r.stdout.splitlines()
                 if l.strip() and "건너뛴다" not in l]
        # 🔴 «비정상 종료» 를 삼키지 않는다 (Phase 20 · 2026-09-01).
        #    종전에는 `stdout` 만 읽어, 검사기가 예외로 죽으면 **아무 말이 없었다** —
        #    설정을 둔 사용자에게는 「검토를 통과했다」와 구별되지 않는다([SR-45]).
        #    까닭은 `stderr` 끝줄이 갖는다. 막지는 않는다([SR-27]).
        if r.returncode != 0 and not lines:
            tail = (r.stderr or "").strip().splitlines()[-1:] or ["까닭이 없다"]
            said.append(f"[표면] {rel} — 검사기가 실패했다(exit {r.returncode}) "
                        f"— {tail[0][:120]}. 검토 없이 지나갔다")
            continue
        said.extend(lines)

    if said:
        print("\n".join(said), file=sys.stderr)
        return 2                  # 되먹인다 — 막는 것이 아니다
    return 0


if __name__ == "__main__":
    sys.exit(main())
