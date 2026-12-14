#!/usr/bin/env python
"""hook `H10` 껍데기 — 사슬 문서를 고쳤으면 표면 검사기를 부른다.

설계: [SDD_RM §3.11]<!--r286005509756--> — `documents/SDD/020_SDD_rule_monitoring/031_hook_doc.md`

🔴 판정 로직이 «없다» — 껍데기다([SDD_RM §1.2]<!--r524799156054-->).
   바뀐 파일을 골라 `check_surface.py` 에 넘기는 것이 전부다.

🔴 «켜고 끄는 스위치» 를 두지 않는다 ([SR-44] · 2026-08-25 정정).
   문서를 고칠 때마다 돌아야 하는데 스위치가 있으면 꺼 둔 채로 굳는다.
   **부를 것이 설정되어 있으면 돈다** — 그것이 유일한 조건이다.
   **예외는 하나다** — 사람이 기간을 정한 실험으로 저장소마다 멈추는 열쇠
   (`.doccheck.json` 의 `surface_review_pause` · [SR-267] · [ADR-0048]<!--r861764277764--> · 2026-12-12).
   멈춘 동안에는 매 턴 멈춤 줄을 내고, 끝 날이 지나도 저절로 켜지지 않는다 — 굳지 않게 하는 장치가 그 줄이다.

   `<root>/.surface_check.json` 에 검토자를 둔다(`.doccheck.json` 선례).

       {"cmd": "…/agy.exe --sandbox --model gemini-4-argon --effort medium",
        "log_file_arg": "--log-file"}

   경로와 몫이 «장치마다» 달라 설정이 필요한 것이지, 켜고 끄려는 것이 아니다.
   `log_file_arg` 는 선택이다 — 있으면 몫 소진을 곧바로 알아챈다(`Q-247`).

🔴 설정이 없어도 «조용히» 넘어가지 않는다 ([SR-45]).
   사슬 문서가 바뀌었는데 부를 것이 없으면 그 사실을 알린다 —
   남기지 않으면 검토를 통과한 편집과 구별되지 않는다.

🔴 막지 않는다([SR-27]) — 어떤 경우에도 `exit 0` 이다.
   막으면 곧 우회되고, 우회가 굳으면 켜 두어도 돌지 않는 장치가 된다.

🔴 «누구의 편집인가» 를 밝힌다 ([SR-45] 이 아니라 [SR-44]의 이웃 — [SR-74] · [SDD_RM §3.12]<!--r249948547057-->).
   작업 트리는 세션끼리 공유라 `git status` 에 **다른 세션의 변경이 섞인다**.
   **거르지 «않는다»** — 거르면 남이 고친 사슬 문서가 검토를 안 받는다([ADR-0027]).
   **확실할 때만 말한다** — 기록이 없거나 잘렸으면 아무 표시도 붙이지 않는다.

🔴 조정자 AI 세션이면 검토는 돌리고 «본 줄» 은 남기지 않는다 ([SR-44] · [DD-RM-24]<!--r249948547057-->).
   그 세션이 편집 도구로 고치지 않은 문서에 `--defer-state` 를 더한다 — 검토 대상은 줄지 않는다.
   저장소 안에 들어간 조정자 AI 세션이 찍은 줄을 작업자 AI 세션의 검토가 건너뛰었다(2026-10-29 실측).
   호출을 못 찾거나 세션 기록을 못 읽으면 이 동작을 하지 않는다 — 그때는 종전대로 찍는다.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
from datetime import date, datetime, timedelta
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402  harness 어댑터 — 되먹임 사상은 [SDD_RM §18.3]<!--r684526218737--> 이 갖는다

# 알림 문장은 표시 언어 사전에서 이름으로 꺼낸다([DD-RM-89]<!--r100471352443-->) — 그 루트의 차례는 `_main` 이 bind 한다.
# 🔴 사전을 못 읽어도 막지 않는다([SR-27]) — 이름 자체를 낸다.
try:
    import display_language as DL  # noqa: E402
except Exception:                                             # noqa: BLE001
    DL = None


def _m(name: str, /, **values: object) -> str:
    """알림 문장 — 못 꺼내면 이름 자체."""
    try:
        return DL.t(name, **values) if DL is not None else name
    except Exception:                                         # noqa: BLE001
        return name


NL = chr(10)                   # 줄 잇기 — 소스에 «진짜 개행» 을 넣지 않는다

CONFIG = ".surface_check.json"
# 매 턴 검토를 한시로 멈추는 열쇠 — 그 저장소 `.doccheck.json` 에 둔다([DD-RM-17]<!--r286005509756--> «저장소가 매 턴 검토를 멈추면»).
PAUSE_KEY = "surface_review_pause"
PAUSE_NAME = "surface.paused"     # 멈춘 턴의 건너뜀 행 까닭 이름(DD-RM-93 이름 꼴)
SKIPPED_KEY = "skipped"           # `check_surface.SKIPPED_KEY` 와 같아야 한다 — 시험이 잰다
PAUSED = ("before", "period", "due")
ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
# 주기 검토의 네 칸 — 멈춤 열쇠 «안» 에 둔다([DD-RM-17]<!--r286005509756--> «멈춘 기간 안에서 주기 회차의 차례와 값의 빈칸을 알린다» · [SR-271]).
CYCLE_KEYS = ("cycle_days", "cycle_start", "threshold_x", "min_lines_n")
CYCLE_HEAD = "Surface cycle:"     # 회차를 마친 커밋의 머리 — 처음 정리의 `Surface sweep:` 과 같은 꼴
GIT_TIMEOUT = 10.0
# 남의 편집 표시(`H10.foreign`) · 조정자 AI 세션이 저장소 안이라는 알림(`H10.leave_repo`)은 사전에 있다.
STATE_MARK = "[표면:물었다]"       # `check_surface.STATE_MARK` 와 같아야 한다 — 시험이 잰다
DOC_MARK = "[표면:문서끝]"         # `check_surface.DOC_MARK` 와 같아야 한다 — 여러 문서 회차의 경계
# 🔴 도구가 명령 hook 을 끊는 초 — `hooks.json` 의 이 hook 줄 `timeout` 과 같은 값이어야 한다(시험이 맞댄다).
#    2026-11-16 `Q-445` · [DD-RM-17]<!--r286005509756--> — 종전에는 `timeout` 을 두지 않아 도구 기본값(600)이었고,
#    예산이 200초라 첫 물결(동시 6)까지만 들었다. 사람의 결정 «(가) 1200초» 로 예산 800초.
HOOK_LIMIT = 1200
HOOK_MARGIN = 10                  # 도구보다 먼저 끝내 «검토 없이 지나갔다» 를 말할 틈
DOC_LIMIT = 390                   # 문서별 제한 기본값 — 설정 `timeout` 이 이긴다
DOC_SLACK = 30                    # 검토자 제한 = 문서별 제한 − 이것 (검사기를 띄우고 거두는 몫)
COORD_SKILL = "doc-coordinate"
# 🔴 슬래시 명령은 사용자 항목의 «머리» 에 온다 — 그 표지를 인용한 글을 호출로 읽지 않는다.
SLASH_CALL = re.compile(
    r"\s*(?:<command-message>[^<]*</command-message>\s*)?"
    r"<command-name>/(?:[^<:/]*:)?" + COORD_SKILL + r"</command-name>"
)

# 🔴 «편집 도구» 만으로는 이 세션의 편집을 다 못 본다 (Phase 22 · 2026-09-01).
#    `session_close_notice` 가 그 사각지대를 이미 적고 있다 — 실측 2026-08-04 에
#    문서 94개가 바뀐 날 그 집합이 본 것은 **8개** 였다. 쉘로 고친 것이 안 잡힌다.
#    그래서 «기록에 없다» 를 «안 고쳤다» 로 읽으면 자기 편집에 남의 것이라는 표가 붙는다.
#    실제로 [SR-74] 첫 회차에 그렇게 났다.
# 🔴 어느 파일을 고쳤는지는 «알아내지 않는다» — 명령 문자열을 해석하면 판정이 되어
#    [SR-28] 을 넘는다. 여기서 묻는 것은 «판정할 수 있나» 뿐이고, 답이 아니면 포기한다.
SHELL_WRITE = re.compile(
    r"(?:^|[\s;|&(])(?:sed\s+-i|tee\s|cp\s|mv\s|rm\s|touch\s|dd\s|patch\s)"
    r"|>>?\s*[^\s|&;>]"                       # 리다이렉트
    r"|<<\s*'?[A-Za-z_]"                        # heredoc — 내용을 볼 수 없다
    r"|python[0-9.]*[^|;]*\s-c\s"
    r"|git\s+(?:checkout|restore|apply|revert|reset|stash)"
    r"|(?:Set|Add|Clear)-Content|Out-File|New-Item|(?:Remove|Copy|Move|Rename)-Item"
)
SHELL_TOOLS = ("Bash", "PowerShell")
# 표면 검토 대상의 폴더 — `MRS` 는 체계 v8.264(2026-10-28)에 더했다. 시험 문서는 받지 않는다.
CHAIN = ("documents/MRS/", "documents/OCD/", "documents/SyRS/", "documents/SDD/")


def _norm(p) -> str:
    """장치별 대소문자·구분자 차이를 지운다. Windows 에서 두 경로가 «같은데 달라» 보인다."""
    return os.path.normcase(str(p)).replace("\\", "/")


def session_edits(payload: dict) -> set[str] | None:
    """이 세션이 «고친» 파일. **판정할 수 없으면 `None`** 이다 ([SR-74]).

    🔴 «못 알아냈다» 와 «안 고쳤다» 를 같게 다루지 않는다.
       같게 다루면 기록이 없는 회차에서 **자기 편집 전부에** 남의 것이라는 표를 붙인다.
       거짓 귀속은 무표기보다 나쁘다 — 자기 것을 남의 것으로 읽고 지나간다([ADR-0027 §5]<!--r119354164857-->).

    🔴 잘린 기록도 `None` 이다 — `_iter_lines` 가 뒤만 읽으므로 「안 고쳤다」가
       «못 본 것» 일 수 있다. 그 갈래를 「남의 것」으로 단정하지 않는다.
    """
    tp = harness.transcript_path(payload)
    if not tp:
        return None
    try:                                   # 같은 `hooks/` 안이다 — 새로 짜지 않는다(작업 원칙 WP-3.7)
        from session_close_notice import edited_paths, is_truncated
    except Exception:                      # noqa: BLE001 — 못 부르면 표시를 포기할 뿐이다
        return None
    t = Path(tp)
    if not t.is_file() or is_truncated(t):
        return None
    if _shell_may_write(t):                # 🔴 쉘로 고쳤을 수 있다 — 「없다」가 근거가 못 된다
        return None
    return {_norm(x) for x in edited_paths(t)}


def _shell_may_write(transcript: Path) -> bool:
    """이 세션이 «편집 도구 밖으로» 파일을 고쳤을 수 있나 ([SR-74] · Phase 22).

    🔴 «고쳤나» 가 아니라 «고쳤을 수 있나» 다. 어느 파일인지는 묻지 않는다 —
       그것을 알아내려면 명령을 해석해야 하고, 그 순간 [SR-28] 을 넘는다.
    """
    try:
        from session_close_notice import _iter_lines
    except Exception:                      # noqa: BLE001 — 못 부르면 «모른다» 쪽으로 떨어진다
        return True
    for line in _iter_lines(transcript):
        if not any(f'"{n}"' in line for n in SHELL_TOOLS):
            continue
        try:
            d = json.loads(line)
        except Exception:                  # noqa: BLE001
            continue
        if d.get("type") != "assistant":
            continue
        for b in d.get("message", {}).get("content", []):
            if not isinstance(b, dict) or b.get("type") != "tool_use":
                continue
            if b.get("name") not in SHELL_TOOLS:
                continue
            if SHELL_WRITE.search(str((b.get("input") or {}).get("command", ""))):
                return True
    return False


def _called_by_name(entry: dict) -> bool:
    """`Skill` 도구로 불렀나 — 🔴 «이름이 같은지» 로 본다.

    입력 전체에서 문자열을 찾으면 `doc-place` 호출의 인자에 든 이름을 호출로 읽는다
    (2026-11-06 실측 · 일하는 세션 하나 · `_called_skill()` 의 수법을 쓰지 않는 까닭이다).
    """
    if entry.get("type") != "assistant":
        return False
    for b in entry.get("message", {}).get("content", []) or []:
        if not isinstance(b, dict) or b.get("type") != "tool_use" or b.get("name") != "Skill":
            continue
        if str((b.get("input") or {}).get("skill", "")).rsplit(":", 1)[-1] == COORD_SKILL:
            return True
    return False


def _called_by_slash(entry: dict) -> bool:
    """사람이 슬래시 명령으로 불렀나 — 도구 호출이 없어 사용자 항목으로만 남는다."""
    if entry.get("type") != "user":
        return False
    try:
        from session_close_notice import is_real_user_turn
    except Exception:                      # noqa: BLE001 — 못 부르면 «부르지 않았다» 로 떨어진다
        return False
    if not is_real_user_turn(entry):       # 도구 결과도 `type: user` 다
        return False
    c = entry.get("message", {}).get("content")
    texts = [c] if isinstance(c, str) else [
        b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text"]
    return any(SLASH_CALL.match(str(t)) for t in texts)


def coordinator_session(payload: dict) -> bool:
    """이 세션이 `doc-coordinate` 를 불렀나 ([DD-RM-24]<!--r249948547057-->).

    🔴 못 읽으면 `False` 다 — 종전 동작으로 떨어진다.
       기록이 커서 뒤쪽만 읽으면 앞의 호출을 놓칠 수 있고, 그때도 같다.
       Codex · Antigravity 전사에는 이 꼴이 없어 그쪽 조정자 AI 세션도 종전대로다.
    """
    tp = harness.transcript_path(payload)
    if not tp:
        return False
    try:
        from session_close_notice import _iter_lines
        for line in _iter_lines(Path(tp)):
            if COORD_SKILL not in line:    # 값싼 선별 — 그 이름이 없는 줄은 파싱하지 않는다
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if isinstance(d, dict) and (_called_by_name(d) or _called_by_slash(d)):
                return True
    except Exception:                      # noqa: BLE001 — 막지 않는다([SR-27])
        return False
    return False


def tool_edits(payload: dict) -> set[str]:
    """편집 도구로 고친 파일 — 🔴 `session_edits()` 와 쓰임이 다르다.

    귀속 표시에서는 «없다» 가 근거가 못 되어 쉘 쓰기가 있으면 `None` 이다.
    여기서는 틀려도 같은 줄을 다시 묻는 값만 들고 줄이 건너뛰는 일은 없다 —
    그리고 표지 세션 여덟 모두 쉘 쓰기 꼴이 있어 `session_edits()` 로는 이 기능이 돌지 않는다
    (2026-11-06 실측).
    """
    tp = harness.transcript_path(payload)
    if not tp:
        return set()
    try:
        from session_close_notice import edited_paths
        return {_norm(x) for x in edited_paths(Path(tp))}
    except Exception:                      # noqa: BLE001 — 못 읽으면 «안 고쳤다» 쪽이다 — 다시 묻는 값뿐이다
        return set()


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
    # 🔴 흡수한 module 루트에 없으면 품은 저장소의 것을 쓴다 ([DD-RM-77]<!--r170893669089--> · 2026-11-14) —
    #    찾는 함수는 검사기 · `검사 D35` 와 «하나» 다(`scripts/device_config.py`).
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
    import device_config  # noqa: E402
    p = device_config.find(root, CONFIG)
    if p is None:
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ValueError(str(e)) from e            # 사람에게 낼 문장은 `_main` 이 사전에서 꺼낸다(`H10.config_broken`)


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
        # 🔴 개명은 `R  옛 -> 새` 다 — «간 자리» 를 본다.
        #    통째로 쓰면 그 문자열이 경로가 되어 검사기가 OSError 로 죽고,
        #    hook 은 «검토 없이 지나갔다» 만 남긴다(2026-09-03 실사고 3건).
        #    `check_all.changed_test_inputs()` 가 같은 꼴을 쓴다(작업 원칙 WP-3.7).
        rel = line[3:].split(" -> ")[-1].strip().strip('"')
        if rel.endswith(".md") and any(rel.startswith(c) for c in CHAIN):
            out.append(rel)
    return out


# 지적이 있다는 표지 — 회차 줄의 언어와 무관한 표지 `findings=N`(N ≥ 1). 건너뜀 · 실패 · 새 줄 없음 줄에는 없다.
# 🔴 문장(«지적 N») 이 아니라 표지로 찾는다 — 문장은 표시 언어를 따라 바뀐다([DD-RM-89]<!--r100471352443--> «다시 찾는 표지»).
#    표지를 달기 전의 한국어 줄도 받는다(`FINDING_OLD`) · 표지 꼴은 `check_surface.ROUND_TAG` 가 정본이다.
FINDING = re.compile(r"\[check_surface:round [^\]]*findings=[1-9]")
FINDING_OLD = re.compile(r"지적 [1-9]")
# 건너뛴 줄의 표지 — `check_surface.SKIP_TAG` · 옛 줄은 «건너뛴다» 낱말로 받는다.
SKIP_TAG = "[check_surface:skip]"
QUOTA_TAG = "[check_surface:quota"   # `check_surface.QUOTA_TAG` 와 같아야 한다 — 시험이 잰다 · 몫 알림 줄(Q-604)
SKIP_OLD = "건너뛴다"


LOG_NAME = ".surface_answers.jsonl"


def log_file(root: Path) -> Path:
    """표면 검토 기록 — 그 저장소 원래 작업 폴더의 부모에 둔다([DD-RM-72]<!--r405974970011-->).

    🔴 `root.parent` 가 아니다 — module 루트면 품은 저장소 «안», 떼어 낸 작업 폴더면 그 모음 폴더였다
       (2026-11-12 측정 · `Q-402` · `Q-408`). 답변 기록(`H5`)과 같은 함수가 자리를 정한다.
    """
    return (harness.log_home(root) or root.parent) / LOG_NAME


def _keep_reentry_failure(root: Path, rel: str, why: str, name: str = "") -> None:
    """재진입 회차에서 검사기가 죽었다 — 말하지 않는 대신 기록에 남긴다([SR-45] · [DD-RM-51]<!--r518019415053--> 5)."""
    _keep_hook_failure(root, rel, why, reentry=True, name=name)


def _keep_hook_failure(root: Path, rel: str, why: str, reentry: bool = False, name: str = "",
                       key: str = "failure") -> None:
    """hook 이 검사기를 거치지 않고 끝낸 회차를 한 행 남긴다 — 검사기의 `keep_failure` 와 같은 꼴이다.

    🔴 검토자 명령이 없는 회차도 여기로 온다 (Q-480 `B60` · 2026-11-19) — 종전에는 사람에게만 말하고
       기록 행이 없어, 직접 부른 회차만 «설정 없음» 으로 셌다([DD-RM-17]<!--r286005509756--> «돌지 못한 회차»).
    🔴 떼어 낸 작업 폴더면 그 이름을 `worktree` 키로 함께 밝힌다 (Q-484 · [DD-RM-72]<!--r405974970011-->) —
       `repo` 는 원래 작업 폴더 이름 그대로다. `check_surface.worktree_name` 과 같은 판정이다.
    """
    try:
        orig = harness.original_folder(root)
        # 🔴 멈춘 턴의 행은 `failure` 가 아니라 `skipped` 다 (Q-600) — 돌지 «못한» 것이 아니라 사람이 멈췄다
        data = {"repo": orig.name if orig else root.name, "judged": rel, "source": rel,
                key: why, "via": "hook",
                "at": datetime.now().isoformat(timespec="seconds")}
        if orig is not None and orig.resolve() != root.resolve():
            data["worktree"] = root.name
        if reentry:
            data["reentry"] = True
        if name:                           # 🔴 까닭 이름 — 검사기의 실패 행과 같은 열쇠(DD-RM-93 · Q-509 3-3)
            data["reason"] = name
        f = log_file(root)
        with f.open("a", encoding="utf-8", newline="") as fh:
            fh.write(json.dumps(data, ensure_ascii=False) + NL)
    except OSError:                        # 막지 않는다([SR-27])
        return
    # 🔴 회전은 검사기의 것을 쓴다 — 검토자 명령이 없는 장치는 Stop 마다 행이 붙는다(`B60`).
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
        import check_surface
        check_surface.rotate_log(f)
    except Exception:                      # noqa: BLE001 — 막지 않는다([SR-27])
        pass


def pause_state(marker_root: Path | None, today: date | None = None) -> tuple[str, str]:
    """멈춤 열쇠를 읽는다 — `(갈래, 값)`. 갈래는 `""`(열쇠 없음) · `before` · `period` · `due` · `broken`.

    설계: [DD-RM-17]<!--r286005509756--> «저장소가 매 턴 검토를 멈추면» · 요구 [SR-267].
    🔴 끝 날이 지나도 `due` 로 남는다 — 저절로 켜지지 않는다. 다시 켜는 것은 사람의 재판정이다.
    🔴 깨진 열쇠는 «멈춤» 으로도 «없음» 으로도 접지 않는다 — `broken` 을 돌려 검토를 돌리고 알린다.
    🔴 표지 파일 자체를 못 읽으면 «열쇠 없음» 이다 — 그 사실은 `check_docs` 가 말한다.
    """
    if marker_root is None:
        return "", ""
    try:
        data = json.loads((marker_root / harness.MARKER).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return "", ""
    if not isinstance(data, dict) or PAUSE_KEY not in data:
        return "", ""
    v = data[PAUSE_KEY]
    if not isinstance(v, dict) or "until" not in v:
        return "broken", json.dumps(v, ensure_ascii=False)[:80]
    until = v["until"]
    if until is None:
        return "before", ""
    if not isinstance(until, str) or not ISO_DATE.fullmatch(until):
        return "broken", json.dumps(until, ensure_ascii=False)[:80]
    try:
        end = date.fromisoformat(until)
    except ValueError:
        return "broken", until
    return ("period" if (today or date.today()) <= end else "due"), until


def pause_line(kind: str, until: str) -> str:
    """멈춤 줄 — 갈래마다 사전 이름이 따로다(값 없는 이름에 값을 넘기지 않는다)."""
    if kind == "before":
        return _m("H10.paused.before", key=PAUSE_KEY)
    if kind == "period":
        return _m("H10.paused.period", until=until)
    return _m("H10.paused.due", until=until)


def _cycle_value_ok(name: str, v: object) -> bool:
    """칸 하나의 꼴 — 수는 `bool` 을 받지 않는다(JSON 의 true 가 1 로 읽히지 않게)."""
    if name == "cycle_start":
        if not isinstance(v, str) or not ISO_DATE.fullmatch(v):
            return False
        try:
            date.fromisoformat(v)
        except ValueError:
            return False
        return True
    if isinstance(v, bool):
        return False
    if name == "threshold_x":
        return isinstance(v, (int, float)) and v >= 0
    return isinstance(v, int) and v > 0                  # cycle_days · min_lines_n


def _git(root: Path, *args: str) -> str | None:
    """git 한 번 — 못 읽으면 `None`(얕은 clone · git 없음 · 저장소 밖)."""
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=GIT_TIMEOUT)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout if r.returncode == 0 else None


def _inside(rel: str, nested: list[str]) -> bool:
    return any(rel == n or rel.startswith(n + "/") for n in nested)


def _names_root(subject: str, name: str) -> bool:
    """머리가 이 루트를 이름으로 드나 — 낱말을 «글자 그대로» 맞춘다(`.` 이 아무 글자나 맞지 않게)."""
    rest = subject[len(CYCLE_HEAD):]
    return name in re.split(r"[\s,;]+", rest.strip())


def last_cycle(root: Path, since: date) -> date | None:
    """`since` 이후 이 문서 루트의 회차를 마친 마지막 커밋 날 — 없거나 못 읽으면 `None`.

    설계: [DD-RM-17]<!--r286005509756--> «한 저장소에 문서 루트가 여럿이면 …».
    🔴 범위는 이 루트 폴더다 — 아래에 다른 문서 루트를 품었으면 그 루트들 «안» 만 바꾼 커밋은 세지 않고,
       머리가 이 루트를 이름(git 맨 위에서 본 경로 · 맨 위는 `.`)으로 들어야 센다.
       module 회차도 품은 루트의 완료 이력을 함께 고치기 때문이다(2026-12-14 `triangle_game` `943e220b`).
    🔴 빈 커밋은 세지 않는다 — 바꾼 파일이 이 루트에 없으면 마친 것이 아니다.
    """
    out = _git(root, "log", f"--since={since.isoformat()} 00:00:00", f"--grep=^{CYCLE_HEAD}",
               "--format=%x1e%cs%x1f%s", "--name-only", "--relative", "--", ".")
    if not out:
        return None
    commits = []
    for block in out.split("\x1e")[1:]:
        lines = [x.strip() for x in block.splitlines()]
        head, files = lines[0], [x for x in lines[1:] if x]
        day, _, subject = head.partition("\x1f")
        if subject.startswith(CYCLE_HEAD) and files:
            commits.append((day, subject, files))
    if not commits:
        return None
    listed = _git(root, "ls-files", "--", ":(glob)**/" + harness.MARKER)
    nested = sorted({str(Path(x).parent.as_posix()) for x in (listed or "").splitlines()
                     if "/" in x.strip()})
    name = "."
    if nested:
        prefix = (_git(root, "rev-parse", "--show-prefix") or "").strip().rstrip("/")
        name = prefix or "."
    for day, subject, files in commits:                  # 새 것부터 온다
        mine = [f for f in files if not _inside(f, nested)]
        if not mine or (nested and not _names_root(subject, name)):
            continue
        try:
            return date.fromisoformat(day)
        except ValueError:
            continue
    return None


def cycle_state(marker_root: Path | None, today: date | None = None) -> tuple[str, dict]:
    """멈춘 기간 안의 주기 갈래 — `(갈래, 값)`. 갈래는 `""` · `unset` · `broken` · `next` · `due`.

    설계: [DD-RM-17]<!--r286005509756--> «멈춘 기간 안에서 주기 회차의 차례와 값의 빈칸을 알린다» · 요구 [SR-271].
    🔴 기간 안(`period`)에서만 부른다 — 처음 정리 전 · 끝 날 뒤 · 깨진 멈춤 열쇠에서는 주기 줄이 없다.
    🔴 칸이 없는 것은 `null` 과 같다. 꼴이 틀린 칸은 «읽지 못했다» 로 알리고 멈춤은 그대로다.
    🔴 밀린 차례는 마지막 차례 날 하나로 접는다 · git 을 못 읽으면 회차가 없는 것으로 본다.
    """
    if marker_root is None:
        return "", {}
    try:
        data = json.loads((marker_root / harness.MARKER).read_text(encoding="utf-8"))
        pause = data[PAUSE_KEY]
    except (OSError, ValueError, KeyError, TypeError):
        return "", {}
    if not isinstance(pause, dict):
        return "", {}
    for k in CYCLE_KEYS:
        v = pause.get(k)
        if v is not None and not _cycle_value_ok(k, v):
            return "broken", {"field": k, "value": json.dumps(v, ensure_ascii=False)[:80]}
    empty = [k for k in CYCLE_KEYS if pause.get(k) is None]
    if empty:
        return "unset", {"names": ", ".join(f"`{k}`" for k in empty)}
    today = today or date.today()
    start, days = date.fromisoformat(pause["cycle_start"]), pause["cycle_days"]
    if today < start:
        return "next", {"date": start.isoformat()}
    due = start + timedelta(days=((today - start).days // days) * days)
    # 찾기는 차례 날 이후로 묶는다 — 매 턴 드는 값은 git 을 한 번 더 띄우는 값이다(설계 잰 값).
    # «마지막 회차» 날이 필요한 차례 턴에만 시작일까지 한 번 더 찾는다.
    if last_cycle(marker_root, due) is not None:
        return "next", {"date": (due + timedelta(days=days)).isoformat()}
    last = last_cycle(marker_root, start)
    return "due", {"date": due.isoformat(), "days": days,
                   "last": last.isoformat() if last else _m("H10.cycle.last_none")}


def cycle_lines(kind: str, value: dict) -> tuple[str, str]:
    """주기 갈래를 `(멈춤 줄 끝에 붙일 것, 따로 낼 줄)` 로 — 다음 차례 날은 줄을 늘리지 않는다."""
    if kind == "next":
        return _m("H10.cycle.next", **value), ""
    if kind == "unset":
        return "", _m("H10.cycle.unset", key=PAUSE_KEY, **value)
    if kind == "broken":
        return "", _m("H10.cycle.broken", **value)
    if kind == "due":
        return "", _m("H10.cycle.due", **value)
    return "", ""


def _paused(root: Path, kind: str, until: str, reentry: bool, h: str, payload: dict) -> int:
    """멈춘 저장소의 턴 — 검토자를 부르지 않고, 상태를 쓰지 않고, 줄 하나를 낸다(Q-600).

    🔴 바뀐 사슬 문서가 있으면 문서마다 건너뜀 행을 남긴다 — [SR-45] 는 멈춘 동안에도 선다.
    🔴 사슬 문서가 바뀐 턴에만 모델에게 되먹인다 — 다른 턴의 줄은 알림이다. 매 턴 되먹이면 턴마다 한 차례 더 돈다.
    🔴 재진입에서는 말하지 않는다 — 앞 Stop 이 이미 말했다. 행은 재진입 표지를 달아 남긴다(기존 `B60` 과 같다).
    """
    docs = changed_chain_docs(root)
    for rel in docs:
        _keep_hook_failure(root, rel, _m(PAUSE_NAME), reentry=reentry, name=PAUSE_NAME, key=SKIPPED_KEY)
    if reentry:
        return harness.silent(harness=h, payload=payload)
    line = pause_line(kind, until)
    if kind == "period":                   # 주기 줄은 기간 안에서만([SR-271])
        tail, own = cycle_lines(*cycle_state(harness.doc_system_root(root)))
        line += tail
        if own:
            line += NL + own
    if docs:
        line += NL + _m("H10.paused.skipped", count=len(docs))
    return harness.feedback(line, block=bool(docs), harness=h, payload=payload)


def run_checker(cmd: list[str], timeout: float) -> subprocess.CompletedProcess:
    """검사기를 부른다 — 시간 상한에서 «트리째» 끊는다 (2026-11-27 · [DD-RM-17]<!--r286005509756-->).

    🔴 `subprocess.run(timeout=…)` 은 검사기만 끊어 그 아래 검토자가 고아로 남았다 —
       몫을 계속 쓰고, 끝나면 자기 Stop hook 으로 검토를 다시 불렀다(2026-11-27 들이기).
    끊는 함수는 검사기의 것을 쓴다(`check_surface.run_tree`) — 두 벌을 두면 한쪽만 고쳐진다.
    검사기를 못 읽으면 종전대로 부른다 — 막지 않는다([SR-27]).
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
        import check_surface
        tree = check_surface.run_tree
    except Exception:                      # noqa: BLE001 — 막지 않는다([SR-27])
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                              encoding="utf-8", errors="replace")
    return tree(cmd, timeout=timeout)


