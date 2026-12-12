#!/usr/bin/env python
"""표면 검사기 — 바뀐 문장을 외부 검토자에게 묻고 답을 대조한다.

설계: [SDD_RM §1]<!--r199595199472-->(범주 `D`) · [SDD_RM §3.11]<!--r286005509756--> · [SDD_RM §3.11.1]<!--r507957193423--> — `documents/SDD/020_SDD_rule_monitoring/`
판정 기록: `Decisions/0021_surface_check_by_external_model.md`

흐름
    바뀐 줄 → 층·절 좌표 → 항목 고르기 → 프롬프트 → 외부 호출 → 대조 → 보고

🔴 «자리» 가 둘이다 — 검사 «대상» 은 `--root` 이고 판정 «규칙» 은 엔진 위치다.
   섞으면 `skills/` 가 없는 저장소에서 죽는다(`md_to_video` 예정 `Q-20` · Phase 20).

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
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_docs import head_table_span, strip_tags    # noqa: E402
from doc_scope import is_secret                        # noqa: E402
from gen_surface_prompt import (                       # noqa: E402
    build as build_prompt, rules_root, skill_file,
)
from surface_candidates import candidates, live_lines  # noqa: E402
import display_language as DL                          # noqa: E402 — 화면 문장은 사전에서 꺼낸다(DD-RM-89)

STATE = "documents/.surface_state.json"
# 🔴 전수 fan-out 에서 자식이 «물었다» 를 부모에게 알리는 표지 (2026-09-10).
#    rc 로는 갈리지 않는다 — 건너뜀도 0 을 낸다.
STATE_MARK = "[표면:물었다]"
# 🔴 hook 이 여러 문서를 «한 번에» 넘긴 회차의 문서 경계 표지 (W18 · [DD-RM-17]<!--r286005509756-->) —
#    문서마다 «남이 고쳤나» · 재진입 · 실패를 따로 가르려면 출력을 문서별로 나눠야 한다. 사람에게 내지 않는다.
DOC_MARK = "[표면:문서끝]"
# 🔴 다른 도구 · hook 이 다시 읽는 줄의 언어와 무관한 표지 ([DD-RM-89]<!--r100471352443--> «다시 찾는 표지» · 2026-11-20).
#    문장은 표시 언어를 따라 바뀐다 — 회차 줄은 계측(`measure/count_c2_target`)과 hook `H10` 의 «지적 N» 이,
#    건너뛴 줄은 hook `H10` 의 거르기가 읽는다. 값(문서 · 물음 수 · 지적 수)도 표지가 싣는다. 바꾸면 읽는 쪽을 함께 고친다.
ROUND_TAG = "[check_surface:round doc={doc} asked={asked} findings={found}]"
# 🔴 옛 줄 칸은 «있을 때만» 지적 칸 뒤에 붙인다 (`Q-578` · [DD-RM-18]<!--r507957193423-->) —
#    지적 칸은 옛 줄을 뺀 수다. 0 이면 붙이지 않아 옛 꼴을 읽는 쪽(측정 · 시험)이 그대로 읽는다.
OLD_FIELD = " old={old}]"
SKIP_TAG = "[check_surface:skip]"
# 🔴 검토자 제한의 기본값 (W18 · 2026-11-14) — 끝난 검토의 최대가 순차 260초 · 동시 4 에서 277초였다.
#    hook 의 문서별 제한은 이것에 30초를 더한 값이다(hook 쪽 `DOC_SLACK`).
REVIEW_TIMEOUT = 360
# 🔴 받는 층은 «표면 검토 대상» 넷이다 — `MRS` 는 체계 v8.264(2026-10-28)에 더했다.
#    시험 문서는 받지 않는다 — «어떻게 재나» 가 본업이라 하위층 혼입 물음이 오탐을 낸다([SR-43]).
LAYER_DIR = {"MRS": "MRS", "OCD": "OCD", "SyRS": "SyRS", "SDD": "SDD"}

# 🔴 층은 «경로» 가 정하고 `type` 은 «제외» 를 정한다 ([SDD_RM §3.11.1]<!--r507957193423-->).
#    같은 폴더에 사슬이 아닌 것이 온다 — 변경이력·용어집·지도가 그렇다.
#    변경이력의 날짜는 «그때의 사실» 이라 시점 서술이 아니다.
EXCLUDE_TYPE = frozenset({
    "changelog", "changelog_index", "changelog_entry",
    "glossary", "moc", "template", "stub", "decision", "analysis",
})
TYPE_LINE = re.compile(r"^type:\s*(\S+)", re.M)
THIS_FILE = re.compile(r"^\|\s*\**이 파일\**\s*\|(.+?)\|\s*$")
# 좌표 꼴 — `<낱말> §…` 로 시작하는 값만 좌표다. 첫 « — » 뒤는 설명이라 버린다 (`Q-307`).
COORD = re.compile(r"^(\S+ §\S.*?)(?:\s+—\s.*)?$")


# ── 층·문서 판정 ([SDD_RM §3.11.1]<!--r507957193423-->) ─────────────────────────────────
def doc_type(root: Path, rel: str) -> str:
    p = root / rel
    if not p.exists():
        return ""
    head = "".join(p.read_text(encoding="utf-8", errors="replace").splitlines(True)[:8])
    m = TYPE_LINE.search(head)
    return m.group(1) if m else ""


def resolve_layer(rel: str, root: Path | None = None) -> str | None:
    """층은 «경로» 가 정하고 `type` 이 «제외» 를 정한다 ([SDD_RM §3.11.1]<!--r507957193423-->)."""
    parts = Path(rel).as_posix().split("/")
    if len(parts) < 2 or parts[0] != "documents":
        return None
    # 🔴 비밀 등급 폴더는 층이 없다 — 이 도구는 글을 밖 모델에 보낸다([SDD_RM §23]<!--r988001389307-->).
    #    지금은 층 표가 `secret` 을 안 받아 저절로 막히나, 표가 바뀌어도 막히게 먼저 거른다.
    if is_secret("/".join(parts[1:])):
        return None
    layer = next((k for k, v in LAYER_DIR.items() if parts[1] == v), None)
    if layer is None:
        return None
    if root is not None and doc_type(root, rel) in EXCLUDE_TYPE:
        return None                # 사슬 폴더 안이지만 사슬 문서가 아니다
    return layer


def head_rows(p: Path) -> list[str]:
    """머리글 표의 줄 — «크기» 가 아니라 «구역» 으로 끊는다 (예정 `Q-225`).

    🔴 종전에는 첫 30줄이었다 — frontmatter 가 자라면 그 표가 창 밖으로 밀려
       판정이 **조용히 사라진다.** 못 찾을 때만 그 창으로 떨어진다.
    """
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    span = head_table_span(lines)
    rng = range(*span) if span else range(min(len(lines), 30))
    return [lines[i] for i in rng]


def section_coord(root: Path, rel: str) -> str | None:
    """머리글 `이 파일` 행이 말하는 절 좌표 — `SDD §2` 꼴.

    🔴 값의 «꼴» 을 본다 (`Q-307` · 2026-10-15 · [DD-RM-18]<!--r507957193423-->).
       `<낱말> §` 로 시작할 때만 좌표이고, 첫 « — » 뒤는 설명이라 버린다.
       종전에는 값을 그대로 써서 진입점의 설명문과 조각 열하나의 꼬리 설명이
       화면 요약 줄과 프롬프트 「바뀐 자리」 머리의 좌표 자리에 실렸다.
    🔴 앞 말을 층 이름으로 좁히지 않는다 — 규격 예시가 `동기화 §1` 이다.
    """
    p = root / rel
    if not p.exists():
        return None
    for line in head_rows(p):
        m = THIS_FILE.match(line.strip())
        if m:
            value = re.sub(r"[`*]", "", strip_tags(m.group(1))).strip()
            c = COORD.match(value)
            return c.group(1) if c else None
    return None


# ── 증분 ([SDD_RM §3.11]<!--r286005509756-->) ───────────────────────────────────────────
def _norm(line: str) -> str:
    """숨은 번호를 지운 «내용» — 닻만 심긴 줄을 다시 묻지 않는다."""
    return strip_tags(line).strip()


def _key(line: str) -> str:
    return hashlib.sha1(_norm(line).encode("utf-8")).hexdigest()[:12]


def item_digest(rules: Path, layer: str) -> str:
    """물어볼 «항목 집합» 의 지문.

    🔴 이것이 바뀌면 그 문서는 «전부 새것» 이다 — 규칙이 늘었는데
       문서가 안 바뀌었다고 안 물으면, 기존 문서 전부가 그 항목으로 미검토가 된다.
       사람이 기억할 일로 두지 않는다.
    🔴 인자는 «규칙» 자리다 — 검사 «대상» 저장소가 아니다(Phase 20 · 2026-09-01).
    """
    from gen_surface_prompt import layer_items
    items = layer_items(rules, layer)
    raw = "|".join(f"{i}:{s}:{t}" for i, s, t in sorted(items))
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:12]


class StateReadError(Exception):
    """상태 파일이 있는데 읽지 못했다 — «빈 상태» 가 아니다 (W18 · [DD-RM-17]<!--r286005509756-->)."""


def load_state(root: Path) -> dict:
    """증분 상태. 파일이 «없으면» 빈 상태 · 있는데 못 읽으면 `StateReadError`.

    🔴 깨진 것을 빈 상태로 받지 «않는다» (W18 · 2026-11-14) — 그 위에 쓰면 기록 전체가 사라진다.
       쓰는 중인 파일을 남이 읽으면 깨진 상태가 된다. 종전에는 빈 dict 를 돌려주었다.
    """
    p = root / STATE
    if not p.exists():
        return {}
    # 🔴 Windows 는 남이 바꿔치기하는 순간의 파일을 `PermissionError` 로 막는다 — 잠깐 다시 연다(Q-456).
    #    깨진 내용 · 다른 꼴은 다시 해 보지 않는다 — 그것은 «읽기 실패» 그대로다.
    for tries_left in range(STATE_RETRY_TRIES - 1, -1, -1):
        try:
            text = p.read_text(encoding="utf-8")
            break
        except PermissionError as e:
            if not tries_left:
                raise StateReadError(f"상태를 읽지 못했다 — {type(e).__name__}") from e
            time.sleep(STATE_RETRY_GAP)
        except (UnicodeDecodeError, OSError) as e:
            raise StateReadError(f"상태를 읽지 못했다 — {type(e).__name__}") from e
    try:
        got = json.loads(text)
    except json.JSONDecodeError as e:
        raise StateReadError(f"상태를 읽지 못했다 — {type(e).__name__}") from e
    if not isinstance(got, dict):
        raise StateReadError("상태를 읽지 못했다 — 꼴이 다르다")
    return got


def save_state(root: Path, state: dict) -> None:
    """🔴 임시 파일에 다 쓴 뒤 «바꿔치기» 한다 (W18) — 반쯤 쓴 파일을 남이 읽지 않게.

    🔴 Windows 는 남이 상태 파일을 열고 있으면 바꿔치기를 `PermissionError` 로 막는다 —
       잠깐 다시 해 보고, 끝내 안 되면 임시 파일을 지운 뒤 예외를 그대로 올린다(Q-456).
    """
    target = root / STATE
    tmp = target.with_name(f"{target.name}.{os.getpid()}.tmp")
    tmp.write_bytes(
        (json.dumps(state, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
        .encode("utf-8"))
    for tries_left in range(STATE_RETRY_TRIES - 1, -1, -1):
        try:
            os.replace(tmp, target)
            return
        except PermissionError:
            if not tries_left:
                try:
                    tmp.unlink()
                except OSError:
                    pass
                raise
            time.sleep(STATE_RETRY_GAP)


STATE_LOCK_WAIT = 15        # 잠금을 기다리는 최대 초 — 넘으면 쓰기를 건너뛰고 남긴다
STATE_LOCK_STALE = 120      # 이보다 오래된 잠금은 끊긴 회차가 남긴 것으로 본다
STATE_RETRY_GAP = 0.02      # 잠금 · 바꿔치기 · 읽기를 다시 해 보는 간격(초)
STATE_RETRY_TRIES = 25      # 바꿔치기 · 읽기를 해 보는 횟수 — 간격과 곱해 0.5초 남짓


def _state_lock(root: Path) -> Path:
    return GUARD_DIR / "state" / f"{_root_key(root)}.lock"


def update_state(root: Path, marks: list) -> str | None:
    """«잠금 아래에서 다시 읽어 합쳐» 쓴다 (W18 · [DD-RM-17]<!--r286005509756-->) — 실패하면 까닭을, 아니면 `None`.

    `marks` 는 `(rel, digest, flagged)` 의 목록이다.
    🔴 두 회차가 겹치면 각자 처음 읽은 상태를 되써 앞 회차의 행을 지운다 —
       2026-11-14 에 두 프로세스가 200번씩 겨루자 400행 중 7행만 남았다.
    🔴 잠금은 «없을 때만 만드는» 파일 하나다 — OS 의 파일 잠금은 Windows/POSIX 가 갈린다.
       저장소 밖(`GUARD_DIR`)에 둔다 — 작업 트리에 흔적을 남기지 않는다.
    """
    if not marks:
        return None
    lock = _state_lock(root)
    try:
        lock.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    deadline = time.time() + STATE_LOCK_WAIT
    fd = None
    while fd is None:
        try:
            fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except (FileExistsError, PermissionError):
            # 🔴 `PermissionError` 도 «잡혀 있다» 다 — Windows 에서 남이 막 지운 잠금은 잠깐
            #    «지우는 중» 으로 남아 같은 이름을 만들면 이것이 난다. 마감까지 기다린다(Q-456).
            try:
                if time.time() - lock.stat().st_mtime > STATE_LOCK_STALE:
                    lock.unlink()
                    continue
            except OSError:
                pass
            if time.time() > deadline:
                return "상태 잠금을 잡지 못했다"
            time.sleep(STATE_RETRY_GAP)
        except OSError as e:
            return f"상태 잠금을 만들지 못했다 — {type(e).__name__}"
    try:
        os.close(fd)
        try:
            state = load_state(root)
        except StateReadError as e:
            return str(e)
        for rel, digest, flagged in marks:
            mark_seen(root, rel, state, digest, flagged)
        try:
            save_state(root, state)
        except OSError as e:
            # 🔴 예외를 올리지 않는다 — «쓰기를 건너뛰고 그 사실을 남긴다»([DD-RM-17]<!--r286005509756--> · Q-456).
            return f"상태를 바꿔치지 못했다 — {type(e).__name__}"
        return None
    finally:
        try:
            lock.unlink()
        except OSError:
            pass


def _entry(state: dict, rel: str) -> dict:
    """옛 형태(줄 목록)도 받는다 — 그때는 지문이 없으니 전부 새것이 된다."""
    v = state.get(rel)
    if isinstance(v, list):
        return {"digest": "", "lines": v}
    return v or {"digest": "", "lines": []}


def new_lines(root: Path, rel: str, state: dict, digest: str = "") -> list[tuple[int, str]]:
    """지난번에 안 본 «내용» 줄만. 빈 줄은 세지 않는다.

    🔴 항목 집합이 바뀌었으면 «전부» 새것이다 — 같은 줄도 다른 물음을 아직 안 받았다.
    """
    text = (root / rel).read_text(encoding="utf-8", errors="replace")
    e = _entry(state, rel)
    seen = set() if (digest and e["digest"] != digest) else set(e["lines"])
    return [(n, l) for n, l in live_lines(text) if _norm(l) and _key(l) not in seen]


def mark_seen(root: Path, rel: str, state: dict, digest: str = "",
              flagged: set[str] | None = None) -> None:
    text = (root / rel).read_text(encoding="utf-8", errors="replace")
    left = still_flagged(text, _entry(state, rel), digest) | (flagged or set())
    state[rel] = {"digest": digest,
                  "lines": sorted({_key(l) for _, l in live_lines(text) if _norm(l)})}
    # 🔴 없으면 키를 안 둔다 — 옛 꼴 그대로라 되돌릴 길을 막지 않는다 (`Q-369`).
    if left:
        state[rel]["flagged"] = sorted(left)


def _same_questions(e: dict, digest: str) -> bool:
    return not digest or e["digest"] == digest


def still_flagged(text: str, e: dict, digest: str = "") -> set[str]:
    """앞서 지적한 줄 가운데 지금도 그대로인 줄의 키 — 물음 집합이 바뀌었으면 없다.

    🔴 다시 묻지 않고 «세어 적는다» (`Q-369` · 2026-11-07) — 다시 실으면 근거 상한 안에서
       방금 고친 줄을 밀어낸다. 안 적으면 판단해 둔 줄과 잊은 줄이 안 갈린다.
    """
    if not _same_questions(e, digest):
        return set()
    return set(e.get("flagged", [])) & {_key(l) for _, l in live_lines(text) if _norm(l)}


def answer_flagged(text: str, answer: str) -> set[str]:
    """이번 답이 `Yes` 로 적은 근거 줄의 키 — 없는 줄 · 물을 수 없는 줄은 뺀다."""
    lines = dict(live_lines(text))
    out = set()
    for m in BLOCK.finditer(answer):
        if m.group(2) != "Yes":
            continue
        for n in re.findall(r"L(\d+)", m.group(3)):
            line = lines.get(int(n), "")
            if _norm(line):
                out.add(_key(line))
    return out


def deleted_count(text: str, e: dict, digest: str = "") -> int:
    """찍어 둔 줄 가운데 지금 없는 줄의 수 — git 없이 센다. 옮긴 줄은 그대로라 안 센다."""
    if not _same_questions(e, digest):
        return 0
    return len(set(e["lines"]) - {_key(l) for _, l in live_lines(text) if _norm(l)})


def left_note(text: str, e: dict, digest: str, deleted: bool = False) -> str:
    """회차 줄 · «건너뛴다» 줄 끝에 붙일 말 (`Q-369` · 2026-11-07).

    🔴 따로 찍지 않는다 — `hook H10` 은 «건너뛴다» 가 든 줄만 거르고 그 밖의 줄은 Stop 을 막는다.
       따로 찍으면 파일이 미커밋인 동안 사람 턴마다 턴이 하나씩 는다.
    """
    parts = []
    left = len(still_flagged(text, e, digest))
    if left:
        parts.append(DL.t("check_surface.left_lines", lines=left))
    gone = deleted_count(text, e, digest) if deleted else 0
    if gone:
        parts.append(DL.t("check_surface.deleted_lines", lines=gone))
    return "".join(f" · {p}" for p in parts)


def edited_lines(root: Path, rel: str) -> set[int]:
    """이번 편집이 더한 줄 — `git diff -U0 HEAD` 의 새 쪽. git 이 답하지 못하면 빈 집합."""
    try:
        r = subprocess.run(["git", "-C", str(root), "diff", "--no-color", "--no-ext-diff",
                            "-U0", "HEAD", "--", rel],
                           capture_output=True, text=True, timeout=20,
                           encoding="utf-8", errors="replace")
    except (OSError, subprocess.TimeoutExpired):
        return set()
    if r.returncode != 0:
        return set()
    out: set[int] = set()
    for m in HUNK.finditer(r.stdout or ""):
        start, count = int(m.group(1)), int(m.group(2) or 1)
        out.update(range(start, start + count))
    return out


# ── 대조 ([SDD_RM §3.11.1]<!--r507957193423--> · [ADR-0021 §2.1]<!--r825763168345-->) ─────────────────────────
BLOCK = re.compile(r"ITEM\s+(\S+)\s+JUDGE\s+(\S+)\s+LINES\s+([^\n]*)", re.S)
HUNK = re.compile(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", re.M)
SPOT_MAX = 100         # 「바뀐 자리」 상한 — 값의 정본은 여기다 (`Q-369` · 2026-11-07)


def verify(root: Path, doc_rel: str, layer: str, asked: list[str], answer: str) -> list[tuple]:
    """(항목, 등급, 말) — 등급은 `오류` · `표시` · `통과`."""
    text = (root / doc_rel).read_text(encoding="utf-8", errors="replace")
    lines = live_lines(text)
    # 🔴 «범위» 가 아니라 «집합» 으로 잰다 (2026-08-26).
    #    종전에는 `lo <= n <= hi` 였는데 `live_lines` 가 **빈 줄도 담아**
    #    빈 줄 좌표가 그대로 통과했다(실측 1건 · `010_categories.md` L76).
    #    빈 줄은 근거가 될 수 없다 — 「그 문서에 있나」의 답이 «있다» 가 되면 안 된다.
    #    🔴 `_norm` 을 재사용한다 — 「물을 수 있는 줄」의 정의가 이미 그것이고(아래 `fresh`),
    #       사본을 두면 «묻는 줄» 과 «받는 줄» 이 갈린다.
    askable = {n for n, l in lines if _norm(l)}
    # 🔴 «없는 줄» 과 «물을 수 없는 줄» 을 갈라 적는다 — 둘 다 버리지만 뜻이 다르다.
    #    앞엣것은 지어내기이고, 뒤엣것은 «검토자가 엉뚱한 자리를 봤다» 는 신호다.
    #    실측(2026-08-26): 집합 판정은 범위 판정보다 **34% 좁다**(7,313 → 4,824).
    #    그 몫은 빈 줄·코드 펜스·변경이력이며 전부 이 장치가 «묻지 않은» 자리다.
    exists = set(range(1, len(text.splitlines()) + 1))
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
        gone = [n for n in nums if n not in exists]
        if gone:
            out.append((item, "오류", f"그 문서에 없는 줄 {gone}")); continue
        dead = [n for n in nums if n not in askable]
        if dead:
            out.append((item, "오류",
                        f"물을 수 있는 줄이 아니다 {dead} — 빈 줄·코드 펜스·변경이력")); continue
        if item in cand:
            off = [n for n in nums if n not in cand[item]]
            if off:
                # 🔴 기각이 아니다 — 정규식이 못 본 것을 보게 하려고 부른 것이다.
                out.append((item, "표시", f"후보 밖 {off} — 정규식이 못 본 자리일 수 있다"))
                continue
        out.append((item, "통과", judge))
    return out


# ── 화면 라벨 — «내부 등급» 을 그대로 내보내지 않는다 (2026-08-28 · 335차) ──────
#   🔴 화면에 찍히는 것은 «전부» 지적이다. `run_one` 이 `bad + yes` 만 찍고,
#      `yes` 는 정의상 `등급 == "통과"` 라 **화면의 `[통과]` 는 언제나 거짓**이었다.
#      실측: 찍힌 162건 중 **87건(54%)** 이 그 꼴이다.
#   🔴 «내부 등급은 안 바꾼다» — 로그가 재측정 자료다(332·333차가 거기서 나왔다).
#      바꾸는 것은 «보이는 낱말» 뿐이고, 두 축이 다르므로 라벨도 달라야 한다.
SCREEN_LABEL = {
    "통과": "위반",           # 답변 형식은 타당하고 «문서에» 위반이 있다
    "표시": "위반·후보밖",     # 위반인데 좌표가 정규식 후보 밖이다
    "오류": "오류",           # 답변 자체가 규격 밖이다 — 검토자 쪽 문제
}


SCREEN_LABEL_NAME = {"위반": "check_surface.label_violation", "위반·후보밖": "check_surface.label_off_candidate",
                     "오류": "check_surface.label_error"}


def screen_label(grade: str) -> str:
    """내부 등급 → 화면 낱말. 모르는 값은 그대로 보인다(숨기지 않는다)."""
    label = SCREEN_LABEL.get(grade, grade)
    name = SCREEN_LABEL_NAME.get(label)
    return DL.t(name) if name else label

# ── 접어 보이기 — 판정은 «줄», 화면은 «절» (2026-08-28 · 334차) ──────────
#   🔴 판정을 바꾸지 «않는다». 332차 실측: 같은 답을 절로 접어 읽으면
#      교차율이 52% → 70% 로 오른다. 333차가 «검토자를 절로 답하게» 하는 대안을
#      재고 기각했다 — 교차율은 더 오르나 거짓이 배가 된다([ADR-0021 §5]<!--r825763168345-->).
#   🔴 로그는 «줄» 그대로다 — 원자료를 버리면 다시 못 잰다. 절은 언제든 계산된다.
SEC_HEAD = re.compile(r"^#{2,4}\s+§?(\d+(?:\.\d+)*)")
FOLD_MAX = 3          # 한 줄이 길어지면 안 읽힌다


def section_map(text: str) -> dict:
    """줄 → 그 줄이 속한 절 번호. 절 «밖»(머리글·표지)은 `0` 이다."""
    out, cur = {}, "0"
    for i, line in enumerate(text.splitlines(), 1):
        m = SEC_HEAD.match(line)
        if m:
            cur = m.group(1)
        out[i] = cur
    return out


def _seckey(s: str) -> list:
    return [int(x) for x in s.split(".") if x.isdigit()]


def fold_sections(answer: str, item: str, smap: dict) -> str:
    """그 항목이 댄 줄을 «절» 로 접는다. 없으면 빈 문자열이다.

    🔴 화면에 좌표가 «없던» 갈래를 살리는 것이 이 함수의 몫이다 —
       실측(2026-08-28): 지적 162건 중 87건(54%)이 `통과 + Yes` 라
       `[통과] C1 — Yes` 로만 떠 **어디인지 알 수 없었다.**
    """
    for m in BLOCK.finditer(answer):
        if m.group(1) != item:
            continue
        nums = [int(x) for x in re.findall(r"L(\d+)", m.group(3))]
        secs = sorted({smap.get(n, "0") for n in nums}, key=_seckey)
        if not secs:
            return ""
        head = "·".join("§" + s for s in secs[:FOLD_MAX])
        return head + ("…" if len(secs) > FOLD_MAX else "")
    return ""

# ── 지적 회차의 기록 (2026-08-26 · 두 층으로 2026-08-27) ──────────
LOG_MAX = 200          # 회전 상한(답 · 실패 행) — 한 회차가 여러 줄이라 answer 쪽보다 작게 잡는다
LOG_SKIPPED_MAX = 50   # 회전 상한(건너뜀 행) — 값의 정본은 여기다 (`Q-369` · 2026-11-07)
LOG_ZERO_MAX = 300     # 회전 상한(지적 0 회차 행) — 답 행을 밀지 않게 제 몫을 둔다 · 값의 정본은 여기다 (`Q-397` · 2026-11-12)


LOG_CHECK_BYTES = 512 * 1024   # 이보다 작으면 줄을 세지 않는다 — 싼 검사 먼저

SKIPPED_KEY = "skipped"        # 건너뜀 행의 키 — 실패 행의 `failure` 와 «키로» 가른다
REVIEWING_WHY = "다른 검토가 도는 중"   # 2026-11-07 전 옛 행을 글로 찾는 표지 — 옛 행은 고치지 않는다(DD-RM-93)
REASON_KEY = "reason"          # 실패 · 건너뜀 행의 까닭 이름 — 알림 사전 이름 꼴 · 다시 읽기는 이 이름으로(DD-RM-93 · Q-509 3-3)
REVIEWING_NAME = "check_surface.fail.reviewing"
BUDGET_NAME = "check_surface.fail.budget"
REENTRY_KEY = "reentry"        # 재진입 회차 표지 — hook H10 이 같은 Stop 흐름에 다시 들어와 부른 회차([DD-RM-51]<!--r518019415053--> 5)
_REENTRY = False               # `--reentry` 가 켠다 — 기록 행에만 쓴다(판정은 바꾸지 않는다)
FINDINGS_KEY = "findings"      # 회차 행의 지적 수 — 0 이면 분모만 세는 행이다([감시범주]<!--r199595199472--> 회차 층 · `Q-397`)
VIA_KEY = "via"                # 부른 길 — `hook` / `direct`. 손 검토도 회차다(`Q-397`)
VIAS = ("hook", "direct")
_VIA = "direct"                # `--via` 가 정한다 — 기록 행에만 쓴다
MODE_KEY = "mode"              # 본 줄 기억을 무시한 회차의 표지 — `--full` 이면 `full` · 평소 회차는 키가 없다([DD-RM-18]<!--r507957193423--> · Q-600)
FULL_MODE = "full"
_FULL = False                  # `--full` 이 켠다 — 넘긴 문서마다 문서 전체를 묻는다(상태는 평소처럼 쓴다)


def _row(line: str) -> dict:
    try:
        row = json.loads(line)
    except ValueError:
        return {}
    return row if isinstance(row, dict) else {}


def _is_zero_row(line: str) -> bool:
    """지적 0 회차 행인가 — 2026-11-12 전의 행에는 그 열쇠가 없다(지적 1 이상만 남겼다)."""
    return _row(line).get(FINDINGS_KEY) == 0


def _is_skipped_row(line: str) -> bool:
    """건너뜀 행인가 — 2026-11-07 전의 행은 `failure` 글로 안다(옛 행은 고치지 않는다)."""
    try:
        row = json.loads(line)
    except ValueError:
        return False
    if not isinstance(row, dict):
        return False
    return (SKIPPED_KEY in row or row.get(REASON_KEY) == REVIEWING_NAME
            or REVIEWING_WHY in str(row.get("failure", "")))


def rows_to_keep(lines: list[str]) -> list[str]:
    """회전이 남길 행 — 답 · 실패 행을 건너뜀 행보다 먼저 지킨다. 차례는 그대로다.

    🔴 건너뜀 행이 96 % 라 뒤에서 자르면 답과 실패가 회전 한 번에 사라졌다(`Q-369` ·
       2026-11-07 실측: 2026-11-05 의 실패 30 행이 하나도 안 남았다).
    🔴 지적 0 회차 행도 제 몫을 따로 갖는다(`Q-397`) — 지적 회차보다 잦을 수 있어 같은 몫이면
       되살릴 수 없는 답 원문이 분모 행에 밀려난다.
    """
    skipped = [i for i, line in enumerate(lines) if _is_skipped_row(line)]
    zero = [i for i, line in enumerate(lines) if i not in set(skipped) and _is_zero_row(line)]
    gone = set(skipped) | set(zero)
    others = [i for i in range(len(lines)) if i not in gone]
    keep = set(others[-LOG_MAX:]) | set(skipped[-LOG_SKIPPED_MAX:]) | set(zero[-LOG_ZERO_MAX:])
    return [line for i, line in enumerate(lines) if i in keep]


def rotate_log(f: Path) -> None:
    """상한을 넘으면 건너뜀 행과 오래된 행을 버린다 (Q-178 · 2026-09-01 · `check_answer` 선례).

    🔴 **경합을 «없애는» 것이 아니라 «드물게» 만든다** — 이 자리는 여전히
       읽고-고쳐-쓰기다. 다만 상한을 넘을 때만 돌아 빈도가 `1/N` 로 줄고,
       그때 잃는 것은 **건너뜀 행과 가장 오래된 행** 이라 피해가 작다.
    🔴 날짜별 파일로 나누지 «않는다» — 읽는 자리가 갈리면 「나중에 재는」 일이
       파일을 모으는 일부터 시작하게 된다.
    🔴 버릴 것이 없으면 쓰지 않는다 — 전체 쓰기는 경합의 창이다.
    """
    try:
        if f.stat().st_size < LOG_CHECK_BYTES:
            return
        lines = f.read_text(encoding="utf-8").splitlines()
        if len(lines) <= LOG_MAX:
            return
        kept = rows_to_keep(lines)
        if len(kept) == len(lines):
            return
        f.write_bytes(("\n".join(kept) + "\n").encode("utf-8"))
    except Exception:
        pass


def keep_answer(path: str | None, source: str, judged: str,
                result: list[tuple], answer: str, text: str = "",
                repo: str = "", worktree: str = "", asks: dict | None = None,
                shown: str | None = None, changed: set[int] | None = None,
                old: dict | None = None) -> None:
    """검토가 돈 회차를 남긴다 — 지적 0 은 등급만(`Q-397` · 2026-11-12) · 지적이 있으면 «두 층» (Q-143 · 2026-08-27).

    | 층 | 언제 | 무엇 |
    |---|---|---|
    | 회차 | **지적 0** | 등급만 · `findings: 0` — 분모만 센다 |
    | 요약 | **지적 1 이상**(화면에 뜬 것) | 판정 · **근거 줄 좌표** |
    | 원문 | `bad` 가 있을 때 | 검토자 답 전문 |

    🔴 왜 남기나 — 검토자는 **비결정적**이라 다시 불러도 같은 답이 안 온다.
       판정이 어긋났을 때 되짚을 근거가 원문뿐인데 종전에는 그것을 버렸다.
       2026-08-26 에 `C1` 등급이 재현되지 않았고 **원인을 못 짚었다.**
    🔴 «어긋난 회차만» 이다 — 전량은 부피가 커 아무도 안 읽는다.
    🔴 **행이 «어느 저장소» 인지 밝힌다** (`Q-173` · 2026-09-01).
       자리가 작업공간이라 저장소 둘의 회차가 한 파일에 섞이는데, `source` 는 저장소
       «상대» 경로다. 실물이 났다 — 두 저장소가 `documents/SDD/SDD_Top.md` 를 같은 경로로
       갖고 있어 `S1` 집계에서 **어느 쪽인지 못 갈랐다**.
       🔴 **옛 행은 채우지 않는다** — 추론되는 것도 있으나 그러면 「모른다」를
          「남의 것」으로 단정하게 된다(`Phase 21` · [SR-74] 와 같은 판단).
       🔴 `repo` 를 안 주면 **옛 행과 같은 모양**이다 — 되돌릴 길을 막지 않는다.
    🔴 자리는 **저장소 밖**(작업공간)이다 — 안에 두면 커밋 소음이 된다.
       `check_answer.py --log` 와 같은 자리이나 **이유가 다르다** — 저쪽은
       *"모델에 닿지 않게"* 밖에 두고, 이쪽은 닿아도 된다(재는 대상이 문서다).
    🔴 막지 않는다 — 남기지 못해도 `exit 0` 이다([SR-27]).

    🔴 **`judged` 는 «읽은 파일» 이다** — 로그만 보고 재생하면 같은 본문이 열려야 한다
       ([DD-RM-16]<!--r533248614770-->). 2026-08-26 에는 이름과 읽은 파일이 갈려
       두 세션이 각각 재현에 실패했고 일곱 갈래를 판 뒤에야 드러났다.
       `run_one` 은 깨운 파일을 그대로 읽으므로 `judged` 와 `source` 가 같다 (`Q-304`).
       🔴 2026-08-30 ~ 2026-10-15 의 행은 `judged` 가 «진입점» 행을 따라 올라간 이름표다 —
          읽은 것은 `source` 다. 옛 행은 고치지 않는다.
    🔴 **지문을 함께 남긴다** — *"같은 문서였나"* 를 mtime 으로 «추정» 하지 않는다.
    """
    if not path:
        return
    # 🔴 «세는 조건» 과 «남기는 조건» 을 맞춘다 (Q-143 · 2026-08-27).
    #    종전에는 `bad` 가 있어야 남겼는데 화면의 「지적」은 `bad + yes` 로 센다.
    #    등급이 모두 「통과」이고 답만 `Yes` 인 회차는 «화면에만 뜨고 사라졌다» —
    #    실측(2026-08-27): 회차 32 중 로그에 남은 것이 21, **11회(34%)를 잃었다.**
    #    🔴 되살릴 수 없다 — 검토자가 비결정적이라 다시 물으면 다른 답이 온다(1 → 2 → 1).
    # 🔴 지적 0 회차도 «등급만» 한 행 남긴다 (`Q-397` · 2026-11-12) — 오탐률의 분모다.
    #    종전에는 여기서 돌아가 «검토가 돈 회차» 를 기록만으로 셀 수 없었다(2026-11-12 측정: 690 행 중 0).
    found = sum(1 for _, g, w in result if g != "통과" or w.strip().startswith("Yes"))
    try:
        f = Path(path)
        f.parent.mkdir(parents=True, exist_ok=True)
        # 🔴 «좌표» 를 요약층에 담는다 — 원문을 안 남겨도 되짚을 수 있어야 한다.
        #    `BLOCK` 을 재사용한다(사본을 두면 «묻는 형식» 과 «읽는 형식» 이 갈린다).
        #    🔴 좌표는 «보일 답» 에서 — 옛 줄을 뺀 안쪽 좌표다(`Q-578`). 원문(`answer`)은 그대로 싣는다.
        coord = ({m.group(1): m.group(3).strip() for m in BLOCK.finditer(shown if shown is not None else answer)}
                 if found else {})
        # 🔴 «시각» 을 남긴다 (`Q-369` · 2026-11-07) — 답 행에 없어 회차의 차례를 행 순서로만 알았다.
        verdict = ([{"item": i, "grade": g, "why": w, "lines": coord.get(i, "")} for i, g, w in result]
                   if found else [{"item": i, "grade": g} for i, g, _ in result])   # 지적 0 — 등급만
        # 🔴 물음 머리 구절을 항목마다 싣는다 (Q-492 · 2026-11-19) — 지적 0 행은 답 글이 없어
        #    기록만으로는 무엇을 물었는지 몰랐다(묶음 3 의 직접 회차). 화면 한 줄과 같은 값이다.
        if asks:
            for v in verdict:
                v["ask"] = asks.get(v["item"], "")
        row = json.dumps({"repo": repo, "judged": judged, "source": source,
                          "at": datetime.now().isoformat(timespec="seconds"),
                          "digest": hashlib.sha1(text.encode("utf-8")).hexdigest()[:12] if text else "",
                          FINDINGS_KEY: found, VIA_KEY: _VIA,
                          "verdict": verdict,
                          # 🔴 원문은 «지적 1 이상» 회차에 — 위반만 찾은 회차(«통과» + `Yes`)도 싣는다
                          #    (`Q-421` · 2026-11-13). 통과 항목의 `why` 는 `Yes` · `No` 뿐이라
                          #    검토자의 이유 문장이 원문에만 있다. 지적 0 행은 분모라 싣지 않는다.
                          "answer": answer if found else "",
                          # 🔴 바뀐 줄 집합과 옛 줄 좌표 (`Q-578` · [DD-RM-18]<!--r507957193423-->) — 증분 회차에만.
                          #    전수 회차는 가르지 않으므로 키가 없다. 옛 줄이 없어도 집합은 남긴다(왜 0 인지 되짚는다).
                          **({"changed": line_ranges(changed),
                              "old": {i: _lines_text(ns) for i, ns in (old or {}).items()}}
                             if changed else {}),
                          # 🔴 떼어 낸 작업 폴더면 그 이름 (Q-484) — 원래 폴더면 키가 없다
                          **({"worktree": worktree} if worktree else {}),
                          # 🔴 본 줄 기억을 무시한 회차(`--full` · Q-600) — 평소 회차는 키가 없다
                          **({MODE_KEY: FULL_MODE} if _FULL else {})}, ensure_ascii=False)
        # 🔴 «덧붙인다» — 통째로 다시 쓰면 두 세션이 같은 `old` 를 읽어
        #    나중 쓰기가 앞 행을 덮는다(Q-178). `check_answer.write_log` 가 선례다.
        # 🔴 `newline=""` 가 없으면 Windows 에서 `\\n` 이 CRLF 가 되어
        #    JSONL 이 조용히 두 배가 된다([SR-18]) — 선례에는 이 인자가 없다.
        with f.open("a", encoding="utf-8", newline="") as fh:
            fh.write(row + "\n")
        rotate_log(f)
    except Exception:
        pass


def keep_failure(path: str | None, source: str, judged: str,
                 reason: str, prompt_bytes: int, fresh: int,
                 repo: str = "", key: str = "failure", worktree: str = "", name: str = "",
                 extra: dict | None = None) -> None:
    """검토가 «돌지 못한» 회차를 남긴다 ([SR-45] · Phase 23 · 2026-09-01).

    🔴 «다른 검토가 도는 중» 은 `key=SKIPPED_KEY` 로 남긴다 (`Q-369` · 2026-11-07) —
       상태를 안 찍어 다음에 다시 묻는 회차라 실패가 아니다. 실패 줄에 섞이면 진짜 실패를 못 센다.

    🔴 종전에는 화면에만 떴다. `keep_answer` 는 «지적 1 이상» 일 때만 남기는데
       실패 회차는 지적이 «없어서» 그 조건에 영영 안 걸린다.
       실측(2026-09-01): `md_to_video` 사슬 전수 8건에서 **실호출 4 중 2가 실패**했는데
       로그는 **134줄 그대로**였다 — 실패율 50% 가 어디에도 안 남았다.

    🔴 `verdict` 대신 `failure` 키를 둔다 — 두 종류를 «키로» 가른다.
       읽는 쪽이 없으므로(사람이 읽는다) 새 행을 더해도 깨지는 것이 없다.
    🔴 막지 않는다 — 남기지 못해도 넘어간다([SR-27]).
    🔴 `repo` 는 `keep_answer` 와 같은 몫이다 (`Q-173`) — 실패 회차도 «어느 저장소» 인지
       밝혀야 실패율을 저장소별로 셀 수 있다.
    """
    if not path:
        return
    try:
        f = Path(path)
        f.parent.mkdir(parents=True, exist_ok=True)
        # 🔴 «시각» 을 남긴다 (`Q-247` · 2026-09-13) — 실패율이 «언제부터» 올랐는지를
        #    이 로그로 못 쟀다. 검토자의 대화 저장소를 뒤져 겨우 맞췄다.
        data = {"repo": repo, "judged": judged, "source": source,
                key: reason, "prompt_bytes": prompt_bytes,
                "fresh": fresh, VIA_KEY: _VIA,
                "at": datetime.now().isoformat(timespec="seconds")}
        if worktree:                       # 🔴 떼어 낸 작업 폴더면 그 이름 (Q-484) — `keep_answer` 와 같다
            data["worktree"] = worktree
        if _FULL:                          # 🔴 정리 회차와 주기 회차를 가른다(Q-600) — 평소 회차는 키가 없다
            data[MODE_KEY] = FULL_MODE
        if name:                           # 🔴 까닭 이름 — 글은 표시 언어를 따르므로 다시 읽기는 이 이름으로(DD-RM-93)
            data[REASON_KEY] = name
        if _REENTRY:                       # 🔴 재진입 회차는 화면에 말하지 않으므로 기록이 유일한 흔적이다
            data[REENTRY_KEY] = True
        if extra:                          # 🔴 몫 소진 행의 판별 · 사용량 · 부른 횟수 · 로그 꼬리(Q-604 · [DD-RM-51]<!--r518019415053--> 4)
            data.update({k: v for k, v in extra.items() if v not in (None, "")})
        row = json.dumps(data, ensure_ascii=False)
        # 🔴 «덧붙인다» — 통째로 다시 쓰면 두 세션이 같은 `old` 를 읽어
        #    나중 쓰기가 앞 행을 덮는다(Q-178). `check_answer.write_log` 가 선례다.
        # 🔴 `newline=""` 가 없으면 Windows 에서 `\\n` 이 CRLF 가 되어
        #    JSONL 이 조용히 두 배가 된다([SR-18]) — 선례에는 이 인자가 없다.
        with f.open("a", encoding="utf-8", newline="") as fh:
            fh.write(row + "\n")
        rotate_log(f)
    except Exception:
        pass


# ── 기동 ─────────────────────────────────────────────────────────
def run_external(cmd: list[str], prompt: str, timeout: int,
                 cwd: Path | None = None, log_arg: str | None = None,
                 poll: float = 1.0) -> tuple[bool, str]:
    """못 돌면 (False, 사유) — 막지 않는다([SR-27]).

    🔴 «저장소 안» 에서 부른다. 검토자는 대상 문서를 읽어야 하는데
       경로를 상대로 주므로 작업 디렉터리가 맞아야 한다.
       도구마다 경로 인자가 달라(`--add-dir`·`-C`) 여기서 붙이지 않는다.

    🔴 «빈 출력» 은 성공이 아니다 (2026-08-25).
       exit 0 인데 아무 말도 안 하는 경우가 실제로 있었다 —
       그것을 성공으로 넘기면 항목마다 「답이 없다」로 흩어져 원인이 사라진다.

    🔴 `log_arg` 가 있으면 검토자의 로그를 «지켜본다» (`Q-247` · 2026-09-13) — 아래 `_run_watched`.
       없으면 종전 그대로다. 로그 인자도 도구마다 달라 «설정» 이 준다(위와 같은 까닭).
    """
    if log_arg:
        return _run_watched(cmd, prompt, timeout, cwd, log_arg, poll)
    try:
        # 🔴 «stdin» 으로 준다 (Phase 23 · 2026-09-01) — 본문을 실으면서 인자로는 못 넘긴다.
        #    Windows 명령줄 한계가 32,767자인데 실측에서 프롬프트가 **42,599바이트** 였다.
        #    stdin 으로 그 크기를 넣어 답이 오는 것을 확인했다(줄 수 651 정답).
        r = subprocess.run(cmd, input=prompt, capture_output=True,
                           text=True, timeout=timeout, encoding="utf-8",
                           errors="replace", cwd=str(cwd) if cwd else None)
    except subprocess.TimeoutExpired:
        # 🔴 «부르지 못했다» 와 가른다 (`Q-247`) — 한데 묶였을 때 몫 소진이 «느리다» 로 읽혔다.
        return False, f"시간 초과 — {timeout}초에 끊었다"
    except OSError as e:
        return False, f"부르지 못했다 — {type(e).__name__}"
    return _judge_output(r.returncode, r.stdout, r.stderr)


def timeout_hint(why: str, log_arg: str | None) -> str | None:
    """시간 초과를 «그 순간» 에만 설정 열쇠로 잇는다 (`Q-250` · [SDD_RM §3.11.2]<!--r518019415053-->).

    🔴 미리 재지 않는다 — 설정은 장치별인데 경고 기준선은 공유라 검사로 재면 헛경보가 난다.
    🔴 로그의 «까닭» 은 건드리지 않는다 — 실패율을 까닭별로 센다. 안내는 화면에만 붙는다.
    🔴 값(`--log-file`)을 적지 않는다 — 검토자마다 달라 설정이 준다(로그 인자를 코드에 박지 않는 까닭과 같다).
    """
    if log_arg or not why.startswith("시간 초과"):
        return None
    return DL.t("check_surface.timeout_hint")


SIBLING_SLACK = 60    # 흩은 형제의 상한 = 검토자 상한 + 이것 — 형제가 검토자를 띄우고 거두는 몫(2026-11-27)
RERUN_TIMEOUT = 900  # 다시 돌릴 때 권하는 검토자 제한의 바닥 — 2026-11-19 직접 회차가 이 값으로 끝났다


def rerun_hint(root: Path, rel: str, timeout: int) -> str:
    """시간 초과로 끊긴 회차가 «지적 0» 으로 읽히지 않게 한다 (Q-486 · [DD-RM-51]<!--r518019415053-->).

    🔴 큰 문서 때문이 아니었다 — 2026-11-19 에 끊긴 문서는 10KB 였고 시간 초과 행의 크기가 제각각이었다.
       상한은 그대로 두고, 끊긴 회차는 «검토 없음» 이라고 밝히며 다시 돌릴 명령을 준다.
    🔴 기록의 까닭은 건드리지 않는다 — 실패율을 까닭별로 센다(`timeout_hint` 와 같은 선).
    """
    longer = max(2 * timeout, RERUN_TIMEOUT)
    return DL.t("check_surface.rerun_hint", script=Path(__file__).resolve().as_posix(),
                root=root.as_posix(), rel=rel, timeout=longer)


def asked_heads(prompt: str) -> str:
    """이 회차가 물은 것 — «C1 <머리 구절> · C2 <머리 구절>» (Q-492 · 2026-11-19).

    🔴 «물음 2» 만으로는 무엇을 물었는지 모른다 — 보고를 받는 쪽이 내용 검토를 못 했다
       (`doc-coordinate` 함정 3). 머리 구절은 물음 줄에서 «—» 앞까지다.
    """
    return " · ".join(f"{item} {head}" for item, head in asked_head_map(prompt).items())


def asked_head_map(prompt: str) -> dict[str, str]:
    """물음 번호 → 머리 구절 — 화면 한 줄과 기록 행이 같은 값을 쓴다(Q-492)."""
    return {item: re.sub(r"\s+", " ", strip_tags(rest.split(" — ")[0])).strip()   # 숨은 번호는 화면 글자가 아니다
            for item, rest in QUESTION.findall(prompt)}


QUESTION = re.compile(r"^([A-Z]\d)\s+\([^)]*\)\s+(.+)$", re.M)
SCOPE = re.compile(r"^([A-Z]\d)\s+\((\S+) 범위\)", re.M)   # 물음 줄의 범위 칸 — 꼴은 `gen_surface_prompt` 가 정본
LINE_SCOPE = "줄"
OLD_WHY = "옛 줄"      # 바뀐 자리 밖 좌표만 댄 물음 — 지적이 아니다(`Q-578`)


# ── 옛 줄 가르기 (`Q-578` · [DD-RM-18]<!--r507957193423-->) ──────────────
#   🔴 검토자는 본문 전체를 받아 손대지 않은 옛 문장을 짚을 수 있다 — 그 좌표를 지적으로 세면
#      멈춤 보고마다 «이 묶음에서 고치지 않음» 을 가려 읽는다. 버리지는 않는다([ADR-0021 §2.1]<!--r825763168345-->).
def asked_scopes(prompt: str) -> dict[str, str]:
    """물음 번호 → 범위 칸(`줄` · `절` · `문서`)."""
    return dict(SCOPE.findall(prompt))


def _lines_text(nums: list[int]) -> str:
    return ", ".join(f"L{n}" for n in nums)


def split_old(root: Path, rel: str, layer: str, result: list[tuple], answer: str,
              scopes: dict[str, str], changed: set[int] | None) -> tuple[list[tuple], dict, str]:
    """«줄» 범위 물음의 `Yes` 좌표를 바뀐 줄 집합 안과 밖으로 가른다 → (결과, 옛 줄, 보일 답).

    - 안이 하나라도 있으면 안 좌표만으로 다시 대조한다 — 밖 좌표는 옛 줄로 따로 남긴다.
    - 밖만 있으면 `(물음, "통과", OLD_WHY)` — 지적 수에서 빠진다(`keep_answer` 의 셈과 같은 선).
    - `오류` · `No` · «절» · «문서» 범위 · `changed` 가 없는 회차(전수)는 그대로 둔다.
    «보일 답» 은 좌표를 안쪽만 남긴 답이다 — 화면 절 접기 · 상태 · 기록 좌표가 이것을 읽는다.
    """
    if not changed:
        return result, {}, answer
    got = {m.group(1): (m.group(2), [int(x) for x in re.findall(r"L(\d+)", m.group(3))])
           for m in BLOCK.finditer(answer)}
    old: dict[str, list[int]] = {}
    keep: dict[str, list[int]] = {}
    out = []
    for item, grade, why in result:
        judge, nums = got.get(item, ("", []))
        if grade == "오류" or judge != "Yes" or scopes.get(item) != LINE_SCOPE:
            out.append((item, grade, why))
            continue
        inside = [n for n in nums if n in changed]
        outside = [n for n in nums if n not in changed]
        if not outside:
            out.append((item, grade, why))
            continue
        old[item] = outside
        keep[item] = inside
        out.append((item, grade, why) if inside else (item, "통과", OLD_WHY))
    narrowed = [i for i, ns in keep.items() if ns]
    if narrowed:
        # 🔴 안 좌표만으로 «다시» 대조한다 — 후보 밖 판정이 밖 좌표에 끌려 남지 않게.
        again = {r[0]: r for r in verify(root, rel, layer, narrowed, "\n".join(
            f"ITEM {i} JUDGE Yes LINES {_lines_text(keep[i])}" for i in narrowed))}
        out = [again.get(r[0], r) for r in out]

    def shrink(m: re.Match) -> str:
        if m.group(1) not in keep:
            return m.group(0)
        # 🔴 빈 칸으로 두지 않는다 — `BLOCK` 의 `LINES\s+` 가 줄바꿈을 넘어 다음 줄을 좌표로 읽는다.
        return f"ITEM {m.group(1)} JUDGE {m.group(2)} LINES {_lines_text(keep[m.group(1)]) or '-'}"
    return out, old, BLOCK.sub(shrink, answer)


def line_ranges(nums) -> str:
    """줄 번호 → `3,336-338` 꼴 — 기록 행이 커지지 않게 접는다."""
    parts, run = [], []
    for n in sorted(set(nums)):
        if run and n == run[-1] + 1:
            run.append(n)
            continue
        if run:
            parts.append(f"{run[0]}-{run[-1]}" if len(run) > 1 else str(run[0]))
        run = [n]
    if run:
        parts.append(f"{run[0]}-{run[-1]}" if len(run) > 1 else str(run[0]))
    return ",".join(parts)


def _judge_output(code: int, stdout: str, stderr: str) -> tuple[bool, str]:
    if code != 0:
        return False, f"검토자가 실패했다 — exit {code}"
    if not (stdout or "").strip():
        tail = (stderr or "").strip().splitlines()[-1:] or ["까닭이 없다"]
        return False, f"검토자가 아무것도 답하지 않았다 — {tail[0][:120]}"
    return True, stdout


# ── 검토자 보호 — 순환 · 몫 소진 (`Q-247` · 2026-09-13) ─────────────
#
# 🔴 실측이 원인을 바꿨다 — «큰 문서라 느리다» 가 아니었다.
#    (1) 검토자(`agy`)가 «자기» Stop hook 으로 이 검사기를 다시 불러 사슬이 이어졌다.
#        2026-09-13 16:07~16:35 에 표면 검토 289건 · 한 문서가 60번.
#    (2) 그 사슬이 몫을 다 써 `429` 로 거절당했고, `agy` 는 그것을 밖에 알리지 않고
#        4초 → 6초 → … → 87초로 재시도하다 빈 출력으로 끝났다. 우리 쪽에는 «시간 초과» 로 보였다.
#    경위: `documents/Works/surface_review_timeout/`
#
# 🔴 표지는 저장소 «밖» 에 둔다 — 커밋 소음이 없고, 몫은 저장소가 아니라 «계정» 의 것이다.
GUARD_DIR = Path(tempfile.gettempdir()) / "ai_agent_skills_surface"
QUOTA = re.compile(r"RESOURCE_EXHAUSTED|code 429")
RESETS = re.compile(r"Resets in\s+((?:\d+h)?(?:\d+m)?(?:[\d.]+s)?)")
QUOTA_DEFAULT = 15 * 60     # 초기화 시각을 못 읽었을 때 쉬는 시간
LOCK_MAX_AGE = 30 * 60      # 잠금 표지가 이보다 오래면 죽은 것으로 본다 — 끊긴 회차가 남긴 것


def _root_key(root: Path) -> str:
    return hashlib.sha1(os.path.normcase(str(Path(root).resolve())).encode("utf-8")).hexdigest()[:12]


def _pid_alive(pid: int) -> bool:
    """그 프로세스가 살아 있나. 🔴 Windows 에서 `os.kill(pid, 0)` 을 쓰지 않는다 — 죽인다."""
    if pid <= 0:
        return False
    if os.name == "nt":
        import ctypes
        k = ctypes.windll.kernel32
        h = k.OpenProcess(0x1000, False, pid)          # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return False
        try:
            code = ctypes.c_ulong()
            return bool(k.GetExitCodeProcess(h, ctypes.byref(code))) and code.value == 259
        finally:
            k.CloseHandle(h)
    try:
        os.kill(pid, 0)
    except PermissionError:
        return True
    except OSError:
        return False
    return True


def _lock_dir(root: Path) -> Path:
    return GUARD_DIR / "reviewing" / _root_key(root)


def reviewing_state(root: Path) -> tuple[int, float]:
    """살아 있는 «남의» 표지 수와 그 가운데 가장 오래된 나이(초) — 죽은 표지는 이때 치운다.

    🔴 죽은 표지는 «묻는» 회차만 치운다 (2026-11-27 · [DD-RM-51]<!--r518019415053-->) — 표지를 둘 때는 치우지 않는다.
       지우는 자리가 늘면 살아 있는 남의 표지를 건드릴 길이 생긴다.
    🔴 수와 나이는 «건너뛴다» 줄이 함께 말한다 — 2026-11-27 에 무엇이 막나를 표지 폴더를 열어야 알았다.
    """
    d = _lock_dir(root)
    if not d.is_dir():
        return 0, 0.0
    live, oldest, now = 0, 0.0, time.time()
    for f in d.glob("*.pid"):
        try:
            pid, age = int(f.stem), now - f.stat().st_mtime
        except (ValueError, OSError):
            continue
        if age < LOCK_MAX_AGE and pid != os.getpid() and _pid_alive(pid):
            live, oldest = live + 1, max(oldest, age)
        elif pid != os.getpid():
            try:
                f.unlink()
            except OSError:
                pass
    return live, oldest


def reviewing_now(root: Path) -> bool:
    """이 저장소에서 «지금» 검토자를 부르는 중인가 — 그렇다면 나는 그 검토자 «안» 의 hook 일 수 있다.

    🔴 환경 변수가 아니라 «표지 파일» 이다 — 검토자가 hook 에 환경을 넘기는지는
       한도가 막힌 동안 확인할 수 없었고, 파일은 검토자의 동작과 무관하게 선다.
    🔴 죽은 표지는 치운다 — 끊긴 회차가 남긴 표지가 검토를 영영 막으면 안 된다.
    """
    return reviewing_state(root)[0] > 0


def reviewing_line(root: Path, rel: str) -> str:
    """«다른 검토가 도는 중 — 건너뛴다» 한 줄 — 살아 있는 표지 수 · 가장 오래된 나이를 함께 말한다."""
    live, oldest = reviewing_state(root)
    return (DL.t("check_surface.reviewing_skip", rel=rel) + " · "
            + DL.t("check_surface.reviewing_who", live=live, minutes=int(oldest // 60))
            + "  " + SKIP_TAG)


@contextmanager
def reviewing(root: Path):
    """검토자를 부르는 동안 표지를 둔다 — 프로세스마다 한 파일이라 전수 병렬의 형제끼리 다투지 않는다."""
    f = _lock_dir(root) / f"{os.getpid()}.pid"
    try:
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(str(os.getpid()).encode("utf-8"))
    except OSError:
        f = None                                        # 표지를 못 둬도 막지 않는다([SR-27])
    try:
        yield
    finally:
        if f is not None:
            try:
                f.unlink()
                f.parent.rmdir()                        # 비었을 때만 지워진다 — 형제가 있으면 남는다
            except OSError:
                pass


def parse_reset(text: str) -> int | None:
    """`Resets in 1h0m42s` → 초. 여럿이면 «마지막» 이 가장 최근이다."""
    last = None
    for m in RESETS.finditer(text):
        last = m
    if not last:
        return None
    unit = {"h": 3600, "m": 60, "s": 1}
    total = sum(float(n) * unit[u] for n, u in re.findall(r"([\d.]+)([hms])", last.group(1)))
    return int(total) if total > 0 else None


def _quota_file(cmd: str) -> Path:
    key = hashlib.sha1(" ".join(cmd.split()).encode("utf-8")).hexdigest()[:12]
    return GUARD_DIR / "quota" / f"{key}.json"


def quota_until(cmd: str, now: float | None = None) -> float | None:
    """그 검토자의 몫이 소진 중이면 «풀리는 시각» — 아니면 `None`."""
    p = _quota_file(cmd)
    try:
        until = float(json.loads(p.read_text(encoding="utf-8"))["until"])
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if until <= (time.time() if now is None else now):
        try:
            p.unlink()
        except OSError:
            pass
        return None
    return until


def mark_quota(cmd: str, seconds: int, now: float | None = None,
               verdict: str = "", usage: str = "") -> float:
    """쉼 표지를 둔다 — 판별 · 읽은 사용량도 함께 적는다(Q-604 · [DD-RM-51]<!--r518019415053--> 3 · 6).

    🔴 판별을 표지에 두는 까닭 — 쉬는 동안 건너뛴 회차도 알림 줄에 «왜 쉬나» 를 말해야 한다.
    """
    until = (time.time() if now is None else now) + seconds
    p = _quota_file(cmd)
    data = {"until": until}
    if verdict:
        data["verdict"] = verdict
    if usage:
        data["usage"] = usage
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(json.dumps(data).encode("utf-8"))
    except OSError:
        pass
    return until


def quota_mark(cmd: str) -> dict:
    """살아 있는 쉼 표지의 내용 — 없거나 풀렸으면 빈 dict."""
    if not quota_until(cmd):
        return {}
    try:
        return json.loads(_quota_file(cmd).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def quota_notified(cmd: str) -> bool:
    """이 쉼 표지를 hook 회차가 이미 사람에게 말했나 — 쉼 표지 하나에 한 번(Q-604 · [DD-RM-51]<!--r518019415053--> 6)."""
    return bool(quota_mark(cmd).get("notified"))


def mark_notified(cmd: str) -> None:
    """🔴 표지를 «고쳐 쓴다» — 풀리는 시각은 그대로 두고 알린 사실만 더한다. 새 표지가 서면 이 칸은 없다."""
    data = quota_mark(cmd)
    if not data:
        return
    data["notified"] = True
    try:
        _quota_file(cmd).write_bytes(json.dumps(data).encode("utf-8"))
    except OSError:
        pass


# ── 429 가르기 (Q-604 · [DD-RM-51]<!--r518019415053--> 3) ─────────────────────
# 🔴 값은 여기가 정본이다 — 사람의 결정 «Q-604 계획 승인 — 1 (가) · 3 (가)»(2026-12-12).
USAGE_THRESHOLD = 0          # 묶음 줄의 남은 몫(%)이 이 값 «이하» 면 계정 한도다
BACKOFF = (60, 120)          # 일시 거절 뒤 다시 부르기 전 기다리는 초 — 길이가 곧 물러섬 횟수다
TRANSIENT_REST = 5 * 60      # 물러섬을 다 쓴 일시 거절의 쉼
USAGE_TIMEOUT = 60           # 사용량 명령의 상한(초)
RAW_TAIL = 2000              # 실패 행에 옮기는 검토자 로그 꼬리(글자) — 기록 한 행이 커지지 않게 자른다
QUOTA_TAG = "[check_surface:quota"   # 알림 줄의 표지 머리 — 표시 언어와 무관하다 · hook 이 이것으로 찾는다
QUOTA_MARK = "[표면:몫]"     # 흩은 형제가 부모에게 넘기는 줄 — 사람에게 보낼 말이 아니다
VERDICTS = ("exhausted", "unknown", "transient")   # 앞이 «더 센» 판별 — 한 회차에 섞이면 앞을 말한다


class QuotaHit(str):
    """«첫 `429` 에서 끊었다» — 글은 종전 사유 그대로이고 로그 꼬리 · 읽은 초기화 시간을 함께 든다."""

    raw: str = ""
    reset: int | None = None


def _parse_ts(text: str) -> float | None:
    try:
        return datetime.fromisoformat(text.strip().replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def parse_usage(text: str, group: str) -> list[tuple[str, float, float | None]]:
    """사용량 명령의 출력에서 그 묶음의 줄만 — `(한도 종류, 남은 %, 초기화 시각 | None)`.

    꼴(2026-12-12 `agy usage`): 탭으로 가른 «묶음 · 한도 종류 · 남은 % · 초기화 UTC» — 100% 면 시각 칸이 빈다.
    🔴 탭이 없으면 두 칸 넘는 공백으로 가른다 — 터미널이 탭을 공백으로 바꿔 내는 일이 있다(추정).
    """
    got = []
    for line in text.splitlines():
        parts = [p.strip() for p in (line.split("\t") if "\t" in line else re.split(r"\s{2,}", line))]
        parts = [p for p in parts if p]
        if len(parts) < 3 or parts[0] != group:
            continue
        m = re.match(r"^([\d.]+)\s*%$", parts[2])
        if not m:
            continue
        got.append((parts[1], float(m.group(1)), _parse_ts(parts[3]) if len(parts) > 3 else None))
    return got


def usage_text(rows: list[tuple[str, float, float | None]]) -> str:
    """알림 줄 · 기록에 넣는 사용량 — 공백 없이(표지 칸이 공백으로 갈린다). 예: `Weekly=73%,FiveHour=92%`."""
    out = []
    for kind, pct, _ts in rows:
        name = re.sub(r"\s+", "", re.sub(r"\s*Limit\s*Remaining\s*", "", kind)) or "limit"
        out.append(f"{name}={pct:g}%")
    return ",".join(out)


def classify_quota(usage_cmd: str | None, group: str | None, hit: QuotaHit,
                   now: float | None = None) -> tuple[str, int, str]:
    """`429` 하나를 가른다 — `(판별, 쉴 초, 사용량)`. 일시 거절이면 쉴 초는 0 이다(물러섬은 부르는 쪽이 한다).

    🔴 사용량 명령과 묶음 이름은 설정이 준다 — 코드에 박지 않는다. 없으면 «가를 수 없음» 으로 종전 길이다.
    🔴 막지 않는다 — 명령이 실패해도 예외를 내지 않고 «가를 수 없음» 으로 간다([SR-27]).
    """
    now = time.time() if now is None else now
    fallback = ("unknown", hit.reset or QUOTA_DEFAULT, "")
    if not (usage_cmd and group):
        return fallback
    try:
        r = run_tree(usage_cmd.split(), timeout=USAGE_TIMEOUT)
    except (OSError, subprocess.TimeoutExpired):
        return fallback
    if r.returncode != 0:
        return fallback
    rows = parse_usage(r.stdout or "", group)
    if not rows:
        return fallback
    used = usage_text(rows)
    low = [ts for _k, pct, ts in rows if pct <= USAGE_THRESHOLD]
    if not low:
        return "transient", 0, used
    # 🔴 한도 줄이 둘 다 문턱 이하면 «늦은» 초기화까지 쉰다 — 앞 것이 풀려도 뒤 것이 막는다
    ends = [ts for ts in low if ts]
    rest = int(max(ends) - now) if ends else 0
    return "exhausted", (rest if rest > 0 else (hit.reset or QUOTA_DEFAULT)), used


_QUOTA_HITS: list[tuple[str, float, str]] = []   # 이 회차에 몫 때문에 못 본 문서 — `(판별, 풀리는 시각, 사용량)`


def note_quota(verdict: str, until: float, usage: str) -> None:
    _QUOTA_HITS.append((verdict or "unknown", until, usage))


def quota_notice(hits: list[tuple[str, float, str]]) -> str:
    """사람에게 한 줄 — 못 본 문서 수 · 판별 · 다시 부를 수 있는 시각 · 사용량 (Q-604 · [DD-RM-51]<!--r518019415053--> 6).

    🔴 표지 칸(판별 · 문서 수 · 시각 · 사용량)은 기계가 찾는 자리라 문구 언어를 바꿔도 그대로다.
    """
    rank = {v: i for i, v in enumerate(VERDICTS)}
    verdict = min((h[0] for h in hits), key=lambda v: rank.get(v, len(VERDICTS)))
    until = max(h[1] for h in hits)
    usage = next((h[2] for h in reversed(hits) if h[2]), "") or "-"
    when = hhmm(until) if until else "-"
    tag = f"{QUOTA_TAG} verdict={verdict} docs={len(hits)} until={when} usage={usage}]"
    return DL.t("check_surface.quota_notice", docs=len(hits), until=when, usage=usage,
                verdict=DL.t(f"check_surface.verdict.{verdict}")) + "  " + tag


def hhmm(ts: float) -> str:
    return datetime.fromtimestamp(ts).strftime("%H:%M")


def _kill_tree(proc: subprocess.Popen) -> None:
    """🔴 «트리» 로 끊는다 — `agy` 는 language server 자식을 띄운다. 자식만 남으면 계속 몫을 쓴다."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                           capture_output=True, timeout=20)
        else:
            os.killpg(proc.pid, signal.SIGKILL)
    except Exception:                                   # noqa: BLE001 — 끝까지 끊으려 한다
        try:
            proc.kill()
        except Exception:                               # noqa: BLE001
            pass
    try:
        proc.wait(timeout=10)
    except Exception:                                   # noqa: BLE001
        pass


