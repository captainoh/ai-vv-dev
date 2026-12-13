# -*- coding: utf-8 -*-
"""`검사 D55` — 새 대기열 번호는 «이 저장소가 발급한» 것 다음이다 (SyRS SR-125 · SDD_RM §21).

🔴 [SR-125] 의 검증 첫 줄을 그대로 시험한다 — «밖 저장소의 번호만 담은 문서를 더해도
   다음 번호가 그대로인가». 그것이 2026-09-17 오염 사고의 역이다.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
import message_assert as MA  # noqa: E402 — 지적은 «이름» 으로 단언한다 (DD-RM-90)

LF = chr(10)
SKIPPED = MA.rendered("D55.how_skipped")     # {how} 자리의 값 — 이름으로 꺼낸다
BACK = MA.rendered("D55.how_back")
REISSUE = MA.rendered("D55.reissue")        # {reissue} 자리의 값
NOT_NEXT = "D55.queue_number_not_next"
TWICE = "D55.queue_issued_twice"
ANCHOR = "D55.queue_anchor_reissued"


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=str(root), capture_output=True, check=False)


def _task(rows: str) -> str:
    return LF.join((
        "---", "type: task_queue", "updated: 2026-09-17", "status: reviewed", "---", "",
        "# 대기열", "", "## 1. 진행 중", "", "## 2. 예정", "",
        "| 항목 | 목적 | 차단 요소 |", "|---|---|---|",
    )) + LF + rows + LF + LF + "## 3. 완료" + LF


def _row(n: int, num: str) -> str:
    return f"| [Q-{n}]<!--t{num}--> | 무엇을 한다 | **차단 없음** |"


def _seed(root: Path, rows: str, tag_rows: str = "") -> Path:
    """커밋된 판을 만든다 — «새로 쓴 줄» 판정의 바탕이다. `tag_rows` 를 주면 사전도 함께 커밋한다."""
    docs = root / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    task = docs / "Project_Task.md"
    task.write_bytes(_task(rows).encode("utf-8"))
    if tag_rows:
        (docs / "Tag.md").write_bytes((tag_rows + LF).encode("utf-8"))
    _git(root, "init", "-q")
    _git(root, "config", "user.email", "t@t")
    _git(root, "config", "user.name", "t")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "seed")
    return task


def _run(root: Path):
    return C.check_queue_issue(root, root / "documents")


def _add(task: Path, row: str) -> None:
    s = task.read_bytes().decode("utf-8")
    i = s.rindex("## 3. 완료")
    task.write_bytes((s[:i] + row + LF + LF + s[i:]).encode("utf-8"))


BASE = _row(10, "111111111111") + LF + _row(11, "222222222222")


def test_발급한_것_다음이면_조용하다(tmp_path):
    task = _seed(tmp_path, BASE)
    _add(task, _row(12, "333333333333"))
    assert _run(tmp_path) == []


def test_건너뛴_번호는_뜬다(tmp_path):
    task = _seed(tmp_path, BASE)
    _add(task, _row(257, "333333333333"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].code == "D55"
    assert out[0].name == NOT_NEXT and SKIPPED in out[0].message and "Q-11" in out[0].message


def test_되돌아간_번호도_뜬다(tmp_path):
    task = _seed(tmp_path, BASE)
    _add(task, _row(3, "333333333333"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == NOT_NEXT and BACK in out[0].message


def test_이미_적혀_있던_번호에서는_침묵한다(tmp_path):
    """소급하지 않는다 — 그때의 사실이다(작업 원칙 WP-21)."""
    _seed(tmp_path, _row(10, "111111111111") + LF + _row(99, "222222222222"))
    assert _run(tmp_path) == []


def test_밖_저장소의_맨_번호는_최대를_올리지_않는다(tmp_path):
    """[SR-125] 의 검증 첫 줄 — 그것이 2026-09-17 사고의 원인이다."""
    task = _seed(tmp_path, BASE)
    (tmp_path / "documents" / "transfer.md").write_bytes(
        ("밖 저장소로 이관했다 — 그쪽 Q-999 가 받는다." + LF).encode("utf-8"))
    _add(task, _row(12, "333333333333"))
    assert _run(tmp_path) == []          # 맨 번호 Q-999 를 세었다면 여기서 뜬다


def test_git_이_답하지_못하면_판정하지_않는다(tmp_path):
    docs = tmp_path / "documents"
    docs.mkdir(parents=True)
    (docs / "Project_Task.md").write_bytes(_task(_row(500, "111111111111")).encode("utf-8"))
    assert _run(tmp_path) == []          # git 저장소가 아니다


def test_대기열_파일이_없으면_조용하다(tmp_path):
    (tmp_path / "documents").mkdir(parents=True)
    assert _run(tmp_path) == []


# ── 한 변경에서 여럿을 낸다 (Q-276 · SDD_RM §21.3) ─────────────────────────────
def test_한_변경에서_이어_낸_번호는_받는다(tmp_path):
    """★ Q-276 — 두 항목을 한 변경으로 더하자 둘째가 «건너뛰었다» 로 울었다(2026-09-22 실물)."""
    task = _seed(tmp_path, BASE)
    _add(task, _row(12, "333333333333"))
    _add(task, _row(13, "444444444444"))
    assert _run(tmp_path) == []


def test_이어지다_끊기면_빈틈부터_운다(tmp_path):
    task = _seed(tmp_path, BASE)
    _add(task, _row(12, "333333333333"))
    _add(task, _row(14, "444444444444"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == NOT_NEXT
    assert "Q-14 " in out[0].message and SKIPPED in out[0].message
    assert "`Q-13`" in out[0].note                 # 안내는 «받은 것 다음» 이다 — 12 가 아니다


def test_줄_순서가_거꾸로여도_이어지면_받는다(tmp_path):
    """표 안의 순서는 `검사 W8` 의 몫이다 — 이 검사는 발급 최대와의 이어짐만 본다."""
    task = _seed(tmp_path, BASE)
    _add(task, _row(13, "444444444444"))
    _add(task, _row(12, "333333333333"))
    assert _run(tmp_path) == []


def test_되돌아간_번호가_뒤의_정상_번호를_막지_않는다(tmp_path):
    """🔴 정렬에 되돌아간 번호를 넣으면 맨 앞에 와서 뒤를 전부 빈틈으로 막는다."""
    task = _seed(tmp_path, BASE)
    _add(task, _row(3, "555555555555"))
    _add(task, _row(12, "333333333333"))
    _add(task, _row(13, "444444444444"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == NOT_NEXT
    assert "Q-3 " in out[0].message and BACK in out[0].message


def test_같은_번호를_두_줄에_쓰면_둘째가_운다(tmp_path):
    """★ Q-277 — 이어짐 판정이 번호를 집합으로 다뤄 중복을 함께 받았다(SDD_RM §21.3).

    닻이 다른 경우다 — 번호를 두 번 발급받은 꼴. `검사 D15` 는 «별명 겹침» 으로 보지만
    경고 기준선이 흡수해 요약이 조용했다(2026-09-25 실측).
    """
    task = _seed(tmp_path, BASE)
    _add(task, _row(12, "333333333333"))
    _add(task, _row(12, "444444444444"))
    out = _run(tmp_path)
    assert len(out) == 1 and "Q-12 " in out[0].message and out[0].name == TWICE
    first = next(i for i, l in enumerate(task.read_text(encoding="utf-8").splitlines(), 1)
                 if "333333333333" in l)
    assert out[0].line == first + 2                 # 둘째 줄이 운다 — 처음 줄은 이어짐 판정이 받는다
    assert MA.rendered("D55.was_line", at=first) in out[0].message   # 먼저 쓴 줄을 함께 알린다
    assert "`Q-13`" in out[0].note


def test_닻까지_같은_두_줄도_둘째가_운다(tmp_path):
    """복사해 붙인 꼴 — 줄 글자가 같아도 «새로 쓴 줄» 은 둘이다."""
    task = _seed(tmp_path, BASE)
    _add(task, _row(12, "333333333333"))
    _add(task, _row(12, "333333333333"))
    out = _run(tmp_path)
    assert len(out) == 1 and "Q-12 " in out[0].message and out[0].name == TWICE


def test_중복이_이어짐을_막지_않는다(tmp_path):
    """12 · 12 · 13 — 둘째 12 만 운다. 13 은 이어진 번호로 받는다."""
    task = _seed(tmp_path, BASE)
    _add(task, _row(12, "333333333333"))
    _add(task, _row(12, "444444444444"))
    _add(task, _row(13, "555555555555"))
    out = _run(tmp_path)
    assert len(out) == 1 and "Q-12 " in out[0].message and out[0].name == TWICE


def test_셋_중복은_둘째와_셋째가_운다(tmp_path):
    task = _seed(tmp_path, BASE)
    for num in ("333333333333", "444444444444", "555555555555"):
        _add(task, _row(12, num))
    out = _run(tmp_path)
    assert len(out) == 2 and all(f.name == TWICE for f in out)


def test_되돌아간_번호의_중복은_겹쳐_울리지_않는다(tmp_path):
    """발급 최대 이하는 이미 줄마다 «되돌아갔다» 로 운다 — 중복으로 한 번 더 울리지 않는다."""
    task = _seed(tmp_path, BASE)
    _add(task, _row(3, "333333333333"))
    _add(task, _row(3, "444444444444"))
    out = _run(tmp_path)
    assert len(out) == 2 and all(f.name == NOT_NEXT and BACK in f.message for f in out)


def _next_queue(root: Path) -> int:
    """발급 입구(`gen_tags.py --next-queue`)가 답한 다음 번호 — 사람이 부르는 그대로 부른다."""
    r = subprocess.run(
        [sys.executable, str(Path(__file__).resolve().parent.parent / "scripts" / "gen_tags.py"),
         "--root", str(root), "--next-queue"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    m = re.search(r"다음 번호 Q-(\d+)", r.stdout)
    assert m, r.stdout + r.stderr
    return int(m.group(1))


def test_seed_는_표시_언어가_영어여도_다음_번호를_읽는다(tmp_path):
    """seed 가 발급 도구의 답을 같은 사전 이름에서 지은 꼴로 읽는다 — 문장을 글자로 박지 않는다(DD-RM-89)."""
    import seed_docs as SD  # noqa: PLC0415
    _seed(tmp_path, BASE)
    (tmp_path / ".doccheck.json").write_bytes(b'{"display_language": "en"}')
    assert SD.next_queue(tmp_path) == 12


def test_발급_도구가_차례로_답한_번호는_검사가_받는다(tmp_path):
    """★ 두 입구의 불변식 — `--next-queue` 가 답한 번호를 차례로 적으면 D55 는 조용하다.

    🔴 Q-276 의 본질은 한 검사의 판정이 아니라 **두 도구의 기준 차이**였다 —
       발급 도구는 작업 트리를, 이 검사는 커밋된 판을 읽는다. 한쪽만 재면 다음에 또 갈린다.
    """
    task = _seed(tmp_path, BASE)
    got = []
    for num in ("333333333333", "444444444444"):
        n = _next_queue(tmp_path)
        got.append(n)
        _add(task, _row(n, num))
    assert got == [12, 13]                          # 도구가 작업 트리를 읽어 차례로 답했다
    assert _run(tmp_path) == []


# ── 같은 변경에서 발급하고 닫은 번호 (Q-291 · SDD_RM §21.3) ───────────────────────
def _dict_row(alias: str, num: str) -> str:
    """사전 한 행 — 생성기가 쓰는 형식 그대로다(경로 칸이 링크다)."""
    return f"| {alias} | `{num}` | {alias} |  | 수동 | [e.md](Project_Task/e.md) | (파일) | 1 |"


def _dict(root: Path, *rows: tuple[str, str]) -> Path:
    """작업 트리의 사전을 쓴다 — 생성기를 돌린 뒤의 모습이다."""
    p = root / "documents" / "Tag.md"
    p.write_bytes((LF.join(_dict_row(a, n) for a, n in rows) + LF).encode("utf-8"))
    return p


def _drop(task: Path, num: str) -> None:
    """그 닻의 예정 표 행을 지운다 — 항목을 닫은 꼴이다."""
    s = task.read_bytes().decode("utf-8")
    task.write_bytes(LF.join(l for l in s.split(LF) if num not in l).encode("utf-8"))


def _line_of(path: Path, needle: str) -> int:
    return next(i for i, l in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
                if needle in l)


BASE_DICT = (("Q-10", "111111111111"), ("Q-11", "222222222222"))


def test_같은_변경에서_닫은_번호_다음은_조용하다(tmp_path):
    """★ Q-291 원문 — `Q-12` 를 발급하고 닫은 변경에서 낸 `Q-13`·`Q-14` 가 «건너뛰었다» 로 울었다."""
    task = _seed(tmp_path, BASE)
    _dict(tmp_path, *BASE_DICT, ("Q-12", "333333333333"),
          ("Q-13", "444444444444"), ("Q-14", "555555555555"))
    _add(task, _row(13, "444444444444"))
    _add(task, _row(14, "555555555555"))
    assert _run(tmp_path) == []


def test_새_줄의_사전_행은_빈틈을_메우지_않는다(tmp_path):
    """🔴 실마리를 그대로 쓰면 깨지는 자리 — 생성기를 돌린 뒤의 사전에는 새 줄의 행도 있다.

    작업 트리의 번호를 발급 최대에 넣으면 `Q-14` 가 «이미 발급됨» 이 되어 아무도 울지 않는다.
    """
    task = _seed(tmp_path, BASE)
    _dict(tmp_path, *BASE_DICT, ("Q-12", "333333333333"), ("Q-14", "555555555555"))
    _add(task, _row(12, "333333333333"))
    _add(task, _row(14, "555555555555"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == NOT_NEXT
    assert "Q-14 " in out[0].message and SKIPPED in out[0].message
    assert out[0].path.endswith("Project_Task.md")


def test_닫은_번호가_건너뛰면_사전_행에서_운다(tmp_path):
    """미탐 — 닫은 번호 자체가 틀렸으면 종전에는 아무도 울지 않았다."""
    _seed(tmp_path, BASE)
    tag = _dict(tmp_path, *BASE_DICT, ("Q-50", "333333333333"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].code == "D55"
    assert out[0].name == "D55.closed_queue_not_next"
    assert "Q-50 " in out[0].message and SKIPPED in out[0].message
    assert out[0].path.endswith("Tag.md")
    assert out[0].line == _line_of(tag, "333333333333")
    assert "`Q-12`" in out[0].note


def test_닫은_번호가_건너뛰면_뒤의_새_줄도_운다(tmp_path):
    """두 입구가 «다음» 을 다르게 말하던 자리 — 안내는 둘 다 `Q-12` 다."""
    task = _seed(tmp_path, BASE)
    _dict(tmp_path, *BASE_DICT, ("Q-50", "333333333333"), ("Q-51", "444444444444"))
    _add(task, _row(51, "444444444444"))
    out = _run(tmp_path)
    assert sorted(f.path.rsplit("/", 1)[-1] for f in out) == ["Project_Task.md", "Tag.md"]
    assert {f.name for f in out} == {NOT_NEXT, "D55.closed_queue_not_next"}
    assert all(SKIPPED in f.message and "`Q-12`" in f.note for f in out)


def test_이미_쓴_번호를_닫으면_이미_발급된_번호에_새_닻(tmp_path):
    """옛 `Q-5` 와 새 닻이 한 번호를 나눠 가진다 — 번호로 견주면 «이미 발급됨» 에 묻힌다.

    `Q-5` 는 커밋된 판에 있던 번호라 «되돌아갔다» 가 아니다 (Q-293 · SDD_RM §21.3).
    """
    _seed(tmp_path, BASE, LF.join(_dict_row(a, n) for a, n in
                                  (("Q-5", "999999999999"),) + BASE_DICT))
    tag = _dict(tmp_path, ("Q-5", "999999999999"), *BASE_DICT, ("Q-5", "333333333333"))
    out = _run(tmp_path)
    assert len(out) == 1 and "Q-5 " in out[0].message
    assert out[0].name == "D55.closed_queue_reissued"
    assert REISSUE in out[0].message and BACK not in out[0].message
    assert out[0].line == _line_of(tag, "333333333333")


def test_닫은_번호와_새_줄이_같은_번호면_새_줄이_운다(tmp_path):
    """닫은 쪽은 완료 항목·색인이 이미 그 번호를 쓴다 — 번호만 바꾸면 되는 쪽이 운다."""
    task = _seed(tmp_path, BASE)
    tag = _dict(tmp_path, *BASE_DICT, ("Q-12", "333333333333"), ("Q-12", "444444444444"))
    _add(task, _row(12, "444444444444"))
    out = _run(tmp_path)
    assert len(out) == 1 and "Q-12 " in out[0].message and out[0].name == TWICE
    assert out[0].path.endswith("Project_Task.md")
    assert MA.rendered("D55.was_closed", at=_line_of(tag, '333333333333')) in out[0].message


def test_닫은_번호끼리_같으면_둘째_사전_행이_운다(tmp_path):
    _seed(tmp_path, BASE)
    tag = _dict(tmp_path, *BASE_DICT, ("Q-12", "333333333333"), ("Q-12", "444444444444"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == "D55.closed_queue_issued_twice"
    assert out[0].line == _line_of(tag, "444444444444")


def test_승계한_닻은_조용하다(tmp_path):
    """정상 마감 — 커밋된 판의 예정 표에 있던 닻이 완료 항목으로 옮겨 갔다."""
    task = _seed(tmp_path, BASE)
    _drop(task, "222222222222")
    _dict(tmp_path, *BASE_DICT)
    assert _run(tmp_path) == []


def test_승계하지_않고_닻을_새로_뽑아_닫으면_이미_발급된_번호에_새_닻(tmp_path):
    """규격이 금한 것 — 새로 뽑으면 그 번호를 가리키던 참조가 전부 죽는다.

    번호는 그대로이므로 «되돌아갔다» 는 틀린 말이다 (Q-293 · SDD_RM §21.3).
    """
    task = _seed(tmp_path, BASE)
    _drop(task, "222222222222")
    tag = _dict(tmp_path, ("Q-10", "111111111111"), ("Q-11", "333333333333"))
    out = _run(tmp_path)
    assert len(out) == 1 and "Q-11 " in out[0].message
    assert out[0].name == "D55.closed_queue_reissued"
    assert REISSUE in out[0].message and BACK not in out[0].message
    assert "`tag:`" in out[0].note                  # 승계를 빠뜨린 경우의 고치는 길
    assert out[0].line == _line_of(tag, "333333333333")


def test_옛_닻에_뒤늦게_Q_번호를_적어도_조용하다(tmp_path):
    """닫을 때 빠뜨린 사람 칸을 나중에 채운 것 — 닻이 커밋된 판에 있었으므로 새 발급이 아니다."""
    _seed(tmp_path, BASE, LF.join(_dict_row(a, n) for a, n in
                                  (("entry_x", "888888888888"),) + BASE_DICT))
    _dict(tmp_path, ("Q-9", "888888888888"), *BASE_DICT)
    assert _run(tmp_path) == []


def test_사전을_읽는_법은_두_입구가_한_벌이다():
    """[SDD_RM §21] 첫머리 — 행을 가르는 규칙이 둘이면 한 입구만 «발급됨» 으로 세는 행이 생긴다.

    2026-10-08 재현에서 경로 링크가 없는 행을 검사 입구만 읽었다.
    """
    import gen_tags as G
    assert G.DICT_FULL is C.DICT_FULL
    assert G.QUEUE_ALIAS is C.QUEUE_ALIAS


def test_발급하고_닫은_뒤_다시_발급해도_검사가_받는다(tmp_path):
    """★ 두 입구의 불변식을 «닫기» 까지 넓힌다 — 조회가 답한 번호를 차례로 적으면 검사는 조용하다."""
    task = _seed(tmp_path, BASE)
    n1 = _next_queue(tmp_path)
    _add(task, _row(n1, "333333333333"))
    _drop(task, "333333333333")                     # 같은 변경에서 닫았다
    _dict(tmp_path, *BASE_DICT, (f"Q-{n1}", "333333333333"))
    n2 = _next_queue(tmp_path)
    _add(task, _row(n2, "444444444444"))
    assert (n1, n2) == (12, 13)
    assert _run(tmp_path) == []


# ── 새로 쓴 줄도 «닻» 으로 가른다 (Q-293 · SDD_RM §21.3) ──────────────────────────
def _replace(task: Path, old: str, new: str) -> None:
    s = task.read_bytes().decode("utf-8")
    assert old in s
    task.write_bytes(s.replace(old, new).encode("utf-8"))


def test_이미_발급된_번호를_새_닻으로_새_줄에_쓰면_운다(tmp_path):
    """★ Q-293 원문 — 종전에는 «발급 번호에 없나» 로 걸러 이 줄이 판정에서 빠졌다(0건)."""
    task = _seed(tmp_path, BASE)
    _add(task, _row(10, "777777777777"))
    out = _run(tmp_path)
    assert len(out) == 1 and "Q-10 " in out[0].message
    assert out[0].name == ANCHOR and REISSUE in out[0].message
    assert out[0].path.endswith("Project_Task.md")
    assert out[0].line == _line_of(task, "777777777777")
    assert "`Q-12`" in out[0].note                  # 두 갈래의 고치는 길을 다 준다
    assert out[0].note == MA.rendered("D55.queue_anchor_reissued_fix", nxt=12)


def test_발급된_적_없는_작은_번호는_여전히_되돌아갔다(tmp_path):
    """두 문구를 가르는 경계 — 커밋된 판에 «없던» 번호는 «되돌아갔다» 다."""
    task = _seed(tmp_path, BASE)
    _add(task, _row(3, "777777777777"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == NOT_NEXT and BACK in out[0].message
    assert REISSUE not in out[0].message


def test_옛_행의_글만_고치면_조용하다(tmp_path):
    """닻이 같으면 새 발급이 아니다 — 고쳐 쓴 줄은 «새로 쓴 줄» 이지만 판정에서 빠진다."""
    task = _seed(tmp_path, BASE)
    _replace(task, "| [Q-11]<!--t222222222222--> | 무엇을 한다 |",
             "| [Q-11]<!--t222222222222--> | 무엇을 다르게 한다 |")
    assert _run(tmp_path) == []


def test_옛_행의_닻을_바꾸면_이미_발급된_번호에_새_닻(tmp_path):
    """닻 수정 — 2026-10-08 측정에서 이 기준이 더 잡은 유일한 1건의 꼴이다.

    번호를 지어낸 것과 같은 얼굴이라 기계는 못 가른다 — 경고에서 빼지 않는다.
    """
    task = _seed(tmp_path, BASE)
    _replace(task, "<!--t222222222222-->", "<!--t999999999999-->")
    out = _run(tmp_path)
    assert len(out) == 1 and "Q-11 " in out[0].message
    assert out[0].name == ANCHOR and REISSUE in out[0].message


def test_옛_행의_번호를_바꾸면_종전처럼_판정한다(tmp_path):
    """닻은 같고 번호만 바꾼 줄 — 닻 기준으로 «넓혔지» 좁히지 않았다. 종전 판정이 그대로 선다."""
    task = _seed(tmp_path, BASE)
    _replace(task, "[Q-11]<!--t222222222222-->", "[Q-50]<!--t222222222222-->")
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == NOT_NEXT
    assert "Q-50 " in out[0].message and SKIPPED in out[0].message


# ── 번호 장부가 발급한 작은 번호 (Q-449 · SDD_RM §21.3 · DD-RM-79) ─────────────────────
#    병렬 묶음이 발급 차례와 다르게 들어오면 앞 번호가 발급 최대 이하로 보인다(2026-11-15 규정 회차).

def _ledger(root: Path, *nums: int) -> None:
    """장부의 커밋 전 발급 — `number_ledger.ledger_queue_numbers` 가 읽는 자리(원래 작업 폴더 = 이 저장소)."""
    d = root / ".ledger" / "pending" / "root"
    d.mkdir(parents=True, exist_ok=True)
    for n in nums:
        (d / f"Q-{n}.json").write_bytes(('{"alias": "Q-%d", "branch": "w1"}' % n).encode("utf-8"))


LATE = BASE + LF + _row(15, "555555555555")        # 뒤 번호 Q-15 가 먼저 들어왔다 — 발급 최대 15


def test_장부가_발급한_작은_번호는_발급됨이다(tmp_path):
    """★ Q-449 재현 S2 — 앞 번호 넷이 «되돌아갔다» 로 울었다."""
    task = _seed(tmp_path, LATE)
    _ledger(tmp_path, 12, 13, 14, 15)
    for n, num in ((12, "612121212121"), (13, "613131313131"), (14, "614141414141")):
        _add(task, _row(n, num))
    assert _run(tmp_path) == []


def test_장부에_없는_작은_번호는_여전히_되돌아갔다(tmp_path):
    """★ Q-449 재현 S3 — 장부가 받는 것은 장부 번호뿐이다."""
    task = _seed(tmp_path, LATE)
    _ledger(tmp_path, 12)
    _add(task, _row(12, "612121212121"))
    _add(task, _row(13, "613131313131"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == NOT_NEXT
    assert "Q-13 " in out[0].message and BACK in out[0].message


def test_장부가_발급한_작은_번호를_두_줄에_쓰면_둘째가_운다(tmp_path):
    """«발급됨» 으로 받는 대신 중복 셈에 든다 — 둘 다 조용하면 한 번호를 두 항목이 나눠 가진다."""
    task = _seed(tmp_path, LATE)
    _ledger(tmp_path, 12)
    _add(task, _row(12, "612121212121"))
    _add(task, _row(12, "699999999999"))
    out = _run(tmp_path)
    assert len(out) == 1 and "Q-12 " in out[0].message and out[0].name == TWICE


def test_같은_변경에서_닫은_장부_번호는_조용하다(tmp_path):
    """닫은 번호도 판정이 같다 — 사전에만 남은 장부 번호."""
    _seed(tmp_path, LATE)
    _ledger(tmp_path, 12)
    _dict(tmp_path, *BASE_DICT, ("Q-15", "555555555555"), ("Q-12", "612121212121"))
    assert _run(tmp_path) == []


def test_이미_들어간_장부_번호에_새_닻은_그대로_운다(tmp_path):
    """커밋된 판에 있던 번호는 장부에 있어도 «이미 발급된 번호에 새 닻» 이다."""
    task = _seed(tmp_path, LATE)
    _ledger(tmp_path, 11)
    _add(task, _row(11, "611111111111"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == ANCHOR and REISSUE in out[0].message


# ── Q-607 — 착수 커밋이 먼저 걷은 예정 행의 닻을 닫기가 이어받는다 ([SDD_RM §21.3] · 2026-12-13) ──
#   병렬 묶음은 착수 커밋에서 예정 행을 지운다 — 닫기 때 커밋된 판에는 그 닻이 없고 이력에만 남는다.
#   `md_to_video` 묶음 «가» 가 `Q-225` 를 닫을 때 «되돌아갔다» 로 울었다.

KICK = BASE + LF + _row(12, "333333333333")
KICK_DICT = BASE_DICT + (("Q-12", "333333333333"),)
CLOSED_NOT_NEXT = "D55.closed_queue_not_next"


def _kickoff(root: Path) -> Path:
    """발급 최대 `Q-12` 인 저장소에서 착수 커밋이 `Q-10` 예정 행을 걷고 사전을 다시 만든다."""
    task = _seed(root, KICK, LF.join(_dict_row(a, n) for a, n in KICK_DICT))
    _drop(task, "111111111111")
    _dict(root, *KICK_DICT[1:])
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "kickoff")
    return task


def test_착수에서_걷은_닻을_닫기가_이어받으면_조용하다(tmp_path):
    """★ Q-607 재현(계획서 2.2) — 사전에 다시 생긴 `Q-10` 행이 «되돌아갔다» 로 울었다."""
    _kickoff(tmp_path)
    _dict(tmp_path, *KICK_DICT)
    assert _run(tmp_path) == []


def test_착수에서_걷은_행을_같은_번호_같은_닻으로_다시_쓰면_조용하다(tmp_path):
    """부분 완료 — 걷은 예정 행을 닫기에서 갱신해 남기는 길도 같은 원인이다."""
    task = _kickoff(tmp_path)
    _add(task, _row(10, "111111111111"))
    assert _run(tmp_path) == []


def test_이력의_닻이라도_번호를_바꾸면_종전대로_운다(tmp_path):
    """이력은 «번호 · 닻» 짝으로 찾는다 — 옛 행의 번호를 바꾼 줄은 종전 판정이다."""
    task = _kickoff(tmp_path)
    _add(task, _row(9, "111111111111"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == NOT_NEXT and BACK in out[0].message


def test_이력에_없던_새_닻으로_옛_번호를_닫으면_그대로_운다(tmp_path):
    _kickoff(tmp_path)
    _dict(tmp_path, *KICK_DICT[1:], ("Q-10", "919191919191"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == CLOSED_NOT_NEXT


def test_git_이_이력을_답하지_못하면_그대로_운다(tmp_path, monkeypatch):
    import number_ledger as L
    _kickoff(tmp_path)
    _dict(tmp_path, *KICK_DICT)
    monkeypatch.setattr(L, "in_history", lambda *a, **k: None)
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == CLOSED_NOT_NEXT


def test_후보가_없으면_이력을_묻지_않는다(tmp_path, monkeypatch):
    import number_ledger as L
    calls = []
    monkeypatch.setattr(L, "in_history", lambda *a, **k: calls.append(a) or False)
    task = _seed(tmp_path, BASE)
    _add(task, _row(12, "333333333333"))
    assert _run(tmp_path) == []
    assert calls == []


# ── 착수가 맨 위 번호를 걷어 발급 최대가 내려간 경우 — «건너뛰었다» 쪽도 이력을 묻는다 (조정자 지적 · 2026-12-13) ──
#   맨 위 둘(`Q-11` · `Q-12`)을 걷고 위 하나만 이어받으면 커밋된 판의 발급 최대는 `Q-10` 이라
#   `Q-12` 가 «건너뛰었다» 로 울었다 — «되돌아갔다» 후보에만 이력을 물었기 때문이다.

def _kickoff_top_two(root: Path) -> Path:
    """발급 최대 `Q-12` 인 저장소에서 착수 커밋이 `Q-11` · `Q-12` 예정 행을 걷고 사전을 다시 만든다."""
    task = _seed(root, KICK, LF.join(_dict_row(a, n) for a, n in KICK_DICT))
    _drop(task, "222222222222")
    _drop(task, "333333333333")
    _dict(root, KICK_DICT[0])
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "kickoff")
    return task


def test_맨_위를_걷은_뒤_위_번호만_이어받아_닫아도_조용하다(tmp_path):
    _kickoff_top_two(tmp_path)
    _dict(tmp_path, KICK_DICT[0], KICK_DICT[2])
    assert _run(tmp_path) == []


def test_맨_위를_걷은_뒤_위_번호만_같은_닻으로_다시_써도_조용하다(tmp_path):
    task = _kickoff_top_two(tmp_path)
    _add(task, _row(12, "333333333333"))
    assert _run(tmp_path) == []


def test_이어받은_번호가_발급_최대를_올려_그_다음_새_번호를_받는다(tmp_path):
    """이력에 `Q-12` 가 있으면 `Q-12` 까지는 발급된 것이다 — 그 다음 `Q-13` 은 이어진다."""
    task = _kickoff_top_two(tmp_path)
    _dict(tmp_path, KICK_DICT[0], KICK_DICT[2])
    _add(task, _row(13, "444444444444"))
    assert _run(tmp_path) == []


def test_맨_위를_걷은_뒤라도_이력에_없던_닻으로_위_번호를_쓰면_그대로_운다(tmp_path):
    task = _kickoff_top_two(tmp_path)
    _add(task, _row(12, "919191919191"))
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == NOT_NEXT and SKIPPED in out[0].message


# ── 발급 최대를 올린 뒤 장부 번호를 다시 가른다 (조정자 지적 · 2026-12-13) ──
#   옛 최대로 가른 장부 집합이 남으면, 올린 최대 아래의 장부 번호가 이어짐을 끊거나 «되돌아갔다» 로 운다.

TOP4 = KICK + LF + _row(13, "444444444444")
TOP4_DICT = KICK_DICT + (("Q-13", "444444444444"),)


def _kickoff_top_three(root: Path) -> Path:
    """발급 최대 `Q-13` 인 저장소에서 착수 커밋이 `Q-11` ~ `Q-13` 예정 행을 걷고 사전을 다시 만든다."""
    task = _seed(root, TOP4, LF.join(_dict_row(a, n) for a, n in TOP4_DICT))
    for num in ("222222222222", "333333333333", "444444444444"):
        _drop(task, num)
    _dict(root, TOP4_DICT[0])
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "kickoff")
    return task


def test_최대를_올린_뒤_그_아래_장부_번호가_새_번호를_막지_않는다(tmp_path):
    task = _kickoff_top_three(tmp_path)
    _ledger(tmp_path, 12)
    _dict(tmp_path, TOP4_DICT[0], TOP4_DICT[3])
    _add(task, _row(14, "555555555555"))
    assert _run(tmp_path) == []


def test_최대를_올린_뒤_그_아래_장부_번호는_되돌아갔다가_아니다(tmp_path):
    task = _kickoff_top_three(tmp_path)
    _ledger(tmp_path, 12)
    _dict(tmp_path, TOP4_DICT[0], TOP4_DICT[3])
    _add(task, _row(12, "929292929292"))
    assert _run(tmp_path) == []


def test_건너뛰었다_후보에서_이력이_답하지_못하면_그대로_운다(tmp_path, monkeypatch):
    import number_ledger as L
    _kickoff_top_two(tmp_path)
    _dict(tmp_path, KICK_DICT[0], KICK_DICT[2])
    monkeypatch.setattr(L, "in_history", lambda *a, **k: None)
    out = _run(tmp_path)
    assert len(out) == 1 and out[0].name == CLOSED_NOT_NEXT and SKIPPED in out[0].message


def test_최대를_올린_뒤에도_같은_번호_둘째_줄은_운다(tmp_path):
    task = _kickoff_top_two(tmp_path)
    _dict(tmp_path, KICK_DICT[0], KICK_DICT[2])
    _add(task, _row(13, "444444444444"))
    _add(task, _row(13, "555555555555"))
    out = _run(tmp_path)
    assert [f.name for f in out] == [TWICE]
