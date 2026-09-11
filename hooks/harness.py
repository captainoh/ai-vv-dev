#!/usr/bin/env python
"""harness 어댑터 — hook 이 «어느 harness 에서 도는지» 를 흡수한다.

설계: `SDD` §18 — `documents/SDD/020_SDD_rule_monitoring/180_harness_port.md`

🔴 **판정 로직은 여기 없다** — 이 모듈이 맡는 것은 셋뿐이다(§18.2).
   (1) 어느 harness 인가  (2) 되먹임을 어떻게 내나  (3) 전사를 어떻게 읽나

🔴 **되먹임이 가장 깊은 차이다**(§18.3) — 이벤트 이름이 아니다.
   Claude 는 `exit 2` + stderr 로 말하고, Codex 는 **stdout 에 JSON** 으로 말한다.
   **Codex 는 «말하지 않을 때도» 유효 JSON 을 내야 한다** — 안 내면
   「invalid stop hook JSON output」으로 실패한다(2026-09-11 실측).
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

CLAUDE = "claude"
CODEX = "codex"
UNKNOWN = "unknown"

# 판정 상태 — 🔴 «빈 목록» 과 «못 읽었다» 를 가른다.
#    이 저장소가 「조용한 파괴」라 부르는 것이 정확히 그 혼동이다.
OK = "ok"
UNSUPPORTED = "unsupported"


def which(payload: dict | None = None) -> str:
    """어느 harness 인가 — 환경 · payload · 전사 경로 순으로 본다.

    🔴 **payload 필드 이름으로는 못 가른다** — Codex 의 필드가 Claude 와
       거의 같다(2026-09-11 실측). 그래서 «자리» 를 본다.
    """
    env = (os.environ.get("AGENT_HARNESS") or "").strip().lower()
    if env in (CLAUDE, CODEX):
        return env
    if os.environ.get("CLAUDE_PLUGIN_ROOT") or os.environ.get("CLAUDE_PROJECT_DIR"):
        return CLAUDE
    p = (payload or {}).get("transcript_path") or ""
    s = str(p).replace("\\", "/").lower()
    if "/.codex/" in s:
        return CODEX
    if "/.claude/" in s:
        return CLAUDE
    return UNKNOWN


def feedback(text: str, *, block: bool = False, harness: str | None = None) -> int:
    """되먹임을 그 harness 의 꼴로 낸다. **종료코드를 돌려준다**(부르는 쪽이 나간다).

    | harness | 말한다 | 조용하다 |
    |---|---|---|
    | Claude | stderr + `2` | stdout + `0` |
    | Codex  | stdout JSON + `0` | **stdout `{}`** + `0` |

    🔴 **Codex 의 되먹임 «키» 는 아직 미검증이다**(2026-09-11) — 실측에서 확인한 것은
       *「유효 JSON 이어야 한다」* 까지다. `systemMessage` 는 바이너리 문자열에서 읽은 이름이라
       실제로 모델에 닿는지는 **재 봐야 안다**. 닿지 않으면 `additionalContext` 로 바꾼다.
    """
    h = harness or which()
    if h == CODEX:
        # 🔴 `block` 은 Claude 의 «종료코드» 축이다 — Codex 는 말할 것이 있으면 낸다.
        out = {"systemMessage": text} if text else {}
        sys.stdout.write(json.dumps(out, ensure_ascii=False))
        sys.stdout.flush()
        return 0                       # 🔴 Codex 는 «막기» 를 종료코드로 하지 않는다
    if block:
        if text:
            sys.stderr.write(text + "\n")
        return 2
    if text:
        sys.stdout.write(text + "\n")
    return 0


def silent(harness: str | None = None) -> int:
    """할 말이 없을 때 — Codex 에서는 그래도 `{}` 를 내야 한다."""
    return feedback("", block=False, harness=harness)


# ── 전사 ────────────────────────────────────────────────────────────
#   🔴 Claude 는 `{type, message}`, Codex 는 `{timestamp, ordinal, type, payload}` 다.
#      겉이 다르고 «편집 판정 축» 도 다르다(§18.4).

def edits(transcript: Path, *, harness: str | None = None,
          claude_reader=None, **kw) -> tuple[list[str], str]:
    """편집된 경로와 **판정 상태**를 함께 돌려준다.

    🔴 **상태를 함께 내는 까닭** — 「편집이 없었다」와 「못 읽었다」가
       둘 다 빈 목록이면 부르는 쪽이 **조용히 잘못 판정한다**.

    🔴 **Codex 는 아직 «못 읽는다»**(2026-09-11) — 그 전사에는 편집 «도구» 가 없다.
       실측에서 나온 도구는 `shell_command`·`exec_command` 뿐이고,
       편집은 그 셸 명령 «안» 에 섞인다. 인자에서 경로를 뽑으면 정밀도가 낮다.
       **표본이 생기기 «전» 에는 짐작으로 구현하지 않는다** — 틀린 판정이
       「검토하라」 환기를 엉뚱한 자리에 내보낸다.
    """
    h = harness or which()
    if h == CLAUDE and claude_reader is not None:
        return list(claude_reader(transcript, **kw)), OK
    if h == CODEX:
        return _codex_edits(transcript, since_last_user=bool(kw.get("since_last_user"))), OK
    return [], UNSUPPORTED


# 🔴 Codex 의 편집은 «셸» 이 아니라 `apply_patch` 다 (2026-09-11 표본).
#    `response_item` · `payload.type == "custom_tool_call"` · `name == "apply_patch"` 이고
#    `input` 이 patch 텍스트다. 그 안의 `*** <동사> File: <경로>` 줄이 대상을 말한다.
#    `exec_command`(셸)에서 경로를 짐작하지 «않는다» — 정밀도가 낮아 엉뚱한 환기를 낸다.
PATCH_FILE = re.compile(r"^\*\*\* (?:Update|Add|Delete) File: (.+?)\s*$", re.M)


def _codex_edits(transcript: Path, *, since_last_user: bool = False) -> list[str]:
    """Codex 전사에서 편집 경로를 순서대로 모은다.

    `since_last_user` 면 **마지막 사용자 발언 이후**만 남긴다 — Claude 갈래와 같은 뜻이다.
    """
    out: list[str] = []
    try:
        lines = transcript.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return out
    for line in lines:
        if '"custom_tool_call"' not in line and '"message"' not in line:
            continue                       # 값싼 선별 — 나머지는 파싱하지 않는다
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("type") != "response_item":
            continue
        p = d.get("payload") or {}
        t = p.get("type")
        if t == "message":
            if since_last_user and p.get("role") == "user":
                out.clear()                # 새 턴이 시작됐다 — 앞엣것은 이미 알렸다
            continue
        if t == "custom_tool_call" and p.get("name") == "apply_patch":
            out += PATCH_FILE.findall(str(p.get("input") or ""))
    return out


def tool_paths(payload: dict, *, harness: str | None = None) -> list[str]:
    """`PostToolUse` payload 에서 «건드린 경로» 를 뽑는다 — harness 마다 꼴이 다르다.

    | harness | 도구 이름 | 경로가 어디 |
    |---|---|---|
    | Claude | `Write`·`Edit`·`MultiEdit`·`NotebookEdit` | `tool_input.file_path` — **하나** |
    | Codex  | **`apply_patch`** | `tool_input.input` 의 patch 텍스트 — **여럿일 수 있다** |

    🔴 **Claude 의 도구 이름을 그대로 두면 Codex 에서 «조용히» 침묵한다** —
       그런 도구가 없어 아무것도 안 걸리고 오류도 안 난다(`SDD` §18.5.2).
    """
    h = harness or which(payload)
    name = payload.get("tool_name") or ""
    ti = payload.get("tool_input") or {}
    if h == CODEX:
        if name != "apply_patch":
            return []
        return PATCH_FILE.findall(str(ti.get("input") or ""))
    if name not in CLAUDE_EDIT_TOOLS:
        return []
    fp = ti.get("file_path")
    return [str(fp)] if fp else []


CLAUDE_EDIT_TOOLS = frozenset({"Write", "Edit", "MultiEdit", "NotebookEdit"})