def run_tree(cmd: list[str], timeout: float | None = None,
             cwd: Path | None = None) -> subprocess.CompletedProcess:
    """`subprocess.run(capture_output=True, text=True)` 과 같은 꼴 — 시간 상한에서 «트리째» 끊는다.

    🔴 `subprocess.run(timeout=…)` 은 바로 아래 자식만 끊는다 (2026-11-27 · [DD-RM-17]<!--r286005509756-->) —
       그 아래 검토자가 고아로 남아 몫을 쓰고, 끝나면 자기 Stop hook 으로 검토를 다시 불렀다.
       끊는 것은 «첫 `429`» 와 같은 `_kill_tree` 다 — 두 벌을 두면 한쪽만 고쳐진다.
    넘으면 `subprocess.TimeoutExpired` 를 그대로 낸다 — 부르는 쪽의 처리가 종전과 같다.
    """
    group = ({"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt"
             else {"start_new_session": True})
    proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace",
                            cwd=str(cwd) if cwd else None, **group)
    try:
        out, err = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        _kill_tree(proc)
        try:
            out, err = proc.communicate(timeout=10)
        except Exception:                               # noqa: BLE001 — 끊은 뒤 남은 출력은 없어도 된다
            out, err = "", ""
        raise subprocess.TimeoutExpired(cmd, timeout, output=out, stderr=err) from None
    return subprocess.CompletedProcess(cmd, proc.returncode, out, err)


