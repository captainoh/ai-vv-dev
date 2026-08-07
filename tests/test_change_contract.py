# -*- coding: utf-8 -*-
"""변경 계약 `design-header-to-syrs` 의 사각지대 — 회귀 시험 (`SR-30`).

🔴 **두 시험은 «빨간 채» 로 들어왔다 (2026-08-07 · Phase 0).**
   지금 규칙은 아래 두 시나리오에서 **침묵**하며, 그것이 고치려는 결함이다.
   고치기 «전에» 굳혀 두지 않으면 나중에 *"원래 잡혔던 것 아닌가"* 를 가릴 수 없다.

   | 시험 | 지금 | 고친 뒤 |
   |---|---|---|
   | `test_split_file_creation` | 🔴 실패 | 통과 |
   | `test_entry_table_row_added` | 🔴 실패 | 통과 |
   | `test_plain_design_creation` | 🟢 통과 | 통과 — **회귀 방지** |
   | `test_body_only_edit` | 🟢 통과 | 통과 — **과잉 발화 방지** |

   뒤 둘은 짝이다(`tests/README.md`) — 「잡는가」만 두면 조건을 넓히다 오탐이 늘어도 초록이다.

기전: 규칙은 `content: ["| **상위** |"]` 로 「신설」을 잡는데 그것은 **대리 지표**다.
      *"새 설계 파일은 머리글에 「상위」를 갖는다"* 는 전제를 썼고, `SDD` 분할이 그것을 깼다 —
      분할 파일의 머리글 첫 행은 **「진입점」**이다.

경위: 계획서 §6.7 — `documents/Implementation/rule_monitoring/relation_checkers/implementation_plan.md`
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  — sys.path 에 scripts/ 를 넣어 준다
from check_change_contract import COMMON_CONTRACT, evaluate, load_rules, changed_files

RULE = "design-header-to-syrs"
HAVE_GIT = shutil.which("git") is not None

# ── 합성 문서 ────────────────────────────────────────────────────
# 🔴 머리글 첫 행이 「진입점」이다 — 분할 파일의 실제 형태(03a_hook_doc.md 실측)
SPLIT_FILE = """---
type: sdd
updated: 2026-08-07
status: reviewed
---

# §6 — 새 절

| 항목 | 내용 |
|------|------|
| **진입점** | [감시 층 설계](../rule_monitoring_design.md) |
| **이 파일** | `SDD §6` |

본문 한 줄.
"""

# 진입점 — 「상위」 행을 갖는다. 이행표가 뒤에 있다.
ENTRY = """---
type: sdd
updated: 2026-08-07
status: reviewed
---

# 감시 층 설계 — 진입점

| 항목 | 내용 |
|---|---|
| **상위** | [`SyRS`](../SyRS/SyRS.md) §1.1 |

## 0. 어느 절이 어느 요구를 이행하나

| 요구 | 절 |
|---|---|
| SR-30 | §4 |
"""

# 나뉘지 않은 보통 설계 — 머리글에 「상위」가 있다
PLAIN = """---
type: sdd
updated: 2026-08-07
status: reviewed
---

# 어떤 설계

| 항목 | 내용 |
|---|---|
| **상위** | [`SyRS`](../SyRS/SyRS.md) §1.1 |

본문.
"""


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=str(root), capture_output=True, check=False)


class _Repo:
    """미니 git 저장소.

    «바뀐 줄만» 보는 조건은 git 없이 재현되지 않는다 — `changed_text` 가
    diff 를 못 얻으면 **파일 전체**를 읽어, 안 바뀐 「상위」 행까지 잡히기 때문이다.
    """

    def __enter__(self) -> "_Repo":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        _git(self.root, "init", "-q")
        _git(self.root, "config", "user.email", "t@example.com")
        _git(self.root, "config", "user.name", "t")
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def write(self, rel: str, text: str) -> Path:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def commit(self, msg: str = "c") -> None:
        _git(self.root, "add", "-A")
        _git(self.root, "commit", "-qm", msg)

    def fired(self) -> set[str]:
        """이번 변경에서 «깨어난» 규칙 id 집합."""
        contract = load_rules([COMMON_CONTRACT])
        files = changed_files(self.root, None)
        return {r["id"] for r in evaluate(self.root, contract, files, None)}


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — 이 시험은 «바뀐 줄» 을 git 으로 얻는다")
class DesignHeaderToSyrs(unittest.TestCase):

    # ── 🔴 지금 침묵하는 둘 — Phase 0 이 굳혀 둔다 ────────────────

    def test_split_file_creation(self):
        """분할된 설계의 **절 파일을 신설**하면 규칙이 떠야 한다.

        지금은 침묵한다 — 새 파일이라 blob 이 전체인데도 「상위」가 **어디에도 없다**.
        """
        with _Repo() as r:
            r.write("documents/System_Design/rule_monitoring_design.md", ENTRY)
            r.commit()
            r.write("documents/System_Design/rule_monitoring/06_new.md", SPLIT_FILE)
            self.assertIn(RULE, r.fired(),
                          "분할 파일 신설이 잡히지 않았다 — 「진입점」 머리글이 조건 밖이다")

    def test_entry_table_row_added(self):
        """**진입점의 이행표에 행을 더하면** 규칙이 떠야 한다.

        지금은 침묵한다 — 바뀐 줄이 표 한 행뿐이라 머리글 「상위」가 blob 에 안 들어온다.
        """
        with _Repo() as r:
            r.write("documents/System_Design/rule_monitoring_design.md", ENTRY)
            r.commit()
            r.write("documents/System_Design/rule_monitoring_design.md",
                    ENTRY + "| SR-31 | §3 |\n")
            self.assertIn(RULE, r.fired(),
                          "이행표 행 추가가 잡히지 않았다 — 머리글이 바뀌지 않으면 조건 밖이다")

    # ── 🟢 짝 — 고친 뒤에도 이대로여야 한다 ──────────────────────

    def test_plain_design_creation(self):
        """머리글에 「상위」가 있는 **보통 설계 신설**은 지금도 잡힌다(회귀 방지)."""
        with _Repo() as r:
            r.write("documents/System_Design/rule_monitoring_design.md", ENTRY)
            r.commit()
            r.write("documents/System_Design/some_design.md", PLAIN)
            self.assertIn(RULE, r.fired())

    def test_body_only_edit(self):
        """**본문만** 고치면 침묵해야 한다 — 조건을 넓히다 여기가 깨지면 과잉 발화다."""
        with _Repo() as r:
            r.write("documents/System_Design/some_design.md", PLAIN)
            r.commit()
            r.write("documents/System_Design/some_design.md", PLAIN + "\n한 줄 더.\n")
            self.assertNotIn(RULE, r.fired(),
                             "본문만 고쳤는데 떴다 — 조건이 너무 넓다")


if __name__ == "__main__":
    unittest.main()