def budget_for(doc_limit: int) -> int:
    """새 물결을 띄울 수 있는 초 — 마지막 물결이 끝날 자리(문서별 제한 하나)를 남긴다 ([DD-RM-17]<!--r286005509756-->)."""
    return max(HOOK_LIMIT - HOOK_MARGIN - doc_limit, 0)


def split_blocks(out: str) -> dict:
    """여러 문서 회차의 출력을 문서별로 — `{rel: (rc, 그 문서의 출력)}`. 표지 뒤에 오는 줄은 다음 문서의 것이다."""
    got, cur = {}, []
    for line in out.splitlines():
        if line.startswith(DOC_MARK):
            parts = line.split("\t")
            if len(parts) >= 3:
                try:
                    code = int(parts[2])
                except ValueError:
                    code = 1
                got[parts[1]] = (code, NL.join(cur))
            cur = []
        else:
            cur.append(line)
    return got


def tail_after_marks(out: str) -> list[str]:
    """마지막 문서 경계 표지 뒤의 줄 — 회차 끝에 한 번 내는 몫 알림 줄이 여기 온다(Q-604)."""
    tail = []
    for line in out.splitlines():
        if line.startswith(DOC_MARK):
            tail = []
        else:
            tail.append(line)
    return [l for l in tail if l.strip()]