def _read_tail(p: Path, size: int = 64 * 1024) -> str:
    try:
        with p.open("rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - size))
            return f.read().decode("utf-8", "replace")
    except OSError:
        return ""


def _run_watched(cmd: list[str], prompt: str, timeout: int, cwd: Path | None,
                 log_arg: str, poll: float) -> tuple[bool, str]:
    """검토자의 로그를 지켜보다가 «첫 `429`» 에서 끊는다.

    🔴 기다리지 않는다 — `agy` 는 몫이 없으면 3분 넘게 재시도한 뒤 빈 출력으로 끝난다.
       그 시간 동안 Stop 이 막히고, 우리 로그에는 까닭 대신 «시간 초과» 만 남는다.
    🔴 파이프가 아니라 «파일» 로 주고받는다 — 기다리는 동안 로그를 읽어야 해서
       `subprocess.run` 을 못 쓰고, 파이프는 출력이 크면 막힌다.
    """
    work = Path(tempfile.mkdtemp(prefix="surface_"))
    log, inp = work / "reviewer.log", work / "prompt.txt"
    out_f, err_f = work / "stdout.txt", work / "stderr.txt"
    group = ({"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt"
             else {"start_new_session": True})
    try:
        inp.write_bytes(prompt.encode("utf-8"))
        with inp.open("rb") as i, out_f.open("wb") as o, err_f.open("wb") as e:
            try:
                proc = subprocess.Popen([*cmd, log_arg, str(log)], stdin=i, stdout=o, stderr=e,
                                        cwd=str(cwd) if cwd else None, **group)
            except OSError as ex:
                return False, f"부르지 못했다 — {type(ex).__name__}"
            t0 = time.monotonic()
            while True:
                code = proc.poll()
                seen = _read_tail(log)
                if QUOTA.search(seen):
                    _kill_tree(proc)
                    # 🔴 쉼 표지는 여기서 두지 «않는다» (Q-604) — 일시 거절이면 부르는 쪽이 물러섰다 다시 부른다.
                    #    여기서 두면 물러서는 동안 형제가 모두 멈춘다. 로그는 아래 `finally` 가 지우므로
                    #    꼬리를 지금 옮긴다 — 종전에는 `429` 가 무엇을 말했는지 기록에 남지 않았다.
                    hit = QuotaHit("몫 소진 — 검토자가 거절했다")
                    hit.raw = seen[-RAW_TAIL:]
                    hit.reset = parse_reset(seen)
                    return False, hit
                if code is not None:
                    break
                if time.monotonic() - t0 > timeout:
                    _kill_tree(proc)
                    return False, f"시간 초과 — {timeout}초에 끊었다"
                time.sleep(poll)
        return _judge_output(code, out_f.read_text(encoding="utf-8", errors="replace"),
                             err_f.read_text(encoding="utf-8", errors="replace"))
    finally:
        shutil.rmtree(work, ignore_errors=True)


CHAIN_DIRS = tuple(f"documents/{d}" for d in LAYER_DIR.values())


def chain_docs(root: Path) -> list[str]:
    """표면 검토 대상 전수. 층이 판정되는 `.md` 만."""
    out = []
    for d in CHAIN_DIRS:
        base = root / d
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*.md")):
            rel = p.relative_to(root).as_posix()
            if resolve_layer(rel, root):
                out.append(rel)
    return out


# 🔴 동시에 부를 «검토자» 수의 기본값 — 밖을 부르는 장치라 상한이 필요하다.
#    24건을 한꺼번에 던지면 그쪽이 거절할 수 있다. `--jobs` 로 올린다.
SWEEP_JOBS = 6
FULL_JOBS = 2    # 처음 정리(`--full`)의 기본 — 2026-12-12 처음 정리가 일시 거절을 불렀다(Q-604 · 결정 4 (가))


def sweep_parallel(root: Path, files: list[str], a) -> int:
    """전수의 흩기 — `fan_out` 의 한 갈래다(2026-09-10 · W18 에 넓혔다)."""
    return fan_out(root, files, a, sweep=True)


def fan_out(root: Path, files: list[str], a, sweep: bool = False) -> int:
    """여러 문서를 «문서별 별 프로세스» 로 동시에 돌린다 (2026-09-10 · W18 2026-11-14).

    전수(`sweep`) · `--file` 여럿 · hook 이 이 한 함수를 쓴다([DD-RM-17]<!--r286005509756--> «여러 문서는 흩는다»).
    🔴 형제는 «다른 검토가 도는 중» 물음을 건너뛴다 — 전수는 `--sweep`(「바뀐 자리」도 안 보낸다),
       나머지는 `--sibling`(「바뀐 자리」는 보낸다).

    🔴 스레드가 아니라 «프로세스» 다 — 셋이 걸려 있다.
       (1) 출력이 섞이지 않는다 — 자식마다 자기 stdout 을 갖는다.
       (2) 상태 파일을 자식이 쓰지 않는다 — 표지로 알리고 부모가 한 번에 쓴다.
       (3) 로그를 조각으로 갈라 쓴 뒤 부모가 이어 붙인다.

    🔴 «출력은 `files` 차례» 다 — 끝난 순서로 내면 회차와 파일이 섞인다.
       그 오독이 2026-09-05 에 실제로 났다(`Q-210`).

    경위: `Works/check_parallelism` Phase D
    """
    me = str(Path(__file__).resolve())
    base = [sys.executable, me, "--root", str(root),
            "--timeout", str(a.timeout), "--defer-state", "--sweep" if sweep else "--sibling"]
    if getattr(a, "reentry", False):
        base += ["--reentry"]
    if a.cmd:
        base += ["--cmd", a.cmd]
    if a.rules_root:
        base += ["--rules-root", str(a.rules_root)]
    if getattr(a, "log_file_arg", None):
        # 🔴 `=` 로 붙인다 — 값이 `--` 로 시작하면 따로 넘길 때 argparse 가 거절한다
        base += [f"--log-file-arg={a.log_file_arg}"]
    base += ["--via", getattr(a, "via", "direct")]
    # 🔴 형제도 같은 사용량 명령으로 가른다(Q-604) — 형제는 알림 줄 대신 표지 줄을 내고 부모가 한 줄로 모은다
    if getattr(a, "usage_cmd", None):
        base += [f"--usage-cmd={a.usage_cmd}"]
    if getattr(a, "usage_group", None):
        base += [f"--usage-group={a.usage_group}"]
    base += ["--quota-mark"]
    if getattr(a, "full", False):
        base += ["--full"]                 # 🔴 형제도 본 줄 기억을 무시한다(Q-600) — 빠뜨리면 흩은 회차만 증분이 된다
    held = set(getattr(a, "held", None) or [])
    budget = getattr(a, "budget", None)
    start = time.time()
    # 🔴 부모가 띄우기 «전» 에 표지를 한 번 묻는다 (2026-11-27 · [DD-RM-51]<!--r518019415053-->).
    #    검토자 «안» 의 hook 이 바뀐 문서를 여럿 보면 이리 온다 — 종전에는 부모도 형제도 묻지 않아
    #    형제마다 검토자를 새로 부르고 그 검토자의 hook 이 다시 흩었다(2026-11-27 들이기 · 세 문서가 매분 셋씩).
    #    형제는 그대로 묻지 않는다 — 각자 표지를 두므로 서로를 막는다. 사람이 부른 전수(`sweep`)는 묻지 않는다.
    inside = not sweep and reviewing_now(root)
    limit = a.timeout + SIBLING_SLACK

    def one(pair: tuple[int, str]) -> tuple[str, int, str, str | None]:
        i, rel = pair
        if inside:
            keep_failure(a.log, rel, rel, DL.t(REVIEWING_NAME), 0, 0,
                         repo_name(root) if a.log else root.name, key=SKIPPED_KEY,
                         worktree=worktree_name(root) if a.log else "", name=REVIEWING_NAME)
            return rel, 0, reviewing_line(root, rel), None
        # 🔴 띄우기 «전» 에 두 가지를 본다 (W18) — 둘 다 «검토 없이 지나갔다» 로 남긴다([SR-45]).
        #    시간 예산: 도구가 hook 을 끊기 전에 새 물결을 멈춘다. 몫 소진: 남은 형제가 저마다 실패하지 않게.
        if budget is not None and time.time() - start > budget:
            name = BUDGET_NAME
            why = DL.t(name, budget=budget)
        elif a.cmd and quota_until(a.cmd):
            name = "check_surface.fail.quota"
            why = DL.t(name, until=hhmm(quota_until(a.cmd) or 0))
        else:
            name, why = "", None
        if why:
            mark = quota_mark(a.cmd) if name == "check_surface.fail.quota" and a.cmd else {}
            keep_failure(a.log, rel, rel, why, 0, 0, repo_name(root) if a.log else root.name,
                         worktree=worktree_name(root) if a.log else "", name=name,
                         extra={"verdict": mark.get("verdict"), "usage": mark.get("usage")})
            if name == "check_surface.fail.quota":   # 🔴 알림 줄이 세는 «몫 때문에 못 본 문서»(Q-604)
                note_quota(mark.get("verdict", ""), quota_until(a.cmd) or 0, mark.get("usage", ""))
            # 🔴 예산 건너뜀은 «커밋 전에 직접 돌린다» 를 함께 말한다 (2026-11-16 · [DD-RM-17]<!--r286005509756-->) —
            #    상태를 찍지 않아 미커밋이면 다음 회차가 다시 묻지만, 커밋하면 다시 묻지 않는다.
            hint = (DL.t("check_surface.budget_hint", rel=rel)
                    if name == BUDGET_NAME else "")   # 🔴 글이 아니라 이름으로 가른다 — 글은 표시 언어다
            return rel, 0, DL.t("check_surface.passed_unreviewed", why=why, rel=rel) + hint, None
        cmd = [*base, "--file", rel]
        part = f"{a.log}.part{i:03d}" if a.log else None
        # 🔴 부모가 기록하지 않으면 자식도 안 한다 — 자식은 `--log` 가 없으면 기본 자리에 바로 쓴다(`Q-397`)
        cmd += ["--log", part] if part else ["--no-log"]
        # 🔴 형제에도 문서별 상한을 주고, 넘으면 «트리째» 끊는다 (2026-11-27 · [DD-RM-17]<!--r286005509756-->).
        #    형제는 검토자 상한으로 스스로 끝나야 하지만, 그 밖에서 막히면 부모가 끝없이 기다린다.
        try:
            p = run_tree(cmd, timeout=limit)
        except subprocess.TimeoutExpired:
            why = DL.t("check_surface.fail.reviewer_failed", detail=f"시간 초과 — {limit}초에 끊었다")
            keep_failure(part or a.log, rel, rel, why, 0, 0,
                         repo_name(root) if a.log else root.name,
                         worktree=worktree_name(root) if a.log else "",
                         name="check_surface.fail.reviewer_failed")
            return rel, 0, DL.t("check_surface.passed_unreviewed", why=why, rel=rel), part
        return rel, p.returncode, (p.stdout or "") + (p.stderr or ""), part

    jobs = max(1, min(len(files), a.jobs))
    print(DL.t("check_surface.scatter", jobs=jobs))
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        got = list(ex.map(one, enumerate(files)))

    rc = 0
    asked = []
    marks = getattr(a, "via", "direct") == "hook"
    for rel, code, out, _part in got:
        rc |= code
        body = []
        for line in out.splitlines():
            if line.startswith(STATE_MARK):
                # 지적 낸 줄의 키가 탭 뒤에 온다 (`Q-369`) — 자식은 상태를 안 쓴다
                done, _, keys = line[len(STATE_MARK):].strip().partition("\t")
                asked.append((done, set(keys.split())))
            elif line.startswith(QUOTA_MARK):
                # 🔴 형제가 몫 때문에 못 본 문서 — 부모가 회차 끝에 한 줄로 모은다(Q-604)
                parts = line.split("\t")
                if len(parts) >= 4:
                    try:
                        note_quota(parts[1], float(parts[2]), parts[3])
                    except ValueError:
                        pass
            else:
                body.append(line)
        text = chr(10).join(body).rstrip()
        if text:
            print(text)
        if marks:
            print(f"{DOC_MARK}\t{rel}\t{code}")

    # 🔴 상태는 «여기서 한 번» 쓴다 — 물은 것만 표시한다(건너뜀은 rc 로 갈리지 않는다).
    #    hook 이 «미룬» 문서(`--held`)는 쓰지 않는다 — 조정자 AI 세션이 고친 것이 아닌 문서다.
    #    잠금 아래에서 다시 읽어 합친다(W18) — 다른 회차와 겹쳐도 행을 잃지 않는다.
    todo = []
    for rel, flagged in asked:
        layer = None if rel in held else resolve_layer(rel, root)
        if layer:
            todo.append((rel, item_digest(a.rules_root or rules_root(), layer), flagged))
    if todo:
        why = update_state(root, todo)
        print(DL.t("check_surface.state_not_written", why=why) if why
              else DL.t("check_surface.state_updated", count=len(todo)))

    # 🔴 로그 조각을 «차례대로» 이어 붙인다 — 조각을 남기면 다음 회차가 헷갈린다.
    if a.log:
        main_log = Path(a.log)
        with main_log.open("ab") as f:
            for _rel, _code, _out, part in got:
                q = Path(part) if part else None
                if q and q.is_file():
                    f.write(q.read_bytes())
                    q.unlink()
        rotate_log(main_log)
    return rc


def default_log(root: Path) -> Path:
    """`--log` 를 안 준 호출의 기록 파일 — hook 과 같은 자리다([DD-RM-72]<!--r405974970011-->).

    자리는 표면 hook · 답변 측정과 같은 공용 함수(`harness.log_home`)가 정한다 — 사본을 두지 않는다.
    어댑터를 못 읽거나 답이 없으면 루트의 부모다.
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
        import harness as _h
        home = _h.log_home(root)
    except Exception:
        home = None
    return (home or root.parent) / ".surface_answers.jsonl"


def repo_name(root: Path) -> str:
    """기록 행이 밝히는 저장소 이름 — 원래 작업 폴더의 이름이다([DD-RM-72]<!--r405974970011-->).

    🔴 떼어 낸 작업 폴더의 이름이 아니다 — 그 이름이면 한 저장소의 회차가 두 이름으로 갈린다
       (2026-11-12 측정: 표면 기록 6 행이 떼어 낸 폴더 이름을 적었다 · `Q-408`).
    어댑터를 못 읽으면 종전대로 루트 이름이다.
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
        import harness as _h
        orig = _h.original_folder(root)
        if orig is not None:
            return orig.name
    except Exception:
        pass
    return root.name


def worktree_name(root: Path) -> str:
    """떼어 낸 작업 폴더에서 돈 회차면 그 폴더 이름 — 원래 작업 폴더면 빈 값이다 (Q-484 · [DD-RM-72]<!--r405974970011-->).

    🔴 `repo` 칸을 바꾸지 않는다 — 기록은 저장소별로 센다(`Q-408`). 이 값은 «어느 폴더의 회차인가» 만 가른다.
       2026-11-19 측정: 작업자 넷이 떼어 낸 폴더 넷에서 함께 돌았는데 기록이 모두 같은 `repo` 로 남아 못 갈랐다.
    hook 의 `_keep_hook_failure` 가 같은 판정을 한다. 어댑터를 못 읽으면 빈 값이다.
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
        import harness as _h
        orig = _h.original_folder(root)
        if orig is not None and orig.resolve() != root.resolve():
            return root.name
    except Exception:
        pass
    return ""


def call_reviewer(root: Path, cmd: str, prompt: str, timeout: int, log_arg: str | None,
                  usage_cmd: str | None, usage_group: str | None,
                  sleep=time.sleep) -> tuple[bool, str, tuple | None]:
    """검토자를 부른다 — `429` 면 가르고, 일시 거절은 문서별 제한 안에서 물러섰다 다시 부른다 (Q-604).

    돌려주는 셋째 칸은 몫 때문에 못 본 경우의 `(판별, 풀리는 시각, 사용량, 부른 횟수, 로그 꼬리)` — 아니면 `None`.
    🔴 판별은 이 회차에서 «한 번» 만 부른다 — 사용량 명령도 밖을 부르는 장치다(추정).
    🔴 물러섬은 남은 제한 안에서만 — 넘으면 hook 이 끊어 «시간 초과» 로 남고 까닭이 섞인다.
    🔴 쉼 표지는 물러섬을 다 쓴 뒤에만 둔다 — 물러서는 동안 두면 형제가 모두 멈춘다.
    """
    t0 = time.monotonic()
    tries, judged = 0, None
    while True:
        tries += 1
        left = max(1, int(timeout - (time.monotonic() - t0)))
        with reviewing(root):
            ok, out = run_external(cmd.split(), prompt, left, cwd=root, log_arg=log_arg)
        if ok or not isinstance(out, QuotaHit):
            return ok, out, None
        if judged is None:
            judged = classify_quota(usage_cmd, usage_group, out)
        verdict, rest, usage = judged
        if verdict == "transient" and tries <= len(BACKOFF):
            wait = BACKOFF[tries - 1]
            if time.monotonic() - t0 + wait < timeout:
                print(DL.t("check_surface.backoff", wait=wait, tries=tries) + "  " + SKIP_TAG)
                sleep(wait)
                continue
        if verdict == "transient":
            rest = TRANSIENT_REST
        until = mark_quota(cmd, rest, verdict=verdict, usage=usage)
        return False, out, (verdict, until, usage, tries, out.raw)


def run_one(root: Path, rel: str, cmd: str | None, timeout: int, dry: bool,
            log: str | None = None, sweep: bool = False,
            rules: Path | None = None, defer_state: bool = False,
            log_arg: str | None = None, sibling: bool = False,
            usage_cmd: str | None = None, usage_group: str | None = None) -> int:
    layer = resolve_layer(rel, root)
    if not layer:
        print(DL.t("check_surface.not_chain", rel=rel) + "  " + SKIP_TAG)
        return 0
    repo = repo_name(root) if log else root.name   # 기록하지 않으면 git 을 부르지 않는다
    wt = worktree_name(root) if log else ""        # 떼어 낸 작업 폴더의 회차인가 (Q-484)

    # 🔴 «규칙» 은 엔진 위치에서 오고 «대상» 은 `--root` 다 (Phase 20 · 2026-09-01).
    #    종전에는 둘이 같아, `skills/` 가 없는 저장소에서 **예외로 죽었다**.
    #    막지 않는 장치가 예외를 내면 그 자리에서 작업이 선다([SR-27]).
    rules = rules or rules_root()
    skill = skill_file(rules, layer)
    if not skill.is_file():
        # 🔴 조용히 지나가지 않는다 ([SR-45]) — 규칙이 없는 것은 «통과» 가 아니다.
        print(DL.t("check_surface.no_rules", skill=skill, rel=rel))
        keep_failure(log, rel, rel, DL.t("check_surface.fail.no_rule", skill=skill), 0, 0, repo, worktree=wt,
                     name="check_surface.fail.no_rule")
        return 0

    # 🔴 읽기 실패는 «빈 상태» 가 아니다 (W18) — 이 회차는 전부 새것으로 묻되 상태를 쓰지 않는다.
    try:
        state, unreadable = load_state(root), None
    except StateReadError as e:
        state, unreadable = {}, str(e)
        print(DL.t("check_surface.state_unreadable_all_new", error=e, rel=rel))
    digest = item_digest(rules, layer)
    # 🔴 `--full` 은 본 줄 기억을 보지 않는다(Q-600 · [DD-RM-18]<!--r507957193423-->) — 문서 전체가 «안 본 줄» 이다.
    #    `--all` 만으로는 문서를 다 넘겨도 문서마다 «안 본 줄» 만 묻는다. 상태는 끝에 평소처럼 쓴다.
    fresh = new_lines(root, rel, {} if _FULL else state, digest)
    entry = _entry(state, rel)
    if not fresh:
        body = (root / rel).read_text(encoding="utf-8", errors="replace")
        print(DL.t("check_surface.nothing_new", rel=rel)
              + left_note(body, entry, digest, deleted=True) + "  " + SKIP_TAG)
        return 0

    # 🔴 「바뀐 자리」는 «좌표와 무관하게» 보낸다 (Phase 14 · 2026-08-28).
    #    종전에는 `if coord:` 안에 있어 머리글 「이 파일」 행이 없는 문서
    #    (000_SyRS_ai_agent_skills.md 처럼 폴더가 아닌 것)에는 «줄 목록까지» 안 갔다.
    #    그러면 검토자에게 남는 것은 「파일 순서로 최대 3개」뿐이라
    #    방금 고친 뒷부분이 앞선 셋에 밀려 «구조적으로» 안 뜬다.
    coord = section_coord(root, rel)
    # 🔴 읽는 것도 이름을 적는 것도 «깨운 파일» 하나다 ([DD-RM-18]<!--r507957193423-->).
    #    2026-08-30(`Q-169`) 전에는 진입점을 읽어, 폴더가 된 설계는 진입점 174줄만 읽히고
    #    조각 4,980줄이 «검토를 안 받았다» — 이 저장소 사슬 8,669줄의 **57%** 다.
    #    그때 읽을 파일만 `rel` 로 바꾸고 «판정 대상» 이름표는 진입점으로 남겼는데,
    #    «진입점» 행은 진입점이 아닌 문서 «전부» 의 필수 행이라 단일 파일 설계도
    #    `SDD_Top` 으로 올라갔다 — 2026-10-15 에 이름표를 걷었다 (`Q-304`).
    # 🔴 본문을 «실어» 보낸다 (Phase 23) — 검토자가 읽기 도구를 쓰지 않아도 된다.
    #    그 도구는 헤드리스에서 권한을 물을 수 없어 자동 거부된다([SR-45]).
    text = (root / rel).read_text(encoding="utf-8", errors="replace")
    prompt = build_prompt(rules, layer, rel, body=text)
    # 🔴 전수 회차에서는 「바뀐 자리」를 보내지 «않는다» (2026-08-28).
    #    상태를 비우고 돌면 «모든 줄» 이 fresh 라 앞머리만 실리는데,
    #    프롬프트가 「바뀐 자리 먼저」를 말하므로 검토자가 그쪽으로 쏠린다.
    #    증분 회차의 «최근 편집을 먼저» 가 전수에서는 «앞부분을 먼저» 로 뒤집힌다.
    # 🔴 줄 목록은 «이번 편집» 이 있으면 그 줄을 싣는다 (`Q-369` · 2026-11-07) — 물음 집합이 바뀐 첫 회차처럼
    #    새 줄이 편집보다 많으면 파일 순서로 자를 때 앞머리만 가리킨다([SDD_RM §3.11.1]<!--r507957193423--> «규칙이 바뀌면 전부 다시 본다»).
    #    이번 편집이 없으면 파일 순서다 — 커밋한 뒤 직접 부른 회차 · git 이 답하지 못한 회차.
    spot, changed = [], set()
    if not sweep:
        nums = [n for n, _ in fresh]
        edited = edited_lines(root, rel)
        # 🔴 옛 줄을 가르는 집합은 «자르기 전» 이다 (`Q-578` · [DD-RM-18]<!--r507957193423-->) —
        #    상한으로 자른 목록으로 가르면 상한 뒤의 바뀐 줄 위반이 옛 줄로 빠진다.
        whole = [n for n in nums if n in edited] or nums
        changed = set(whole)
        spot = whole[:SPOT_MAX]
    if spot:
        head = f"{coord} — " if coord else ""
        prompt += "\n\n## 이번에 바뀐 자리\n\n" + f"{head}줄 {spot}\n"
        # 🔴 안내 한 줄을 걷었다 (2026-08-30 · `Q-169`) — 읽을 파일이 `rel` 이 되어
        #    줄 번호와 대상이 «같은 파일» 이다. 남겨 두면 없는 어긋남을 경고한다.

    if dry:
        print(prompt)
        return 0
    if not cmd:
        # 🔴 조용히 지나가지 않는다 ([SR-45]).
        print(DL.t("check_surface.no_reviewer", rel=rel, count=len(fresh)))
        keep_failure(log, rel, rel, DL.t("check_surface.fail.no_reviewer"), len(prompt), len(fresh),
                     repo, worktree=wt, name="check_surface.fail.no_reviewer")
        return 0

    # 🔴 검토자 «안» 의 hook 이면 부르지 않는다 (`Q-247` · 2026-09-13) — 사슬을 끊는다.
    #    hook 에는 «조용히» 끝낸다 — 되먹임을 내면 검토자 쪽 Stop hook 이 턴을 늘려 몫을 더 쓴다.
    #    그래도 [SR-45] 대로 «건너뛰었다» 는 로그에 남긴다. 상태는 안 찍으니 다음에 다시 묻는다.
    #    🔴 화면에는 «건너뛴다» 한 줄을 찍는다 (Q-485 · 2026-11-19) — 직접 회차에서 «건너뜀» 과
    #       «돌지 않음» 을 못 갈랐다(기록에만 `skipped` 가 남았다). hook 은 «건너뛴다» 가 든 줄을
    #       사람에게 말하지 않으므로(`surface_check_notice.judge`) 검토자 쪽 턴은 늘지 않는다.
    #    🔴 흩은 형제는 묻지 않는다 — 전수 · `--file` 여럿 · hook 모두(W18 · [DD-RM-51]<!--r518019415053-->).
    #       형제 프로세스가 각자 표지를 두므로 서로를 막게 된다. 겹침은 상태 쓰기 보호가 받는다.
    if not (sweep or sibling) and reviewing_now(root):
        keep_failure(log, rel, rel, DL.t(REVIEWING_NAME),
                     len(prompt), len(fresh), repo, key=SKIPPED_KEY, worktree=wt, name=REVIEWING_NAME)
        print(reviewing_line(root, rel))
        return 0
    # 🔴 몫이 소진 중이면 부르지 않는다 (`Q-247`) — 부르면 Stop 마다 몇 분씩 막힌다.
    until = quota_until(cmd)
    if until:
        why = DL.t("check_surface.fail.quota", until=hhmm(until))
        print(DL.t("check_surface.lines_unreviewed", why=why, rel=rel, count=len(fresh)))
        mark = quota_mark(cmd)
        keep_failure(log, rel, rel, why, len(prompt), len(fresh), repo, worktree=wt,
                     name="check_surface.fail.quota",
                     extra={"verdict": mark.get("verdict"), "usage": mark.get("usage")})
        note_quota(mark.get("verdict", ""), until, mark.get("usage", ""))
        return 0

    ok, out, quota = call_reviewer(root, cmd, prompt, timeout, log_arg, usage_cmd, usage_group)
    if quota:                              # 🔴 몫 때문에 못 봤다 — 쉼 표지가 섰다(Q-604 · [DD-RM-51]<!--r518019415053--> 3)
        verdict, until, usage, tries, raw = quota
        why = DL.t("check_surface.fail.quota_hit", until=hhmm(until),
                   verdict=DL.t(f"check_surface.verdict.{verdict}"))
        print(DL.t("check_surface.lines_unreviewed", why=why, rel=rel, count=len(fresh)))
        keep_failure(log, rel, rel, DL.t("check_surface.fail.reviewer_failed", detail=why),
                     len(prompt), len(fresh), repo, worktree=wt,
                     name="check_surface.fail.reviewer_failed",
                     extra={"verdict": verdict, "usage": usage, "tries": tries, "raw": raw})
        note_quota(verdict, until, usage)
        return 0
    if not ok:
        print(DL.t("check_surface.lines_unreviewed", why=out, rel=rel, count=len(fresh)))
        if out.startswith("시간 초과"):
            print(rerun_hint(root, rel, timeout))
        hint = timeout_hint(out, log_arg)
        if hint:
            print(hint)
        # 🔴 화면에만 두지 «않는다» — 나중에 실패율을 셀 수 있어야 한다([SR-45] · Phase 23)
        keep_failure(log, rel, rel, DL.t("check_surface.fail.reviewer_failed", detail=out), len(prompt), len(fresh),
                     repo, worktree=wt, name="check_surface.fail.reviewer_failed")   # 글은 검토자 출력 그대로
        return 0

    asked = re.findall(r"^([A-Z]\d)\s+\(", prompt, re.M)
    result = verify(root, rel, layer, asked, out)
    # 🔴 «줄» 범위 물음의 옛 줄을 지적에서 뺀다 (`Q-578`) — 전수 회차는 `changed` 가 비어 그대로다.
    result, old, shown = split_old(root, rel, layer, result, out, asked_scopes(prompt), changed)
    bad = [r for r in result if r[1] != "통과"]
    yes = [r for r in result if r[1] == "통과" and r[2] == "Yes"]
    # 🔴 «절» 을 붙여 보인다 — 판정은 줄이고 화면만 접는다 (334차).
    #    종전에는 `통과 + Yes` 가 `[통과] C1 — Yes` 로만 떠 «어디인지» 알 수 없었다.
    smap = section_map(text)
    # 🔴 «읽은 파일» 을 적는다 — 조각이면 「이 파일」 행의 절 좌표를 덧붙인다 (`Q-304`).
    #    종전의 화살표(`A → B`)는 «B 를 판정했다» 로 읽혔으나 B 는 읽지 않은 이름표였다.
    where = f"{rel} ({coord})" if coord else rel
    # 🔴 요약이 지적보다 «먼저» 다 (`Q-210` · 2026-09-05).
    #    아래 지적의 절 좌표는 «깨운 파일»(`rel`) 기준인데, 종전에는 그 이름이 «뒤» 에 와서
    #    읽는 시점에 어느 파일인지 알 수 없었다. 회차가 여럿 이어지면 지적과 파일이 섞인다
    #    (실측 2026-09-05: 네 회차가 한 화면에 나와 좌표를 «판정 대상» 기준으로 오독했다).
    #    🔴 정보가 없던 것이 아니라 «늦게» 왔다 — 순서만 바꾼다.
    found = len(bad) + len(yes)
    tag = ROUND_TAG.format(doc=rel, asked=len(asked), found=found)
    old_count = len({n for ns in old.values() for n in ns})
    if old_count:
        tag = tag[:-1] + OLD_FIELD.format(old=old_count)
    print(DL.t("check_surface.round", where=where, asked=len(asked), found=found)
          + left_note(text, entry, digest) + "  " + tag)
    asks = asked_head_map(prompt)
    if asks:                               # 🔴 무엇을 물었나 — 요약 줄 «바로 아래» 한 줄 (Q-492)
        print(DL.t("check_surface.asked", heads=asked_heads(prompt)))
    for item, grade, why in bad + yes:
        at = fold_sections(shown, item, smap)
        print(f"  [{screen_label(grade)}] {item}{' ' + at if at else ''} — {why}")
    for item, nums in old.items():         # 🔴 옛 줄은 물음마다 한 줄 — «지적» 낱말을 쓰지 않는다 (hook `FINDING_OLD`)
        print(DL.t("check_surface.old_lines", item=item, lines=_lines_text(nums)))
    keep_answer(log, rel, rel, result, out, text, repo, worktree=wt, asks=asks,
                shown=shown, changed=changed, old=old)
    if defer_state:
        # 🔴 전수 fan-off 회차에서는 «부모가» 한 번에 쓴다 (2026-09-10).
        #    자식마다 상태를 통째로 쓰면 «마지막 하나만» 남는다 —
        #    각자 자기 시점에 읽은 것을 되쓰기 때문이다.
        #    표지로 알리고 저장은 넘긴다. 경위: `Works/check_parallelism` Phase D
        keys = " ".join(sorted(answer_flagged(text, shown)))
        print(f"{STATE_MARK} {rel}" + (f"\t{keys}" if keys else ""))
    elif unreadable:
        print(DL.t("check_surface.state_not_written", why=unreadable))
    else:
        why = update_state(root, [(rel, digest, answer_flagged(text, shown))])
        if why:
            print(DL.t("check_surface.state_not_written", why=why))
            keep_failure(log, rel, rel, DL.t("check_surface.fail.state_not_written", detail=why), len(prompt), len(fresh),
                         repo, worktree=wt, name="check_surface.fail.state_not_written")
    return 0


CONFIG = ".surface_check.json"


def reviewer_config(root: Path) -> dict:
    """그 저장소의 검토자 설정 — hook 이 읽는 것과 같은 파일이다([DD-RM-17] 설정 절).

    🔴 깨진 설정을 «없음» 과 같게 다루지 않는다 — hook 의 `load_config` 와 같은 선이다.
       삼키면 «켰다» 고 믿는데 검토가 안 돈다.
    """
    # 🔴 흡수한 module 루트에 없으면 품은 저장소의 것을 쓴다 ([DD-RM-77]<!--r170893669089--> · 2026-11-14) —
    #    hook · `검사 D35` 와 같은 함수다.
    import device_config
    p = device_config.find(root, CONFIG)
    if p is None:
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ValueError(f"{CONFIG} 를 읽지 못했다 — {e}. "
                         "Windows 경로는 «정슬래시» 로 적거나 역슬래시를 두 번 쓴다") from e


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("check_surface.help.description"))
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--file", action="append",
                    help=DL.t("check_surface.help.file"))
    ap.add_argument("--all", action="store_true",
                    help=DL.t("check_surface.help.all"))
    ap.add_argument("--cmd", help=DL.t("check_surface.help.cmd"))
    ap.add_argument("--rules-root", type=Path, default=None,
                    help=DL.t("check_surface.help.rules_root"))
    ap.add_argument("--timeout", type=int, default=REVIEW_TIMEOUT,
                    help=DL.t("check_surface.help.timeout", review_timeout=REVIEW_TIMEOUT))
    ap.add_argument("--log", help=DL.t("check_surface.help.log"))
    ap.add_argument("--no-log", action="store_true",
                    help=DL.t("check_surface.help.no_log"))
    ap.add_argument("--via", choices=VIAS, default="direct",
                    help=DL.t("check_surface.help.via"))
    ap.add_argument("--dry-run", action="store_true", help=DL.t("check_surface.help.dry_run"))
    ap.add_argument("--jobs", type=int, default=None,
                    help=DL.t("check_surface.help.jobs", sweep_jobs=SWEEP_JOBS, full_jobs=FULL_JOBS))
    ap.add_argument("--serial", action="store_true",
                    help=DL.t("check_surface.help.serial"))
    ap.add_argument("--sibling", action="store_true",
                    help=DL.t("check_surface.help.sibling"))
    ap.add_argument("--held", action="append", default=[],
                    help=DL.t("check_surface.help.held"))
    ap.add_argument("--budget", type=int, default=None,
                    help=DL.t("check_surface.help.budget"))
    ap.add_argument("--sweep", action="store_true",
                    help=DL.t("check_surface.help.sweep"))
    ap.add_argument("--defer-state", action="store_true",
                    help=DL.t("check_surface.help.defer_state"))
    ap.add_argument("--log-file-arg",
                    help=DL.t("check_surface.help.log_file_arg"))
    ap.add_argument("--reentry", action="store_true",
                    help=DL.t("check_surface.help.reentry"))
    ap.add_argument("--full", action="store_true",
                    help=DL.t("check_surface.help.full"))
    ap.add_argument("--usage-cmd", help=DL.t("check_surface.help.usage_cmd"))
    ap.add_argument("--usage-group", help=DL.t("check_surface.help.usage_group"))
    ap.add_argument("--quota-mark", action="store_true",
                    help=DL.t("check_surface.help.quota_mark"))
    a = ap.parse_args()
    # 🔴 처음 정리(`--full`)는 평소보다 적게 흩는다 (Q-604 · [DD-RM-18]<!--r507957193423-->) — `--jobs` 가 이긴다
    if a.jobs is None:
        a.jobs = FULL_JOBS if a.full else SWEEP_JOBS
    root = a.root.resolve()
    DL.bind(root)                          # 화면 문장의 표시 언어 — 그 루트의 차례로 한 번 고른다(DD-RM-88)
    global _REENTRY, _VIA, _FULL
    _REENTRY = a.reentry
    _VIA = a.via
    _FULL = a.full
    # 🔴 `--log` 를 안 주면 hook 과 «같은 자리» 에 쓴다 (`Q-397` · 2026-11-12) — 손 검토도 회차다.
    #    종전에는 기록이 없어 사슬 멈춤 보고 전에 손으로 돌린 회차의 지적이 빠졌다.
    #    프롬프트만 내는 `--dry-run` 은 회차가 아니라 쓰지 않는다.
    if a.no_log or a.dry_run:
        a.log = None
    elif not a.log:
        a.log = str(default_log(root))
    # 🔴 손으로 부른 검사기도 hook 과 «같은 설정» 을 읽는다 (`Q-411` · 2026-11-12 · [DD-RM-17] 설정 절).
    #    종전에는 설정을 hook 만 읽어 `--cmd` 없는 손 호출이 늘 «검토자가 설정되지 않았다» 로 건너뛰었다 —
    #    같은 턴에 커밋하는 걸음은 턴 끝 hook 이 못 보므로 그 걸음의 검토가 통째로 빠졌다.
    #    `--cmd` 를 주면 그것이 이긴다 · 프롬프트만 내는 `--dry-run` 은 검토자가 필요 없다.
    if not a.cmd and not a.dry_run:
        try:
            cfg = reviewer_config(root)
        except ValueError as e:
            print(DL.t("check_surface.error", error=e))
            return 2
        a.cmd = cfg.get("cmd") or None
        if not a.log_file_arg and cfg.get("log_file_arg"):
            a.log_file_arg = cfg["log_file_arg"]
        # 🔴 사용량 명령 · 묶음 이름도 설정이 준다(Q-604) — 없으면 «가를 수 없음» 으로 종전 길이다
        if not a.usage_cmd and cfg.get("usage_cmd"):
            a.usage_cmd = cfg["usage_cmd"]
        if not a.usage_group and cfg.get("usage_group"):
            a.usage_group = cfg["usage_group"]
    rc = _dispatch(root, a)
    _speak_quota(a)
    return rc


def _speak_quota(a) -> None:
    """회차 끝 — 몫 때문에 못 본 문서가 있으면 한 줄 (Q-604 · [DD-RM-51]<!--r518019415053--> 6).

    🔴 형제는 표지 줄만 낸다 — 부모가 모아 한 줄로 말한다.
    🔴 hook 회차는 쉼 표지 하나에 한 번 — 살아 있는 동안 Stop 마다 말하면 되풀이가 된다. 직접 회차는 매번.
    """
    if not _QUOTA_HITS:
        return
    if a.quota_mark:
        for verdict, until, usage in _QUOTA_HITS:
            print(f"{QUOTA_MARK}\t{verdict}\t{until}\t{usage}")
        return
    if a.via == "hook" and a.cmd:
        if quota_notified(a.cmd):
            return
        mark_notified(a.cmd)
    print(quota_notice(_QUOTA_HITS))


def _dispatch(root: Path, a) -> int:

    if a.all:
        # 🔴 `check_all` 에 넣지 않는다 — 문서마다 수십 초라
        #    매번 도는 자리에 두면 아무도 안 돌린다([체계 §5.5.4]<!--r179541641369--> «검사를 언제 돌리나»).
        #    규칙이 늘었을 때·새 기계에서 처음일 때 «사람이» 부른다.
        # 🔴 접지 «않는다» (2026-08-30 · `Q-169`) — 2026-08-28 에는 판정 대상으로 접었다.
        #    그때는 «읽을 파일» 도 진입점이라 열네 번이 «같은 프롬프트» 였다.
        #    지금은 조각을 각자 읽으므로 열네 번이 «다른 것» 을 묻는 것이라 되풀이가 아니다.
        #    접은 채로 두면 폴더가 된 설계의 조각 4,980줄이 전수에서 통째로 빠진다.
        files = chain_docs(root)
        print(DL.t("check_surface.sweep", count=len(files)))
        # 🔴 «순차» 로 남기는 자리가 둘이다 (2026-09-10) — `--dry-run` 은 프롬프트를
        #    차례로 읽어야 하고, 파일이 하나면 흩을 것이 없다. `--serial` 은 대조용이다.
        if a.serial or a.dry_run or len(files) < 2:
            rc = 0
            for rel in files:
                rc |= run_one(root, rel, a.cmd, a.timeout, a.dry_run, a.log,
                              sweep=True, rules=a.rules_root, log_arg=a.log_file_arg,
                              usage_cmd=a.usage_cmd, usage_group=a.usage_group)
            return rc
        return sweep_parallel(root, files, a)

    if not a.file:
        print(DL.t("check_surface.need_file"))
        return 2
    # 🔴 문서가 둘 이상이면 흩는다 (W18 · [DD-RM-17]<!--r286005509756-->) — 전수와 한 장치다.
    #    프롬프트만 내는 `--dry-run` 과 대조용 `--serial` 은 차례로 돈다.
    files = list(dict.fromkeys(a.file))
    if len(files) > 1 and not (a.dry_run or a.serial):
        return fan_out(root, files, a)
    rc = 0
    for rel in files:
        code = run_one(root, rel, a.cmd, a.timeout, a.dry_run, a.log,
                       sweep=a.sweep, rules=a.rules_root,
                       defer_state=a.defer_state or rel in a.held,
                       log_arg=a.log_file_arg, sibling=a.sibling,
                       usage_cmd=a.usage_cmd, usage_group=a.usage_group)
        rc |= code
        if a.via == "hook":
            print(f"{DOC_MARK}\t{rel}\t{code}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
