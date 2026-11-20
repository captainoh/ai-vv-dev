#!/usr/bin/env python
"""hook H12 — 표준 입력으로 python 에 코드를 넘기는 셸 명령을 «돌기 전에» 막는다.

설계: [SDD_RM §3.16]<!--r883654895328--> — `documents/SDD/020_SDD_rule_monitoring/035_hook_exec_guard.md` (DD-RM-70)
요구: SR-196 · 시험: IT-40(합성) · IT-41(실제 세션)

🔴 감시가 아니라 «실행 안전 장치» 다 — 문서 체계 표지의 문(DD-RM-68) 밖에 선다.
🔴 판정(`judge`)은 껍데기(`main`)와 떼어 둔다 — 걸기 전에 지난 세션의 명령에 돌려
   거짓 막힘을 잴 수 있어야 한다([체계 §5.5.4]<!--r179541641369--> «훅부터 걸지 않는다»).
🔴 막지 않을 때는 아무것도 내지 않는다 · 판정 중 예외가 나면 막지 않는다 ·
   막기로 정한 뒤 알리는 길에서 예외가 나면 막는다(Q-493).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

SHELL_TOOLS = frozenset({"Bash", "PowerShell"})

# 감싸개는 셋뿐이다 — [SDD_RM §3.16]<!--r883654895328--> «감싸개» (닫힌 목록)
ASSIGN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
CONDA_VALUE_OPTS = frozenset({"-n", "--name", "-p", "--prefix", "--cwd"})

PY_NAME = re.compile(r"^(python(\d+(\.\d+)*)?|py)$")
PY_VALUE_OPTS = frozenset({"-W", "-X"})
PY_PASS_LONG = frozenset({"--version", "--help", "--help-all", "--help-env", "--help-xoptions"})

HEREDOC = re.compile(r"<<(-?)\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\2")
PS_HERE_OPEN = re.compile(r"@(['\"])\s*$")

# 알림 문장은 표시 언어 사전에서 이름으로 꺼낸다([DD-RM-89]<!--r100471352443-->) — 막는 까닭 · 막았다는 알림 · 실패 한 줄.
# 🔴 사전은 «말할 때만» 읽는다 — 이 hook 은 셸 명령마다 돈다. 지나가는 명령은 사전도 설정도 읽지 않는다.
_payload: dict = {}            # `_main` 이 받은 payload — 표시 언어를 고를 project 루트를 준다
_bound = False


def _m(name: str, /, **values: object) -> str:
    """알림 문장 — 처음 부를 때 그 project 루트로 표시 언어를 고른다. 못 꺼내면 이름 자체."""
    global _bound
    try:
        here = Path(__file__).resolve().parent
        if str(here.parent / "scripts") not in sys.path:
            sys.path.insert(0, str(here.parent / "scripts"))
        import display_language as DL  # noqa: PLC0415 — 말할 때만 읽는다
        if not _bound:
            _bound = True
            root = ""
            try:
                sys.path.insert(0, str(here))
                import harness  # noqa: PLC0415
                root = harness.project_root(_payload)
            except Exception:                      # noqa: BLE001 — harness 를 못 읽어도 막는 말은 낸다
                root = ""
            DL.bind(Path(root) if root else Path.cwd())
        return DL.t(name, **values)
    except Exception:                              # noqa: BLE001 — 사전을 못 읽어도 hook 은 멈추지 않는다
        return name


# ── 1. heredoc · here-string 본문을 뺀다 ─────────────────────────────

def strip_bodies(cmd: str) -> str:
    """본문 줄을 지운다 — 그것을 받는 명령 줄은 남긴다.

    bash heredoc: `<<WORD` · `<<'WORD'` · `<<-WORD` 다음 줄부터 WORD 줄까지.
    PowerShell here-string: 줄 끝 `@'`/`@"` 부터 줄 머리 `'@`/`"@` 까지 — 낱말 하나(`HERESTRING`)로 바꾼다.
    """
    lines = cmd.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = PS_HERE_OPEN.search(line)
        if m:
            close = m.group(1) + "@"
            j = i + 1
            while j < len(lines) and not lines[j].lstrip().startswith(close):
                j += 1
            rest = lines[j].lstrip()[len(close):] if j < len(lines) else ""
            out.append(line[:m.start()] + "HERESTRING" + rest)
            i = j + 1
            continue
        out.append(line)
        # `<<<` 는 heredoc 이 아니다 — 지운 뒤 찾는다
        delims = [(dash, word) for dash, _, word in HEREDOC.findall(line.replace("<<<", "\0\0\0"))]
        i += 1
        for dash, word in delims:
            while i < len(lines):
                body = lines[i].lstrip("\t") if dash else lines[i]
                i += 1
                if body.rstrip("\r") == word:
                    break
    return "\n".join(out)


# ── 2. 토큰 ─────────────────────────────────────────────────────────
#   ("w", 낱말) · ("op", 구분자) · ("r", 리다이렉션)

SEPARATORS = ("&&", "||", ";", "|", "&", "\n")
REDIR = re.compile(r"(\d*|&)(<<<|<<-|<<|<>|>>|>&|<&|>\||<|>)(\d+|-)?")


def _dq_end(text: str, j: int) -> int:
    """큰따옴표 문자열의 닫는 자리 — 안의 `$( … )` 는 짝을 맞춰 건너뛴다.

    `"… $(git -C "$A" …) …"` 처럼 안쪽에 큰따옴표가 다시 나온다(2026-11-12 실측 놓침 1건).
    """
    n = len(text)
    while j < n:
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if text.startswith("$(", j):
            j = _subst_end(text, j + 2)
            continue
        if c == '"':
            return j
        j += 1
    return n


def _subst_end(text: str, j: int) -> int:
    """`$(` 다음 자리에서 짝이 맞는 `)` 의 다음 자리."""
    n, depth = len(text), 1
    while j < n:
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if c == "'":
            k = text.find("'", j + 1)
            j = n if k < 0 else k + 1
            continue
        if c == '"':
            j = _dq_end(text, j + 1) + 1
            continue
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    return n


def tokenize(text: str) -> list[tuple[str, str]]:
    toks: list[tuple[str, str]] = []
    buf: list[str] = []
    started = False
    i, n = 0, len(text)

    def flush() -> None:
        nonlocal buf, started
        if started:
            toks.append(("w", "".join(buf)))
        buf, started = [], False

    while i < n:
        c = text[i]
        if c == "\\" and i + 1 < n and text[i + 1] == "\n":       # 줄 이음
            i += 2
            continue
        # 따옴표 밖 `\'` · `\"` · `\ ` 은 낱자다 — 따옴표를 열지 않는다(2026-11-12 실측 놓침 1건).
        # 그 밖의 `\` 는 그대로 둔다 — 윈도 경로(`C:\…\python.exe`)를 지키려는 것이다.
        if c == "\\" and i + 1 < n and text[i + 1] in "'\" \t":
            buf.append(text[i + 1])
            started = True
            i += 2
            continue
        if c in "'\"":
            if c == "'":
                j = text.find("'", i + 1)
                j = n if j < 0 else j
            else:
                j = _dq_end(text, i + 1)
            buf.append(text[i + 1:j])
            started = True
            i = j + 1
            continue
        if c == "#" and not started:                               # 주석
            while i < n and text[i] != "\n":
                i += 1
            continue
        if c in " \t\r":
            flush()
            i += 1
            continue
        m = REDIR.match(text, i)
        if m and (not started or (buf and "".join(buf).isdigit())) and m.group(2):
            if started and "".join(buf).isdigit():
                buf, started = [], False
            flush()
            toks.append(("r", m.group(0)))
            i = m.end()
            continue
        sep = next((s for s in SEPARATORS if text.startswith(s, i)), None)
        if sep:
            flush()
            toks.append(("op", sep))
            i += len(sep)
            continue
        buf.append(c)
        started = True
        i += 1
    flush()
    return toks


def segments(cmd: str) -> list[list[str]]:
    """구분자로 나눈 조각마다 «리다이렉션과 그 대상» 을 뺀 낱말 목록."""
    out: list[list[str]] = []
    cur: list[str] = []
    skip_target = False
    for kind, val in tokenize(strip_bodies(cmd)):
        if kind == "op":
            if cur:
                out.append(cur)
            cur, skip_target = [], False
            continue
        if kind == "r":
            # `2>&1` · `>&2` 처럼 대상이 붙은 꼴은 다음 낱말을 먹지 않는다
            skip_target = not re.search(r"[&<>](\d+|-)$", val) or val.endswith(("<<<", "<<", "<", ">", ">>"))
            continue
        if skip_target:
            skip_target = False
            continue
        cur.append(val)
    if cur:
        out.append(cur)
    return out


# ── 3. 판정 ─────────────────────────────────────────────────────────

def _is_python(word: str) -> bool:
    # 대입 낱말(`$py='…\python.exe'` · `PY=…/python`)은 명령이 아니다 — 2026-11-12 실측 거짓 막힘 3건
    if "=" in word:
        return False
    base = re.split(r"[\\/]", word)[-1].lower()
    if base.endswith(".exe"):
        base = base[:-4]
    return bool(PY_NAME.match(base))


def _command_index(words: list[str]) -> int:
    """감싸개를 지나 «명령 자리» 의 번호 — 감싸개는 셋뿐이다."""
    i = 0
    while i < len(words):
        w = words[i]
        if ASSIGN.match(w):
            i += 1
            continue
        if w == "env":
            i += 1
            while i < len(words) and (ASSIGN.match(words[i]) or words[i].startswith("-")):
                i += 1
            continue
        if w == "conda" and i + 1 < len(words) and words[i + 1] == "run":
            i += 2
            while i < len(words) and words[i].startswith("-"):
                i += 2 if words[i] in CONDA_VALUE_OPTS else 1
            continue
        return i
    return i


def _script_slot(name: str, args: list[str]) -> str | None:
    """`None` = 지나간다. 문자열 = 막는 까닭."""
    launcher = re.split(r"[\\/]", name)[-1].lower().removesuffix(".exe") == "py"
    i = 0
    while i < len(args):
        a = args[i]
        if a == "-":
            return _m("H12.why_stdin_dash", name=name)
        if a == "--":
            i += 1
            break
        if a.startswith("--"):
            if a in PY_PASS_LONG or (launcher and a in ("--list", "--list-paths")):
                return None
            i += 1
            continue
        if a.startswith("-") and len(a) > 1:
            if launcher and (re.match(r"^-\d", a) or a.startswith("-V:")):
                i += 1
                continue
            flags = a[1:]
            for k, f in enumerate(flags):
                if f in "cm":
                    return None
                if f in "Vh?":
                    return None
                if f in "WX":
                    if k == len(flags) - 1:
                        i += 1                     # 값이 다음 낱말이다
                    break
            i += 1
            continue
        return None                                # 스크립트 파일
    if i < len(args):
        return None if args[i] != "-" else _m("H12.why_stdin_dash", name=name)
    return _m("H12.why_stdin_empty", name=name)


def judge(cmd: str) -> str | None:
    """명령 문자열 → 막는 까닭(`None` 이면 지나간다). 셸 상태도 파일도 읽지 않는다."""
    for words in segments(cmd):
        k = _command_index(words)
        if k < len(words) and _is_python(words[k]):
            why = _script_slot(words[k], words[k + 1:])
            if why:
                return why
    return None


# ── 4. 껍데기 ───────────────────────────────────────────────────────

def main() -> int:
    """최상위 예외를 받는 껍데기 — 스스로 죽을 때는 `exit 0` 으로 빠진다 (Q-480 `B09` · [DD-RM-01]<!--r711883871262-->).

    🔴 종전에는 판정 «뒤» 의 harness 부르기가 `try` 밖이라 거기서 난 예외가 traceback 과
       0 아닌 종료 코드로 끝났다 — 판정기의 결함이 셸을 막는다. 까닭은 stderr 한 줄로 남긴다.
    🔴 «막는다» 로 정한 뒤의 예외는 여기까지 오지 않는다 — `_main` 이 받아 막는다 (Q-493 · 2026-11-19).
    """
    try:
        return _main()
    except Exception as e:                         # noqa: BLE001
        print(_m("H12.hook_failed", error=e), file=sys.stderr)
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            import harness  # noqa: E402
            harness.silent()                       # Codex · Antigravity 는 «조용함» 도 JSON 이다
        except Exception:                          # noqa: BLE001
            pass
        return 0


def _main() -> int:
    global _payload
    try:
        payload = json.loads(sys.stdin.read() or "{}")
        _payload = payload if isinstance(payload, dict) else {}
        if payload.get("tool_name") not in SHELL_TOOLS:
            return 0
        cmd = (payload.get("tool_input") or {}).get("command") or ""
        why = judge(str(cmd))
    except Exception:                              # 🔴 판정기의 결함이 셸을 막지 않는다
        return 0
    if not why:
        return 0
    text = _m("H12.blocked", why=why)
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import harness  # noqa: E402  막기의 꼴은 harness 마다 다르다([SDD_RM §18]<!--r522656490288-->)
        return harness.feedback(text, block=True, payload=payload)
    except Exception as e:                         # noqa: BLE001
        # 🔴 막기로 정한 «뒤» 의 예외는 막는다 (Q-493 · 사람 «다) 갈래별» · 2026-11-19) —
        #    지나가면 이미 막기로 정한 명령이 표준 입력을 기다리며 셸을 멈춘다.
        #    harness 없이 Claude 의 막는 꼴(stderr + `2`)로 낸다 — 이 hook 은 Claude 에만 걸려 있다.
        print(_m("H12.block_failed", text=text, error=e), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
