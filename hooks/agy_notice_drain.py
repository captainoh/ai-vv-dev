#!/usr/bin/env python
"""agy_notice_drain — Antigravity 에서 «미뤄 둔 환기» 를 내보낸다.

설계: [SDD_RM §18]<!--r522656490288--> — `documents/SDD/020_SDD_rule_monitoring/180_harness_port.md`

🔴 **왜 이 껍데기가 따로 있나** — 그 harness 는 `PostToolUse` 에서 말하면
   **그 도구 호출이 깨진다**(2026-09-11 실측: 「후크 오류로 파일을 못 읽었다」).
   그래서 H2 는 거기서 모아 두고(`harness.defer`) **같은 invocation 의**
   `PostInvocation` 이 꺼내 말한다. 사람이 보기에 시점은 그대로다.

🔴 **다른 harness 에는 걸지 않는다** — 저쪽은 `PostToolUse` 에서 바로 말한다.
   걸어도 모아 둔 것이 없어 조용하지만, 선언을 늘릴 까닭이 없다.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402

# 알림 문장은 표시 언어 사전에서 이름으로 꺼낸다([DD-RM-89]<!--r100471352443-->) — 그 루트의 차례는 main 이 bind 한다.
# 🔴 사전을 못 읽어도 작업을 멈추지 않는다 — 이름 자체를 낸다.
try:
    import display_language as DL  # noqa: E402
except Exception:                                   # noqa: BLE001
    DL = None


def _m(name: str, /, **values: object) -> str:
    """알림 문장 — 못 꺼내면 이름 자체."""
    try:
        return DL.t(name, **values) if DL is not None else name
    except Exception:                               # noqa: BLE001
        return name


def main() -> int:
    raw = "" if sys.stdin.isatty() else sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:                               # noqa: BLE001
        payload = {}
    try:                                            # 표시 언어 — 그 project 루트의 차례([DD-RM-88]<!--r640568254027-->)
        if DL is not None:
            DL.bind(Path(harness.project_root(payload) or os.getcwd()))
    except Exception:                               # noqa: BLE001
        pass
    return harness.feedback(harness.drain(payload), payload=payload,
                            harness=harness.ANTIGRAVITY)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                          # noqa: BLE001 — 작업을 멈추지 않는다
        sys.stdout.write("{}")
        print(_m("agy_drain.hook_failed", error=e), file=sys.stderr)
        sys.exit(0)
