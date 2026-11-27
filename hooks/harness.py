#!/usr/bin/env python
"""harness 어댑터 — hook 이 «어느 harness 에서 도는지» 를 흡수한다.

설계: [SDD_RM §18]<!--r522656490288--> — `documents/SDD/020_SDD_rule_monitoring/180_harness_port.md`

🔴 **판정 로직은 여기 없다** — 이 모듈이 맡는 것은 셋뿐이다([SDD_RM §18.2]<!--r674983987327-->).
   (1) 어느 harness 인가  (2) 되먹임을 어떻게 내나  (3) 전사를 어떻게 읽나

🔴 **되먹임이 가장 깊은 차이다**([SDD_RM §18.3]<!--r684526218737-->) — 이벤트 이름이 아니다.
   Claude 는 `exit 2` + stderr 로 말하고, Codex 는 **stdout 에 JSON** 으로 말한다.
   **Codex 는 «말하지 않을 때도» 유효 JSON 을 내야 한다** — 안 내면
   「invalid stop hook JSON output」으로 실패한다(2026-09-11 실측).
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

CLAUDE = "claude"
CODEX = "codex"
ANTIGRAVITY = "antigravity"
UNKNOWN = "unknown"

# 판정 상태 — 🔴 «빈 목록» 과 «못 읽었다» 를 가른다.
#    이 저장소가 「조용한 파괴」라 부르는 것이 정확히 그 혼동이다.
OK = "ok"
UNSUPPORTED = "unsupported"


# ── 다시 찾는 표지 — 언어와 무관한 고정 표지(사전 밖) ─────────────────────────
# 🔴 hook 이 대본에서 자기 · 남의 알림을 다시 찾을 때는 문장이 아니라 이 표지로 찾는다
#    (설계 «남의 문자열 셋에 묶여 있다» · 사람 «권고대로 모두 가»). 문장은 표시 언어 사전에서 오므로
#    문장으로 찾으면 언어가 바뀌는 순간 판정이 조용히 꺼진다. 표지는 «충분히 길게» — 식별자 + 갈래.
MARK_NEW_DOC = "[H2:new_doc]"                 # H2 — 새 문서 알림의 머리
MARK_NEW_DIR = "[H2:new_dir]"                 # H2 — 폴더 첫 문서 환기의 머리 → H7 이 읽는다
MARK_CLOSING = "[H2:closing]"                 # H2 — 마감 환기의 머리(파일당 1회)
MARK_H7 = "[H7:unfollowed_placement]"         # H7 자기 출력의 머리
MARK_H11 = "[H11:no_completion_entry]"        # H11 자기 출력의 머리
MARK_H13 = "[H13:unfollowed_work_start]"      # H13 자기 출력의 머리 — 재발화 방지가 이것으로 찾는다(DD-RM-95)


def which(payload: dict | None = None) -> str:
    """어느 harness 인가 — 환경 · payload · 전사 경로 순으로 본다.

    🔴 **payload 필드 이름으로는 못 가른다** — Codex 의 필드가 Claude 와
       거의 같다(2026-09-11 실측). 그래서 «자리» 를 본다.
    """
    env = (os.environ.get("AGENT_HARNESS") or "").strip().lower()
    if env in (CLAUDE, CODEX, ANTIGRAVITY):
        return env
    if os.environ.get("ANTIGRAVITY_CONVERSATION_ID"):
        return ANTIGRAVITY          # 2026-09-11 실측 — 그 harness 만 이 변수를 준다
    if os.environ.get("CLAUDE_PLUGIN_ROOT") or os.environ.get("CLAUDE_PROJECT_DIR"):
        return CLAUDE
    d = payload or {}
    if "transcriptPath" in d or "conversationId" in d:
        return ANTIGRAVITY          # camelCase 는 그 harness 뿐이다([SDD_RM §18.1]<!--r401307888084-->)
    p = d.get("transcript_path") or ""
    s = str(p).replace("\\", "/").lower()
    if "/.codex/" in s:
        return CODEX
    if "/antigravity" in s:
        return ANTIGRAVITY
    if "/.claude/" in s:
        return CLAUDE
    return UNKNOWN


# ── payload 필드 어댑터 ──────────────────────────────────────────────
#   🔴 **표기가 갈린다** — Claude·Codex 는 snake_case, Antigravity 는 camelCase 다.
#      hook 껍데기가 날 것의 키를 읽으면 harness 마다 갈래가 생긴다. 여기서 흡수한다.

def transcript_path(payload: dict | None) -> str:
    """전사 파일 경로 — 없으면 빈 문자열."""
    d = payload or {}
    return str(d.get("transcript_path") or d.get("transcriptPath") or "")


def tool_use_id(payload: dict | None) -> str:
    """지금 이 도구 호출의 번호 — 없으면 빈 문자열.

    `H2` 의 `already_touched()` 가 «지금 이 호출» 을 빼고 세는 데 쓴다 —
    병렬 호출에서는 hook 이 돌 때 그 호출이 아직 전사에 없을 수 있다(2026-10-27 실측).
    """
    d = payload or {}
    return str(d.get("tool_use_id") or d.get("toolUseId") or "")


MARKER = ".doccheck.json"      # 문서 체계 표지 — 이 파일이 있는 저장소만 체계 안이다


def doc_system_root(start) -> Path | None:
    """문서 체계 루트 — `start` 에서 위로 올라가며 처음 만나는 «표지를 가진» 폴더. 없으면 `None`.

    설계: [DD-RM-68]<!--r529845604762--> — `None` 이면 hook 은 출력도 파일도 없이 끝난다([SR-194]).
    🔴 **표지를 «위로» 찾는다** — 흡수한 module 은 자기 표지가 없어도 품은 저장소의 표지를 받는다.
       가장 가까운 `documents/` 에서 멈추면 그 module 안의 편집이 조용해진다.
    🔴 판정 로직이 아니다 — «이 hook 이 말해도 되는 자리인가» 만 묻는 문턱이다.
    """
    try:
        p = Path(start).resolve()
    except (OSError, ValueError, TypeError):
        return None
    for d in (p, *p.parents):
        try:
            if (d / MARKER).is_file():
                return d
        except OSError:
            return None
    return None


def original_folder(start) -> Path | None:
    """`start` 가 든 저장소의 «원래 작업 폴더» — 기록의 자리와 이름이 여기서 나온다([DD-RM-72]<!--r405974970011-->).

    git 이 답하면 작업 트리의 맨 위다 — 떼어 낸 작업 폴더(worktree)이면 공통 `.git` 을 가진 폴더다.
    git 이 답하지 못하면 표지 루트로 물러서고, 그것도 없으면 `None` 이다.
    🔴 «형제 저장소가 있는 폴더» 를 찾는 `check_docs.workspace_of` 와 합치지 않는다 — 물음이 다르다.
       module 루트에서 그쪽 답은 품은 저장소이고 이쪽은 품은 저장소의 «부모» 를 낸다.
    """
    try:
        p = Path(start).resolve()
    except (OSError, ValueError, TypeError):
        return None
    try:
        r = subprocess.run(["git", "-C", str(p), "rev-parse", "--show-toplevel", "--git-common-dir"],
                           capture_output=True, text=True, timeout=10, encoding="utf-8", errors="replace")
        lines = r.stdout.splitlines() if r.returncode == 0 else []
    except (OSError, ValueError, subprocess.SubprocessError):
        lines = []
    if len(lines) >= 2:
        top, common = Path(lines[0]).resolve(), (p / lines[1]).resolve()
        # 공통 `.git` 이 폴더 이름 `.git` 이면 그 부모가 원래 작업 폴더다 — 보통 저장소에서는 `top` 과 같다
        return common.parent if common.name == ".git" else top
    return doc_system_root(p)


def log_home(start) -> Path | None:
    """hook 기록을 쌓을 폴더 — 원래 작업 폴더의 부모다([DD-RM-72]<!--r405974970011-->). 모르면 `None`."""
    orig = original_folder(start)
    return orig.parent if orig is not None else None


def project_root(payload: dict | None) -> str:
    """작업 뿌리 — 없으면 빈 문자열.

    🔴 **차례는 payload 의 `cwd` 가 먼저, 없으면 `workspacePaths`** 다([DD-RM-03]<!--r198367223677--> «다른 harness»).
       Antigravity 는 판에 따라 `cwd` 를 주지 않는다 — `agy 1.2.1` 에는 없었고 hook 은
       `hooks.json` 이 «있는 폴더» 에서 돌았다(2026-09-11 실측). `agy 1.5.10` 은 작업공간
       폴더를 `cwd` 로 준다(2026-11-17 실측 · `Q-457`).
    🔴 **그것마저 빌 수 있다** — `--add-dir` 없이 돈 턴에서 `[]` 였다.
       비면 부르는 쪽이 `os.getcwd()` 로 떨어진다.
    """
    d = payload or {}
    cwd = d.get("cwd")
    if cwd:
        return str(cwd)
    wp = d.get("workspacePaths") or []
    return str(wp[0]) if wp else ""


def reentered(payload: dict | None, *, harness: str | None = None) -> bool:
    """**같은 종료 흐름에 두 번째로 들어왔나** — 무한루프를 막는 표지.

    | harness | 표지 |
    |---|---|
    | Claude · Codex | `stop_hook_active` |
    | Antigravity | **`executionNum > 0`** — 2026-09-11 실측(0 → 1) |
    """
    d = payload or {}
    if (harness or which(d)) == ANTIGRAVITY:
        try:
            return int(d.get("executionNum") or 0) > 0
        except (TypeError, ValueError):
            return False
    return bool(d.get("stop_hook_active"))


# ── Antigravity 의 되먹임은 «이벤트마다» 꼴이 다르다 (2026-09-11 실측) ────────
#   🔴 **`PostToolUse` 에서 말하면 도구가 «깨진다»** — `injectSteps` 를 냈더니
#      그 도구 호출이 「후크 오류」로 실패해 파일을 못 읽었다. 거기서는 `{}` 만 낸다.
AGY_TOOL, AGY_STOP, AGY_INVOCATION = "tool", "stop", "invocation"


def agy_kind(payload: dict | None) -> str:
    """payload 모양으로 «어느 이벤트인가» 를 가른다 — 인자로 넘길 필요가 없다."""
    d = payload or {}
    if "toolCall" in d:
        return AGY_TOOL
    if "terminationReason" in d or "executionNum" in d:
        return AGY_STOP
    return AGY_INVOCATION


def _agy_out(text: str, payload: dict | None) -> dict:
    kind = agy_kind(payload)
    if kind == AGY_TOOL:
        return {}                       # 🔴 여기서는 어떤 것도 내지 않는다
    if not text:
        return {}
    if kind == AGY_STOP:
        # `continue` 가 멈춤을 막고 루프를 다시 돈다 — Claude 의 `exit 2` 와 같은 뜻이다.
        return {"decision": "continue", "reason": text}
    return {"injectSteps": [{"ephemeralMessage": text}]}


def feedback(text: str, *, block: bool = False, harness: str | None = None,
             payload: dict | None = None) -> int:
    """되먹임을 그 harness 의 꼴로 낸다. **종료코드를 돌려준다**(부르는 쪽이 나간다).

    | harness | 말한다 | 조용하다 |
    |---|---|---|
    | Claude | stderr + `2` | stdout + `0` |
    | Codex  | stdout JSON + `0` | **stdout `{}`** + `0` |
    | Antigravity | **이벤트마다 다르다** — 아래 | stdout `{}` + `0` |

    🔴 **Codex 의 되먹임 «키» 는 아직 미검증이다**(2026-09-11) — 실측에서 확인한 것은
       *「유효 JSON 이어야 한다」* 까지다. `systemMessage` 는 바이너리 문자열에서 읽은 이름이라
       실제로 모델에 닿는지는 **재 봐야 안다**. 닿지 않으면 `additionalContext` 로 바꾼다.

    🔴 **Antigravity 는 `payload` 를 줘야 한다** — 이벤트를 그것으로 가른다.
       안 주면 「말할 수 있는 자리」로 보고 `injectSteps` 를 내는데,
       그 자리가 `PostToolUse` 였으면 **도구가 깨진다**.
    """
    h = harness or which(payload)
    if h == ANTIGRAVITY:
        sys.stdout.write(json.dumps(_agy_out(text, payload), ensure_ascii=False))
        sys.stdout.flush()
        return 0                       # 🔴 막기는 `decision` 이 하지 종료코드가 하지 않는다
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


def silent(harness: str | None = None, payload: dict | None = None) -> int:
    """할 말이 없을 때 — Codex·Antigravity 에서는 그래도 `{}` 를 내야 한다."""
    return feedback("", block=False, harness=harness, payload=payload)


# ── 미루기 — «말 못 하는 자리» 에서 모아 둔다 (Antigravity 전용) ──────────
#   🔴 `PostToolUse` 에서 말하면 **도구가 깨진다**(2026-09-11 실측). 그런데 우리 H2 는
#      바로 그 자리에서 발화한다. 그래서 거기서는 모아 두고, **같은 invocation 의**
#      `PostInvocation` 이 꺼내 말한다 — 사람이 보기에 시점은 그대로다.

def spool(payload: dict | None = None) -> Path:
    """대화마다 하나 — 세션 둘이 섞이지 않게 `conversationId` 로 가른다."""
    cid = str((payload or {}).get("conversationId") or "unknown")
    safe = re.sub(r"[^A-Za-z0-9_-]", "_", cid)[:64]
    return Path(tempfile.gettempdir()) / ("agy_notice_%s.txt" % safe)


def defer(text: str, payload: dict | None = None) -> int:
    """지금은 못 말한다 — 다음 «말할 수 있는» 자리로 미룬다. 종료코드를 돌려준다."""
    if text:
        try:
            # 🔴 `newline=""` — 없으면 Windows 가 LF 를 CRLF 로 바꾼다(tests/test_eol_write.py)
            with spool(payload).open("a", encoding="utf-8", newline="") as fh:
                fh.write(text.rstrip("\n") + "\n")
        except Exception:
            pass                       # 🔴 미루기 실패로 작업을 멈추지 않는다
    return silent(harness=ANTIGRAVITY, payload=payload)


def drain(payload: dict | None = None) -> str:
    """모아 둔 것을 꺼내고 **비운다** — 두 번 말하지 않는다."""
    f = spool(payload)
    try:
        text = f.read_text(encoding="utf-8")
    except Exception:
        return ""
    try:
        f.unlink()
    except Exception:
        pass
    return text.strip()


# ── 전사 ────────────────────────────────────────────────────────────
#   🔴 Claude 는 `{type, message}`, Codex 는 `{timestamp, ordinal, type, payload}` 다.
#      겉이 다르고 «편집 판정 축» 도 다르다([SDD_RM §18.4]<!--r505484942006-->).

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
    if h == ANTIGRAVITY:
        return _agy_edits(transcript, since_last_user=bool(kw.get("since_last_user"))), OK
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


# 🔴 Antigravity 의 편집 도구 — 이름이 Claude·Codex 와 «하나도» 겹치지 않는다.
#    `replace_file_content` 만 2026-09-11 에 실물로 봤고 나머지 넷은 바이너리에서 읽었다.
#    빠뜨리면 `검사` 가 도는 대신 «조용히 침묵» 한다([SDD_RM §18.5.2]<!--r109758860175--> 와 같은 실패).
AGY_EDIT_TOOLS = frozenset({
    "replace_file_content", "write_to_file", "create_file", "edit_notebook", "delete_file",
})

# 인자 키가 «PascalCase» 다. `TargetFile` 만 실측이고 나머지는 후보다 —
#    여럿을 차례로 보므로 이름이 하나 틀려도 나머지가 받는다.
AGY_PATH_KEYS = ("TargetFile", "AbsolutePath", "FilePath", "NotebookPath", "Path")


def _agy_path(args: dict) -> str:
    for k in AGY_PATH_KEYS:
        v = args.get(k)
        if v:
            return str(v)
    return ""


def _agy_edits(transcript: Path, *, since_last_user: bool = False) -> list[str]:
    """Antigravity 전사에서 편집 경로를 모은다.

    🔴 **전사는 payload 와 표기가 다르다** — 이쪽은 **snake_case** 다
       (`step_index`·`tool_calls`·`created_at`). 2026-09-11 실측.
    """
    out: list[str] = []
    try:
        lines = transcript.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return out
    for line in lines:
        if '"tool_calls"' not in line and '"USER_INPUT"' not in line:
            continue                       # 값싼 선별 — 나머지는 파싱하지 않는다
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("type") == "USER_INPUT" and d.get("source") == "USER_EXPLICIT":
            if since_last_user:
                out.clear()                # 새 턴이 시작됐다 — 앞엣것은 이미 알렸다
            continue
        for tc in d.get("tool_calls") or []:
            if (tc or {}).get("name") in AGY_EDIT_TOOLS:
                fp = _agy_path(tc.get("args") or {})
                if fp:
                    out.append(fp)
    return out


def agy_last_reply(transcript: Path) -> str | None:
    """Antigravity 전사에서 «마지막 사용자 입력 뒤» 모델이 쓴 글을 잇는다 — 그 꼴이 아니면 `None`.

    🔴 **글은 `PLANNER_RESPONSE` 의 `content` 에만 있다** — `GENERIC` 은 도구 결과다(2026-11-12 전사 실측).
       도구만 부른 응답은 `content` 가 없다.
    🔴 **`None` 과 빈 글을 가른다** — `None` 은 «이 꼴의 전사가 아니다» 라 부르는 쪽이 제 꼴로 읽는다.
    """
    blocks: list[str] = []
    seen = False
    try:
        lines = transcript.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return None
    for line in lines:
        if '"USER_INPUT"' not in line and '"PLANNER_RESPONSE"' not in line:
            continue                       # 값싼 선별
        try:
            d = json.loads(line)
        except Exception:
            continue
        t = d.get("type")
        if t == "USER_INPUT" and d.get("source") == "USER_EXPLICIT":
            seen = True
            blocks.clear()                 # 새 턴이 시작됐다
        elif t == "PLANNER_RESPONSE":
            seen = True
            c = d.get("content")
            if isinstance(c, str) and c.strip():
                blocks.append(c)
    return "\n".join(blocks) if seen else None


def tool_paths(payload: dict, *, harness: str | None = None) -> list[str]:
    """`PostToolUse` payload 에서 «건드린 경로» 를 뽑는다 — harness 마다 꼴이 다르다.

    | harness | 도구 이름 | 경로가 어디 |
    |---|---|---|
    | Claude | `Write`·`Edit`·`MultiEdit`·`NotebookEdit` | `tool_input.file_path` — **하나** |
    | Codex  | **`apply_patch`** | `tool_input.input` 의 patch 텍스트 — **여럿일 수 있다** |
    | Antigravity | `replace_file_content` 등 | **`toolCall.args.TargetFile`** — PascalCase |

    🔴 **Claude 의 도구 이름을 그대로 두면 Codex 에서 «조용히» 침묵한다** —
       그런 도구가 없어 아무것도 안 걸리고 오류도 안 난다([SDD_RM §18.5.2]<!--r109758860175-->).
    """
    h = harness or which(payload)
    if h == ANTIGRAVITY:
        tc = payload.get("toolCall") or {}
        if tc.get("name") not in AGY_EDIT_TOOLS:
            return []
        fp = _agy_path(tc.get("args") or {})
        return [fp] if fp else []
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