def main() -> int:
    """최상위 예외를 받는 껍데기 — 스스로 죽을 때는 `exit 0` 으로 빠진다 (Q-480 `B09` · [DD-RM-01]<!--r711883871262-->).

    🔴 종전에는 설정 읽기 밖의 예외(판정 · harness 부르기)가 traceback 과 0 아닌 종료 코드로 끝났다 —
       막지 않는 장치가 예외로 작업을 멈춘다([SR-27]). 까닭은 stderr 한 줄로 남긴다.
    """
    try:
        return _main()
    except Exception as e:                 # noqa: BLE001
        print(_m("H10.hook_failed", error=e), file=sys.stderr)
        try:
            harness.silent()               # Codex · Antigravity 는 «조용함» 도 JSON 이다
        except Exception:                  # noqa: BLE001
            pass
        return 0


def _main() -> int:
    try:
        raw = sys.stdin.read()    # Stop hook 이 주는 JSON — `transcript_path` 가 여기 있다
    except Exception:             # noqa: BLE001 — stdin 이 없어도 계속한다
        raw = ""
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:             # noqa: BLE001 — 깨진 stdin 은 «표시 없음» 으로 떨어진다
        payload = {}

    h = harness.which(payload)
    # 🔴 같은 Stop 흐름에 «다시» 들어와도 «안 본 줄» 은 검토한다 — 말하는 것은 «지적» 뿐이다
    #    ([DD-RM-51]<!--r518019415053--> 5 · 2026-11-12 고침).
    #    종전(`Q-247` · 2026-09-13)에는 여기서 조용히 끝냈다 — 몫 소진 중 «검토 없이 지나갔다» 가
    #    Stop 마다 되풀이됐기 때문이다. 그런데 되먹임으로 이어진 턴에서 사슬 문서를 고치면 그 턴의
    #    검토가 «돌지도 기록되지도 않고» 빠졌다(2026-11-12 측정 — 설계 층 하나).
    #    건너뜀 · 실패 · 새 줄 없음은 말하지 않고 기록만 남긴다 — 되풀이 고리는 그대로 막힌다.
    #    지적으로 막는 것은 고리가 되지 않는다 — 검토가 돌면 그 줄의 상태가 찍힌다.
    reentry = harness.reentered(payload, harness=h)
    # 🔴 `cwd` 를 곧바로 쓰지 않는다 — Antigravity 는 hook 을 «hooks.json 이 있는 폴더» 에서 돌린다
    root = find_root(Path(harness.project_root(payload) or Path.cwd()))
    # 🔴 `documents/` 이름만으로는 남의 project 를 체계 안으로 읽는다 — 표지를 함께 묻는다([DD-RM-68]<!--r529845604762-->)
    if root is None or harness.doc_system_root(root) is None:
        return harness.silent(harness=h, payload=payload)
    try:                                           # 표시 언어 — 그 project 루트의 차례([DD-RM-88]<!--r640568254027-->)
        if DL is not None:
            DL.bind(root)
    except Exception:                              # noqa: BLE001
        pass
    # 🔴 멈춤 열쇠는 검토자 설정보다 «먼저» 본다 (Q-600 · [SR-267]) — 멈춘 저장소는 검토자가 없어도 멈춤 줄이다.
    pause, until = pause_state(harness.doc_system_root(root))
    if pause in PAUSED:
        return _paused(root, pause, until, reentry, h, payload)
    note = _m("H10.pause_broken", key=PAUSE_KEY, value=until) if pause == "broken" else ""
    try:
        cfg = load_config(root)
    except ValueError as e:
        # 깨진 설정은 «없음» 이 아니다 — 알린다
        return harness.feedback(_m("H10.config_broken", config=CONFIG, error=e), block=True, harness=h, payload=payload)
    docs = changed_chain_docs(root)
    if not docs:
        if note and not reentry:                          # 깨진 멈춤 열쇠는 사슬을 안 고친 턴에도 알린다
            return harness.feedback(note, block=False, harness=h, payload=payload)
        return harness.silent(harness=h, payload=payload)   # 사슬을 안 고쳤다 — 조용한 것이 맞다

    if not cfg.get("cmd"):
        # 🔴 스위치가 아니라 «부를 것이 없다» 는 사실이다 ([SR-45]).
        # 🔴 화면에만 두지 않는다 (Q-480 `B60`) — 문서마다 실패 행을 남겨 «돌지 못한 회차» 로 센다.
        for rel in docs:
            _keep_hook_failure(root, rel, _m("H10.fail.no_reviewer"), reentry=reentry, name="H10.fail.no_reviewer")
        return harness.feedback(NL.join(x for x in (note, _m("H10.no_reviewer", count=len(docs), config=CONFIG)) if x),
                                block=True, harness=h, payload=payload)

    here = Path(__file__).resolve().parent.parent / "scripts" / "check_surface.py"
    mine = session_edits(payload)          # `None` 이면 귀속을 판정하지 않는다([SR-74])
    # 🔴 검토는 그대로 돌리고 «본 줄» 만 막는다 ([DD-RM-24]<!--r249948547057-->).
    coord = coordinator_session(payload)
    own = tool_edits(payload) if coord else set()
    said = []
    log_path = log_file(root)              # 문서마다 git 을 다시 부르지 않는다
    # 🔴 문서별 제한과 검토자 제한은 «한 값에서» 나온다 (W18 · [DD-RM-17]<!--r286005509756-->) —
    #    종전에는 검사기에 제한을 넘기지 않아 검토자 180 · hook 240 이 따로 놀았다.
    doc_limit = int(cfg.get("timeout", DOC_LIMIT))
    base = [sys.executable, str(here), "--root", str(root), "--cmd", cfg["cmd"],
            "--log", str(log_path), "--via", "hook",
            "--timeout", str(max(doc_limit - DOC_SLACK, 30))]
    # 🔴 «어긋난 회차» 의 검토자 원문을 남길 자리를 여기서 계산해 넘긴다 (2026-08-26).
    #    검사기가 작업공간을 알 필요가 없다 — `H5` 의 `--log` 와 같은 방식이다.
    #    저장소 «밖» 이라 커밋 소음이 없다. 자리는 `log_file` 이 정한다([DD-RM-72]<!--r405974970011-->).
    # 🔴 로그 인자는 «설정» 이 준다 (`Q-247` · 2026-09-13) — 도구마다 달라 코드에 박지 않는다.
    #    주면 검사기가 검토자의 로그를 지켜보다 몫 소진(`429`)에서 곧바로 끊는다.
    #    🔴 `=` 로 붙인다 — 값이 `--log-file` 처럼 `--` 로 시작해 따로 넘기면
    #       argparse 가 «옵션» 으로 읽고 거절한다(2026-09-13 실호출에서 드러났다).
    if cfg.get("log_file_arg"):
        base += [f"--log-file-arg={cfg['log_file_arg']}"]
    if reentry:
        base.append("--reentry")
    held_docs = [rel for rel in docs if coord and _norm(root / rel) not in own]
    held = bool(held_docs)

    def judge(rel: str, code: int, out: str, err: str) -> None:
        """한 문서의 결과를 사람에게 낼 말로 — 문서 하나로 부르든 여럿을 흩든 같다."""
        before = len(said)
        # `--defer-state` 의 표지는 전수 fan-out 부모가 읽는 줄이다 — 사람에게 보낼 말이 아니다.
        lines = [l for l in out.splitlines()
                 if l.strip() and SKIP_TAG not in l and SKIP_OLD not in l and not l.startswith(STATE_MARK)
                 and not l.startswith(DOC_MARK)]
        # 🔴 «비정상 종료» 를 삼키지 않는다 (Phase 20 · 2026-09-01).
        #    종전에는 `stdout` 만 읽어, 검사기가 예외로 죽으면 **아무 말이 없었다** —
        #    설정을 둔 사용자에게는 「검토를 통과했다」와 구별되지 않는다([SR-45]).
        #    까닭은 `stderr` 끝줄이 갖는다. 막지는 않는다([SR-27]).
        if code != 0 and not lines:
            last = (err or "").strip().splitlines()[-1:]
            if reentry:                    # 🔴 재진입에서는 말하지 않는다 — 기록만(위 5) · 기록 행은 문서 언어(묶음 3)
                _keep_reentry_failure(root, rel, _m("H10.fail.checker_failed", code=code,
                                                    detail=(last or [_m("H10.no_reason")])[0][:120]),
                                      "H10.fail.checker_failed")   # 이름은 자리로 넘긴다 — 시험의 가짜 함수가 자리 인자만 받는다
                return
            reason = (last[0] if last else _m("H10.no_reason"))[:120]
            said.append(_m("H10.checker_failed", doc=rel, code=code, reason=reason))
            if mine is not None and _norm(root / rel) not in mine:
                said.append(_m("H10.foreign"))
            return
        if reentry and not any(FINDING.search(l) or FINDING_OLD.search(l) for l in lines):
            # 🔴 재진입 — 지적이 아니면 말하지 않는다(검사기가 기록을 남겼다).
            #    다만 몫 알림 줄은 말한다 — 검사기가 쉼 표지 하나에 한 번만 낸다(Q-604 · [DD-RM-51]<!--r518019415053--> 6)
            said.extend(l for l in lines if QUOTA_TAG in l)
            return
        said.extend(lines)
        # 🔴 «거르지» 않고 표시만 붙인다 ([SDD_RM §3.12]<!--r249948547057-->) — 위 검사는 이미 전부 돌았다.
        if mine is not None and len(said) > before and _norm(root / rel) not in mine:
            said.append(_m("H10.foreign"))

    def cannot_call(rel: str, e: Exception) -> None:
        """검사기를 «부르지도» 못했다 — `judge` 의 실패 갈래와 같은 규칙이다.

        🔴 재진입에서는 말하지 않고 기록만 남긴다(위 5) — 종전에는 이 갈래만 재진입에서도 말하고
           기록을 남기지 않았다(2026-11-19 코드 대조 · [DD-RM-51]<!--r518019415053--> 표 5행).
        """
        if reentry:
            _keep_reentry_failure(root, rel, _m("H10.fail.checker_not_called", error=type(e).__name__),
                                  "H10.fail.checker_not_called")
            return
        said.append(_m("H10.checker_uncallable", doc=rel))
        if mine is not None and _norm(root / rel) not in mine:
            said.append(_m("H10.foreign"))

    if len(docs) == 1:
        rel = docs[0]
        cmd = [*base, "--file", rel] + (["--defer-state"] if held_docs else [])
        try:
            r = run_checker(cmd, timeout=doc_limit)
        except (OSError, subprocess.TimeoutExpired) as e:
            cannot_call(rel, e)
        else:
            judge(rel, r.returncode, r.stdout, r.stderr)
    else:
        # 🔴 문서가 둘 이상이면 «한 번에» 넘겨 검사기가 흩는다 (W18 · [DD-RM-17]<!--r286005509756-->).
        #    도구는 명령 hook 을 `HOOK_LIMIT` 초에 끊는다 — 그 안에서 새 물결을 멈추게 예산을 준다.
        #    결과는 문서 경계 표지(`DOC_MARK`)로 나눠 문서마다 위와 같이 다룬다.
        cmd = list(base)
        for rel in docs:
            cmd += ["--file", rel]
        for rel in held_docs:
            cmd += ["--held", rel]
        cmd += ["--budget", str(budget_for(doc_limit))]
        try:
            r = run_checker(cmd, timeout=HOOK_LIMIT - HOOK_MARGIN)
        except (OSError, subprocess.TimeoutExpired) as e:
            for rel in docs:
                cannot_call(rel, e)
        else:
            blocks = split_blocks(r.stdout)
            for rel in docs:
                got = blocks.get(rel)
                if got is None:            # 표지가 없다 — 검사기가 그 문서 전에 죽었다
                    judge(rel, r.returncode or 1, "", r.stderr)
                else:
                    judge(rel, got[0], got[1], r.stderr)
            # 🔴 몫 알림 줄은 회차 끝 — 마지막 문서 경계 «뒤» 에 온다(Q-604). `split_blocks` 는 그 꼬리를 버린다.
            said.extend(l for l in tail_after_marks(r.stdout) if QUOTA_TAG in l)


    if note and said:
        said.insert(0, note)
    elif note and not reentry:
        return harness.feedback(note, block=False, harness=h, payload=payload)
    if said:
        if held:
            said.append(_m("H10.leave_repo"))
        # 🔴 되먹임 «꼴» 이 harness 마다 다르다([SDD_RM §18.3]<!--r684526218737-->) — 직접 찍지 않는다.
        return harness.feedback(NL.join(said), block=True, harness=h, payload=payload)
    return harness.silent(harness=h, payload=payload)


if __name__ == "__main__":
    sys.exit(main())
