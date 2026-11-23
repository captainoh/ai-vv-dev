# -*- coding: utf-8 -*-
"""변경 계약 `design-header-to-syrs` 의 사각지대 — 회귀 시험 (`SR-30`).

**두 시험은 «빨간 채» 로 들어왔다가 하나만 초록이 됐다 (2026-08-07).**

   | 시험 | Phase 0 | 지금 | 무엇을 지키나 |
   |---|:-:|:-:|---|
   | `test_split_file_creation` | 🔴 | 🟢 | `content` 에 「진입점」을 더해 **해결** |
   | `test_entry_table_row_added` | 🔴 | **기대된 실패** | **한계로 판정** — 아래 docstring |
   | `test_plain_design_creation` | 🟢 | 🟢 | **회귀 방지** |
   | `test_body_only_edit` | 🟢 | 🟢 | **과잉 발화 방지** |

   뒤 둘은 짝이다(`tests/README.md`) — 「잡는가」만 두면 조건을 넓히다 오탐이 늘어도 초록이다.

기전: 규칙은 `content: ["| **상위** |"]` 로 「신설」을 잡는데 그것은 **대리 지표**다.
      *"새 설계 파일은 머리글에 「상위」를 갖는다"* 는 전제를 썼고, `SDD` 분할이 그것을 깼다 —
      분할 파일의 머리글 첫 행은 **「진입점」**이다.

경위: 계획서 §6.7 — `documents/Implementation/rule_monitoring/relation_checkers/feature_plan.md`
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  — sys.path 에 scripts/ 를 넣어 준다
from check_change_contract import COMMON_CONTRACT, evaluate, load_rules, changed_files
from check_change_contract import contract_health
from check_change_contract import _matches

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402 — 출력은 «이름» 으로 단언한다

RULE = "design-header-to-syrs"
SPLIT_RULE = "sdd-split-file-to-entry"          # 고유 계약 파일의 규칙(2026-08-07 신설)
LOCAL_CONTRACT = helpers.REPO / "documents" / "change_contract.yaml"
HAVE_GIT = shutil.which("git") is not None

SYRS = """---
type: syrs
entrypoint: file
updated: 2026-08-07
status: reviewed
---

# SyRS

| 항목 | 내용 |
|---|---|
| **하위** | 설계들 |
"""

# ── 합성 문서 ────────────────────────────────────────────────────
# 🔴 머리글 첫 행이 「진입점」이다 — 분할 파일의 실제 형태(031_hook_doc.md 실측)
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
| **상위** | [`SyRS`](../SyRS/000_SyRS_ai_agent_skills.md) §1.1 |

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
| **상위** | [`SyRS`](../SyRS/000_SyRS_ai_agent_skills.md) §1.1 |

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

    def _eval(self) -> list[dict]:
        # 🔴 공통 + 고유 둘 다 읽는다 — 실제 실행과 같은 순서(고유가 이긴다)
        contract = load_rules([COMMON_CONTRACT, LOCAL_CONTRACT])
        files = changed_files(self.root, None)
        return evaluate(self.root, contract, files, None)

    def fired(self) -> set[str]:
        """이번 변경에서 «깨어난» 규칙 id 집합."""
        return {r["id"] for r in self._eval()}

    def pending(self) -> set[str]:
        """깨어났고 **아직 안 고친 대상이 남은** 규칙 — 화면에 실제로 뜨는 것."""
        return {r["id"] for r in self._eval() if any(not i["done"] for i in r["items"])}


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — 이 시험은 «바뀐 줄» 을 git 으로 얻는다")
class DesignHeaderToSyrs(unittest.TestCase):

    # ── 🔴 지금 침묵하는 둘 — Phase 0 이 굳혀 둔다 ────────────────

    def test_split_file_creation(self):
        """분할된 설계의 **절 파일을 신설**하면 규칙이 떠야 한다.

        지금은 침묵한다 — 새 파일이라 blob 이 전체인데도 「상위」가 **어디에도 없다**.
        """
        with _Repo() as r:
            r.write("documents/SDD/020_SDD_rule_monitoring.md", ENTRY)
            r.commit()
            r.write("documents/SDD/020_SDD_rule_monitoring/06_new.md", SPLIT_FILE)
            self.assertIn(RULE, r.fired(),
                          "분할 파일 신설이 잡히지 않았다 — 「진입점」 머리글이 조건 밖이다")

    @unittest.expectedFailure
    def test_entry_table_row_added(self):
        """**진입점의 이행표에만** 행을 더한 변경은 **이 장치로 잡지 않는다** — 한계다.

        🔴 **고칠 수 없어서가 아니라 «재 보고» 안 고치기로 했다 (2026-08-07 · 계획서 §6.7 (3)).**
        이행표 행 패턴(`| \\`SR-`)을 조건에 넣으면 최근 100커밋에서 발화가
        **3 → 14 회**로 뛴다. 그 형태는 설계 문서 어디서나 쓰여 구분되지 않는다.

        **완화**: 절 파일을 신설하면 이행표도 대개 **같은 커밋에서** 함께 고친다 —
        그 경우는 `test_split_file_creation` 이 잡는다. 남는 사각지대는
        **이행표만 단독으로 고치는 변경**이다.

        `expectedFailure` 를 쓴 이유는 **판정이 끝났기 때문**이다. 누가 이 한계를 풀면
        `unexpected success` 로 알려 준다 — 그때 이 시험을 보통 시험으로 되돌린다.
        """
        with _Repo() as r:
            r.write("documents/SDD/020_SDD_rule_monitoring.md", ENTRY)
            r.commit()
            r.write("documents/SDD/020_SDD_rule_monitoring.md",
                    ENTRY + "| SR-31 | §3 |\n")
            self.assertIn(RULE, r.fired(),
                          "이행표 행 추가가 잡히지 않았다 — 머리글이 바뀌지 않으면 조건 밖이다")

    # ── 🟢 짝 — 고친 뒤에도 이대로여야 한다 ──────────────────────

    def test_plain_design_creation(self):
        """머리글에 「상위」가 있는 **보통 설계 신설**은 지금도 잡힌다(회귀 방지)."""
        with _Repo() as r:
            r.write("documents/SDD/020_SDD_rule_monitoring.md", ENTRY)
            r.commit()
            r.write("documents/SDD/some_design.md", PLAIN)
            self.assertIn(RULE, r.fired())

    def test_body_only_edit(self):
        """**본문만** 고치면 침묵해야 한다 — 조건을 넓히다 여기가 깨지면 과잉 발화다."""
        with _Repo() as r:
            r.write("documents/SDD/some_design.md", PLAIN)
            r.commit()
            r.write("documents/SDD/some_design.md", PLAIN + "\n한 줄 더.\n")
            self.assertNotIn(RULE, r.fired(),
                             "본문만 고쳤는데 떴다 — 조건이 너무 넓다")

    # ── 6시나리오 나머지 — 계획서 §6.7 (5) ──────────────────────

    def test_design_with_syrs_folds(self):
        """설계와 `SyRS` 를 **함께** 고치면 화면에 남지 않는다(접힘).

        깨어나는 것과 «뜨는 것» 은 다르다 — 대상을 이미 고쳤으면 접힌다.
        """
        with _Repo() as r:
            r.write("documents/SyRS/000_SyRS_ai_agent_skills.md", SYRS)
            r.commit()
            r.write("documents/SDD/some_design.md", PLAIN)
            r.write("documents/SyRS/000_SyRS_ai_agent_skills.md", SYRS + "\n| SR-99 | 새 요구 |\n")
            self.assertIn(RULE, r.fired(), "깨어나기는 해야 한다")
            self.assertNotIn(RULE, r.pending(), "함께 고쳤는데 남았다 — 완료 판정이 안 된다")

    def test_up_row_edited(self):
        """머리글 **「상위」 행을 고치면** 뜬다 — 신설이 아니어도 사슬이 바뀐다."""
        with _Repo() as r:
            r.write("documents/SDD/some_design.md", PLAIN)
            r.commit()
            r.write("documents/SDD/some_design.md",
                    PLAIN.replace("§1.1", "§1.2"))
            self.assertIn(RULE, r.fired())

    # ── 고유 규칙 — 절 파일 → 그 폴더의 진입점 ────────────────────

    def test_split_file_points_to_entry(self):
        """절 파일을 신설하면 **진입점을 보라**고 해야 한다(고유 규칙).

        공통 규칙은 `SyRS` 를 가리키는데, 분할 뒤 **먼저 낡는 것은 진입점**이다.
        """
        with _Repo() as r:
            r.write("documents/SDD/020_SDD_rule_monitoring.md", ENTRY)
            r.commit()
            r.write("documents/SDD/020_SDD_rule_monitoring/06_new.md", SPLIT_FILE)
            self.assertIn(SPLIT_RULE, r.pending(),
                          "절 파일을 신설했는데 진입점을 짚지 않았다")

    def test_split_body_only_silent(self):
        """절 파일 **본문만** 고치면 고유 규칙도 침묵해야 한다."""
        with _Repo() as r:
            r.write("documents/SDD/020_SDD_rule_monitoring.md", ENTRY)
            r.write("documents/SDD/020_SDD_rule_monitoring/06_new.md", SPLIT_FILE)
            r.commit()
            r.write("documents/SDD/020_SDD_rule_monitoring/06_new.md",
                    SPLIT_FILE + "\n한 줄 더.\n")
            self.assertNotIn(SPLIT_RULE, r.fired(),
                             "본문만 고쳤는데 떴다 — 조건이 너무 넓다")

    def test_entry_is_not_self_reference(self):
        """진입점이 **`files` 패턴 밖**에 있어야 한다 — 안에 있으면 규칙이 죽는다.

        `SDD` §4.1 「자기 참조 규칙은 만들 수 없다」의 회귀 방지.
        진입점을 폴더 «안»(`rule_monitoring/README.md`)으로 옮기면 이 시험이 깨진다.
        """
        import fnmatch
        self.assertFalse(
            fnmatch.fnmatch("documents/SDD/020_SDD_rule_monitoring.md",
                            "documents/SDD/020_SDD_rule_monitoring/*.md"),
            "진입점이 트리거 범위 안에 들어왔다 — 형제 자리로 되돌린다")


class SrIdWidth(unittest.TestCase):
    """`SR` ID 자릿수가 바뀌어도 계약이 도는가 — 체계 v8.33.

    새로 시작하는 프로젝트는 `SR-0001` 4자리를 쓴다(체계 §4.2.1).
    🔴 이 저장소는 2자리라 **여기서 재지 않으면 4자리는 아무도 확인하지 않는다.**
    """

    def test_four_digit_sr_fires_syrs_to_design(self):
        """`| **SR-0001** |` 도 깨운다 — 규칙은 `**SR-` **접두만** 본다."""
        with _Repo() as r:
            r.write("documents/SyRS/000_SyRS_ai_agent_skills.md", SYRS)
            r.commit()
            r.write("documents/SyRS/000_SyRS_ai_agent_skills.md",
                    SYRS + "\n| **SR-0001** | 4자리 요구 |\n")
            self.assertIn("syrs-to-design", r.fired(),
                          "4자리 SR 에서 규칙이 깨어나지 않았다")

    def test_two_digit_sr_still_fires(self):
        """🔴 시험 자신을 확인한다 — 2자리도 여전히 깨워야 한다."""
        with _Repo() as r:
            r.write("documents/SyRS/000_SyRS_ai_agent_skills.md", SYRS)
            r.commit()
            r.write("documents/SyRS/000_SyRS_ai_agent_skills.md",
                    SYRS + "\n| **SR-99** | 2자리 요구 |\n")
            self.assertIn("syrs-to-design", r.fired(),
                          "2자리 SR 에서 규칙이 깨어나지 않았다")


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — 이 시험은 «바뀐 줄» 을 git 으로 얻는다")
class DocSystemAxisToSkill(unittest.TestCase):
    """체계의 «판정 축» 을 고치면 skill 을 짚는가 — 2026-08-09.

    🔴 실제 사고 재현이다. 커밋 `720ad1b`(체계 v7.22)가 배치 판정 축을
       「저장소 유형」에서 「산출물」로 옮기면서 `skills/` 를 안 고쳤고,
       그 어긋남이 **네 건**으로 쌓였다.
       경위: documents/Analysis/skill_staleness_feasibility.md
    """

    SCOPE = "# 1. 채택 범위\n\n| 폴더 | 제품형 | 도구형 |\n|---|---|---|\n"
    PLACE = "# doc-place\n\n## 0. 어떤 폴더가 있나\n"
    WORK = "# doc-work\n\n## 1.2 자리\n"

    def _seed(self, r):
        r.write("documents/documentation_system/020_scope.md", self.SCOPE)
        r.write("skills/doc-place/SKILL.md", self.PLACE)
        r.write("skills/doc-work/SKILL.md", self.WORK)
        r.commit()

    def test_axis_change_without_skill_is_pending(self):
        """축을 고치고 skill 을 안 고치면 «남아 있는» 지적이어야 한다."""
        with _Repo() as r:
            self._seed(r)
            r.write("documents/documentation_system/020_scope.md",
                    self.SCOPE + "\n판별 기준을 산출물로 바꾼다. 도구형도 같다.\n")
            self.assertIn("doc-system-axis-to-skill", r.pending(),
                          "v7.22 형태의 변경을 규칙이 짚지 못했다")

    def test_axis_change_with_skill_folds(self):
        """skill 을 함께 고치면 접힌다 — 과잉 지적을 막는다."""
        with _Repo() as r:
            self._seed(r)
            r.write("documents/documentation_system/020_scope.md",
                    self.SCOPE + "\n판별 기준을 산출물로 바꾼다. 도구형도 같다.\n")
            r.write("skills/doc-place/SKILL.md", self.PLACE + "\n산출물로 가른다\n")
            r.write("skills/doc-work/SKILL.md", self.WORK + "\n산출물로 가른다\n")
            self.assertNotIn("doc-system-axis-to-skill", r.pending(),
                             "함께 고쳤는데도 지적이 남았다")

    def test_unrelated_edit_does_not_fire(self):
        """🔴 시험 자신을 확인한다 — 축과 무관한 변경은 깨우지 않아야 한다.

        이 규칙의 값은 «좁다» 는 데 있다. 아무 변경에나 뜨면 죽는다.
        """
        with _Repo() as r:
            self._seed(r)
            r.write("documents/documentation_system/020_scope.md",
                    self.SCOPE + "\n색 원은 상태 전용이다.\n")
            self.assertNotIn("doc-system-axis-to-skill", r.fired(),
                             "축과 무관한 변경에서 규칙이 깨어났다")


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — 이 시험은 «바뀐 줄» 을 git 으로 얻는다")
class FoldedWorkTask(unittest.TestCase):
    """`feature_task` 가 폴더로 나뉘어도 계약이 도나 — 체계 §4.13.3 (v8.38).

    🔴 조건이 «파일 이름» 으로 걸려 있으면 분할 순간 규칙이 **조용히 죽는다.**
       경보가 없으므로 죽은 줄도 모른다.
    """

    ENTRY = "documents/Implementation/rule_monitoring/hooks/feature_task.md"
    PHASE = "documents/Implementation/rule_monitoring/hooks/feature_task/phase_01_x.md"

    def test_phase_file_alone_fires(self):
        """Phase 파일«만» 고쳐도 깨어난다 — 진입점은 색인이라 안 바뀔 수 있다."""
        with _Repo() as r:
            r.write(self.PHASE, "# Phase 1\n")
            r.write("documents/Project_Task.md", "# task\n")
            r.commit()
            r.write(self.PHASE, "# Phase 1\n한 줄 더\n")
            self.assertIn("work-task-updated", r.fired(),
                          "Phase 파일만 고친 변경을 규칙이 놓쳤다")

    def test_entry_still_fires(self):
        """🔴 시험 자신을 확인한다 — 나뉘기 «전» 형태도 여전히 깨워야 한다."""
        with _Repo() as r:
            r.write(self.ENTRY, "# 진척\n")
            r.write("documents/Project_Task.md", "# task\n")
            r.commit()
            r.write(self.ENTRY, "# 진척\n한 줄 더\n")
            self.assertIn("work-task-updated", r.fired(),
                          "진입점을 고친 변경에서 규칙이 깨어나지 않았다")


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — 이 시험은 «바뀐 줄» 을 git 으로 얻는다")
class CheckerToSkill(unittest.TestCase):
    """검사 «묶음» 이 바뀌면 그 사용법 skill 을 짚는가 — 2026-08-09.

    🔴 실사고 재현이다. `check_all` 에 5단계를 넣었는데 `doc-verify` 는
       「넷째가 붙었다」에서 멈춰 있었고 **아무 경보도 없었다.**
       방향이 셋인데 **「검사기 코드 → skill」만 비어 있었다.**
    """

    ALL = "scripts/check_all.py"
    DOCS = "scripts/check_docs.py"
    VERIFY = "skills/doc-verify/SKILL.md"
    WORK = "skills/doc-work/SKILL.md"

    def _seed(self, r):
        r.write(self.ALL, "CHECKS = (1, 2, 3, 4)\n")
        r.write(self.DOCS, "x = 1\n")
        r.write(self.VERIFY, "# doc-verify\n")
        r.write(self.WORK, "# doc-work\n")
        r.commit()

    def test_check_all_change_is_pending(self):
        """단계를 늘리고 skill 을 안 고치면 «남아 있는» 지적이어야 한다."""
        with _Repo() as r:
            self._seed(r)
            r.write(self.ALL, "CHECKS = (1, 2, 3, 4, 5)\n")
            self.assertIn("checker-to-skill", r.pending(),
                          "check_all 변경을 규칙이 짚지 못했다")

    def test_folds_when_skills_updated(self):
        """두 skill 을 함께 고치면 접힌다 — 과잉 지적을 막는다."""
        with _Repo() as r:
            self._seed(r)
            r.write(self.ALL, "CHECKS = (1, 2, 3, 4, 5)\n")
            r.write(self.VERIFY, "# doc-verify\n다섯째가 붙었다\n")
            r.write(self.WORK, "# doc-work\n같은 순서\n")
            self.assertNotIn("checker-to-skill", r.pending(),
                             "함께 고쳤는데도 지적이 남았다")

    def test_individual_checker_does_not_fire(self):
        """🔴 시험 자신을 확인한다 — 개별 검사기는 깨우지 않아야 한다.

        `check_docs.py` 는 100커밋에 **49회** 바뀐다.
        조건에 넣으면 노이즈가 되어 장치가 죽는다.
        """
        with _Repo() as r:
            self._seed(r)
            r.write(self.DOCS, "x = 2\n")
            self.assertNotIn("checker-to-skill", r.fired(),
                             "개별 검사기 변경에서 깨어났다 — 조건이 너무 넓다")


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — 이 시험은 «바뀐 파일» 을 git 으로 얻는다")
class PhaseToFeaturePlan(unittest.TestCase):
    """`phase-to-feature-plan` — Phase 를 더하면 그 Feature 계획서를 보라 (2026-08-15).

    🔴 **침묵 쪽이 판정선이다.** `Works/*/work_task.md` 에서 발화하면
       그쪽에는 Feature 계획서가 없어 지적이 전부 노이즈가 되고, 곧 무시된다(체계 §5.6.3).

    계기: `doc_checker` 의 Phase 17개 중 계획서가 아는 것이 **7개**였다
          (`documents/Analysis/feature_plan_coverage.md`).
    """

    RULE = "phase-to-feature-plan"
    PLAN = "documents/Implementation/rule_monitoring/doc_checker/feature_plan.md"
    PHASE = "documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_99.md"

    def _seed(self, r: "_Repo") -> None:
        r.write(self.PLAN, "# 계획\n\n본문.\n")
        r.commit()

    def test_new_phase_file_fires(self):
        """정탐 — Phase 파일을 더하면 규칙이 깨어나고 계획서가 지적으로 남는다."""
        with _Repo() as r:
            self._seed(r)
            r.write(self.PHASE, "## Phase 99 — 무언가\n")
            self.assertIn(self.RULE, r.fired(), "Phase 신설이 규칙을 깨우지 못했다")
            self.assertIn(self.RULE, r.pending(),
                          "계획서를 안 고쳤는데 지적이 남지 않았다")

    def test_works_work_task_is_silent(self):
        """🔴 판정선 — `Works/` 진척만 고치면 **깨어나지 않는다**.

        그쪽에는 Feature 계획서가 없다. `work-task-updated` 가 그 자리를 이미 맡는다.
        """
        with _Repo() as r:
            self._seed(r)
            r.write("documents/Works/x/work_task.md", "# 진척\n- [x] 끝\n")
            self.assertNotIn(self.RULE, r.fired(),
                             "Works 진척에서 깨어났다 — 트리거가 너무 넓다")

    # ── 엔진 0.4.0 — 대상을 «트리거에서» 끌어내고 «가리키나» 를 본다 (2026-09-26 · Phase 226)
    #  🔴 종전 시험 `test_plan_edited_together_clears` 는 계획서에 «아무 줄» 을 더해도 접히는 것을
    #     «이행» 으로 굳혔다 — 그 성질이 곧 Phase 4건이 샌 구멍이라 V2 로 바꿨다.
    #  🔴 2026-11-20(Q-513 · ADR-DS-0033) — 링크 항목의 대상이 계획서에서 Phase 색인으로 옮겼다.
    #     Phase 를 닫을 때 계획서 변경이력에 Phase 줄을 쓰지 않는다 — 색인 행이 그 링크를 갖는다.
    LINK = "- [Phase 99](feature_task/phase_99.md) — 무언가\n"
    ROW = "| 99 | [무언가 ✅ (2026-11-20)](feature_task/phase_99.md) | 🟢 |\n"
    INDEX = "documents/Implementation/rule_monitoring/doc_checker/feature_task.md"
    OTHER_PLAN = "documents/Implementation/rule_monitoring/hooks/feature_plan.md"
    OTHER_INDEX = "documents/Implementation/rule_monitoring/hooks/feature_task.md"
    OTHER_PHASE = "documents/Implementation/rule_monitoring/hooks/feature_task/phase_7.md"

    def _items(self, r: "_Repo", link: bool) -> list[dict]:
        """이 규칙의 항목 — `link` 면 «가리키나»(has) 항목, 아니면 «고쳤나» 항목."""
        return [i for x in r._eval() if x["id"] == self.RULE
                for i in x["items"] if bool(i.get("has")) == link]

    def test_V1_frontmatter_only_does_not_clear(self):
        """🔴 4건 재현 — 그 계획서의 frontmatter 만 고치면 링크 항목이 **남는다**."""
        with _Repo() as r:
            r.write(self.PLAN, "---\nupdated: 2026-09-01\n---\n# 계획\n\n본문.\n")
            r.commit()
            r.write(self.PHASE, "## Phase 99 — 무언가\n")
            r.write(self.PLAN, "---\nupdated: 2026-09-26\n---\n# 계획\n\n본문.\n")
            self.assertIn(self.RULE, r.pending(), "frontmatter 만 고쳤는데 접혔다 — 4건이 샌 구멍이다")
            link = self._items(r, link=True)
            self.assertEqual([i["state"] for i in link], ["todo"])
            self.assertEqual(link[0]["needle"], "feature_task/phase_99.md")

    def test_V2_index_row_and_plan_edit_clear(self):
        """이행 — 색인을 다시 지어 그 행이 서고 계획서 frontmatter 를 고치면 **둘 다 접힌다**."""
        with _Repo() as r:
            self._seed(r)
            r.write(self.PHASE, "## Phase 99 — 무언가\n")
            r.write(self.INDEX, "# 진척\n\n" + self.ROW)
            r.write(self.PLAN, "---\nupdated: 2026-11-20\n---\n# 계획\n\n본문.\n")
            self.assertNotIn(self.RULE, r.pending(), "색인 행과 계획서를 고쳤는데도 지적이 남았다")

    def test_V2b_plan_link_no_longer_clears(self):
        """🔴 Q-513 — 계획서 변경이력에 Phase 줄을 써도 **링크 항목은 접히지 않는다** — 대상이 색인이다."""
        with _Repo() as r:
            self._seed(r)
            r.write(self.PHASE, "## Phase 99 — 무언가\n")
            r.write(self.PLAN, "# 계획\n\n본문.\n\n## 변경이력\n\n" + self.LINK)
            link = self._items(r, link=True)
            self.assertEqual([i["path"] for i in link], [self.INDEX])
            self.assertEqual([i["state"] for i in link], ["todo"])

    def test_V3_other_feature_index_does_not_clear(self):
        """🔴 남의 색인 — 다른 Feature 의 색인만 그 링크를 가져도 **안 접힌다**."""
        with _Repo() as r:
            self._seed(r)
            r.write(self.OTHER_INDEX, "# 남의 진척\n\n" + self.ROW)
            r.commit()
            r.write(self.PHASE, "## Phase 99 — 무언가\n")
            r.write(self.OTHER_INDEX, "# 남의 진척\n\n" + self.ROW + "| 1 | 한 줄 더 | 🟢 |\n")
            link = self._items(r, link=True)
            self.assertEqual([i["path"] for i in link], [self.INDEX], "끌어낸 대상이 그 Feature 색인이 아니다")
            self.assertEqual([i["state"] for i in link], ["todo"])
            self.assertIn(self.RULE, r.pending())

    def test_V4_linked_phase_edit_is_silent_on_link(self):
        """이미 가리키는 Phase 를 고치면 **링크 항목은 조용하다** — 오타 하나에 새 링크를 요구하지 않는다.

        «고쳤나»(frontmatter) 항목은 종전처럼 묻는다 — 그 계획서를 안 고쳤기 때문이다.
        """
        with _Repo() as r:
            r.write(self.PLAN, "# 계획\n")
            r.write(self.INDEX, "# 진척\n\n" + self.ROW)
            r.write(self.PHASE, "## Phase 99 — 무언가\n")
            r.commit()
            r.write(self.PHASE, "## Phase 99 — 무언가 (오타 고침)\n")
            self.assertEqual([i["state"] for i in self._items(r, link=True)], ["done_has"])
            self.assertEqual([i["state"] for i in self._items(r, link=False)], ["todo"])

    def test_V5_items_per_trigger(self):
        """두 Feature 에 새 Phase 하나씩 — 항목이 **트리거마다** 서고 각자 자기 Phase 색인을 본다."""
        with _Repo() as r:
            self._seed(r)
            r.write(self.OTHER_PLAN, "# 남의 계획\n")
            r.commit()
            r.write(self.PHASE, "## Phase 99 — 무언가\n")
            r.write(self.OTHER_PHASE, "## Phase 7 — 다른 것\n")
            r.write(self.INDEX, "# 진척\n\n" + self.ROW)       # 한쪽만 가리킨다
            link = {i["trigger"]: i for i in self._items(r, link=True)}
            self.assertEqual(set(link), {self.PHASE, self.OTHER_PHASE})
            self.assertEqual(link[self.PHASE]["path"], self.INDEX)
            self.assertEqual(link[self.PHASE]["state"], "done_has")
            self.assertEqual(link[self.OTHER_PHASE]["path"], self.OTHER_INDEX)
            self.assertEqual(link[self.OTHER_PHASE]["state"], "todo")

    # ── 짝 파일 — 변경이력을 같은 폴더 CHANGELOG.md 로 옮긴 계획서 (Q-510 · ADR-DS-0032)
    #    2026-11-20(Q-513) 부터 짝 파일도 링크 항목의 대상이 아니다.
    CHANGELOG = "documents/Implementation/rule_monitoring/doc_checker/CHANGELOG.md"

    def test_V6_changelog_sibling_link_no_longer_clears(self):
        """🔴 Q-513 — 짝 `CHANGELOG.md` 가 가리켜도 **링크 항목은 접히지 않는다** — 보고는 색인으로."""
        with _Repo() as r:
            self._seed(r)
            r.write(self.CHANGELOG, "# 변경이력\n\n")
            r.commit()
            r.write(self.PHASE, "## Phase 99 — 무언가\n")
            r.write(self.CHANGELOG, "# 변경이력\n\n" + self.LINK)
            link = self._items(r, link=True)
            self.assertEqual([i["state"] for i in link], ["todo"])
            self.assertEqual(link[0]["path"], self.INDEX)


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — 이 시험은 «사라진 것» 을 diff 로 판정한다")
class QueueItemClosed(unittest.TestCase):
    """`when.removed_re` — 「닫았다」와 「고쳤다」를 가른다 (Phase 88).

    🔴 **둘째 시험이 이 기능의 존재 이유다.** 같은 것을 `content_re` 로 쓰면
       30커밋 중 30(100%)이 걸린다 — git 이 «수정» 을 「삭제 + 추가」로 적어
       같은 행이 양쪽에 다 나오기 때문이다. 그러면 규칙이 노이즈가 되어 죽는다.

    🔴 이 규칙은 실제로 **하루 동안 죽어 있었다** — 2026-08-26 닻 승계 개편이
       첫 칸을 숫자에서 `[Q-n]` 으로 바꿨고, 커밋 40개 전수에서 0회 발화했다.
       그래서 이 시험들은 «표기» 를 실제 형태 그대로 쓴다.
    """

    RULE = "queue-item-closed"
    PATH = "documents/Project_Task.md"

    HEAD = """# 대기열

## 2. 예정

| 목적 | 차단 요소 |
|---|---|
"""
    ROW7 = "| [Q-7]<!--t111111111111--> | **첫째를 한다** | 없다 |\n"
    ROW8 = "| [Q-8]<!--t222222222222--> | **둘째를 한다** | 없다 |\n"
    ROW9 = "| [Q-9]<!--t333333333333--> | **셋째를 한다** | 없다 |\n"

    def _seed(self, r: "_Repo") -> None:
        r.write(self.PATH, self.HEAD + self.ROW7 + self.ROW8)
        r.commit()

    def test_row_removed_fires(self):
        """항목을 닫으면(행이 사라지면) 깨어난다."""
        with _Repo() as r:
            self._seed(r)
            r.write(self.PATH, self.HEAD + self.ROW8)
            self.assertIn(self.RULE, r.fired(), "Q-7 을 지웠는데 깨어나지 않았다")

    def test_row_edited_is_silent(self):
        """🔴 판정선 — 같은 행의 «내용만» 고치면 침묵한다.

        diff 에는 그 행이 `-` 와 `+` 양쪽에 나온다. 정규식이라면 여기서 걸린다.
        """
        with _Repo() as r:
            self._seed(r)
            edited = "| [Q-7]<!--t111111111111--> | **첫째를 «다르게» 한다** | 없다 |\n"
            r.write(self.PATH, self.HEAD + edited + self.ROW8)
            self.assertNotIn(self.RULE, r.fired(),
                             "내용만 고쳤는데 깨어났다 — 「닫았다」와 구분되지 않는다")

    def test_row_added_is_silent(self):
        """새 항목을 «더하기만» 하면 침묵한다 — 닫은 것이 없다."""
        with _Repo() as r:
            self._seed(r)
            r.write(self.PATH, self.HEAD + self.ROW7 + self.ROW8 + self.ROW9)
            self.assertNotIn(self.RULE, r.fired(), "더하기만 했는데 깨어났다")

    def test_close_one_add_another_fires(self):
        """하나를 닫으며 다른 하나를 더해도 «닫힌 쪽» 이 잡힌다."""
        with _Repo() as r:
            self._seed(r)
            r.write(self.PATH, self.HEAD + self.ROW8 + self.ROW9)
            self.assertIn(self.RULE, r.fired(), "Q-7 이 사라졌는데 깨어나지 않았다")


class ContractHealth(unittest.TestCase):
    """계약이 «발동할 수 있는 상태인가» — 축 둘 (예정 Q-215 · 2026-09-06).

    🔴 **축을 가르는 것은 «어느 파일에 있나» 다.**
       고유 계약은 그 저장소의 것이라 «안 무는 트리거» 가 결함이고,
       공통 계약은 남의 저장소 것일 수 있어 «안 물어도» 정상이다.
       종전에 하나로 묶어서 규칙을 세울 수 없었다.

    🔴 **「잡는가」와 「안 잡는가」를 짝으로 둔다**(tests/README.md) —
       한쪽만 두면 조건을 넓히다 오탐이 늘어도 초록이다.
    """

    OWN_DEAD_PATH = 'rules:\n  - id: t\n    when:\n      files: ["src/nope.py"]\n'
    OWN_DEAD_GLOB = 'rules:\n  - id: t\n    when:\n      files: ["src/**/*.zz"]\n'
    OWN_LIVE = 'rules:\n  - id: t\n    when:\n      files: ["documents"]\n'
    COMMON_PINNED_WHEN = ('rules:\n  - id: t\n    when:\n'
                          '      files: ["documents/SyRS/000_SyRS_ai_agent_skills.md"]\n')
    # 🔴 probe 는 «결함 하나» 만 담는다 (2026-09-14 · `Q-256`) — 모양 검사가 생기며
    #    `when.files`·`what` 이 없는 이 꼴이 두 건을 더 냈다. 박힌 이름만 남긴다.
    COMMON_PINNED_THEN = chr(10).join([
        'rules:', '  - id: t', '    when:', '      files: ["documents"]', '    then:',
        '      - path: documents/SyRS/000_SyRS_demo.md', '        what: x']) + chr(10)
    COMMON_SHAPES = ('rules:\n  - id: t\n    when:\n'
                     '      files: [".claude/skills/**", "documents/SDD/*.md"]\n')

    # ── 엔진 0.4.0 — 끌어낸 대상의 모양 (2026-09-26 · Phase 226) ──────────────
    @staticmethod
    def _then(line: str) -> str:
        return chr(10).join(['rules:', '  - id: t', '    when:', '      files: ["documents"]',
                             '    then:', line, '        what: x']) + chr(10)

    def test_from_trigger_좋은_꼴은_안_잡는다(self):
        """🔴 짝 — 이것이 없으면 모양 검사를 넓히다 멀쩡한 규칙까지 울려도 초록이다."""
        out = self._probe(common=self._then(
            '      - from_trigger: "{dir}/../feature_plan.md"\n        has: "feature_task/{name}"'))
        self.assertEqual(out, [])

    def test_from_trigger_모르는_자리표시를_잡는다(self):
        out = self._probe(common=self._then('      - from_trigger: "{feature}/feature_plan.md"'))
        self.assertEqual(len(out), 1, out)
        self.assertTrue(MA.has_parts(out[0], "contract.shape_unknown_slot"), out)

    def test_from_trigger_글로브를_잡는다(self):
        out = self._probe(common=self._then('      - from_trigger: "{dir}/../*_plan.md"'))
        self.assertEqual(len(out), 1, out)
        self.assertTrue(MA.has_parts(out[0], "contract.shape_trigger_glob"), out)

    # ── from_trigger 목록 — has 와 함께만 (2026-11-20 · 설계 DD-RM-05 · Q-510) ──────────
    def test_from_trigger_목록과_has_는_안_잡는다(self):
        """🔴 짝 — 목록의 대괄호를 글로브로 읽으면 멀쩡한 공통 계약이 운다."""
        out = self._probe(common=self._then(
            '      - from_trigger: ["{dir}/../feature_plan.md", "{dir}/../CHANGELOG.md"]\n'
            '        has: "feature_task/{name}"'))
        self.assertEqual(out, [])

    def test_from_trigger_목록에_has_가_없으면_잡는다(self):
        out = self._probe(common=self._then(
            '      - from_trigger: ["{dir}/a.md", "{dir}/b.md"]'))
        self.assertEqual(len(out), 1, out)
        self.assertTrue(MA.has_parts(out[0], "contract.shape_list_no_has"), out)

    def test_from_trigger_목록_안의_글로브를_잡는다(self):
        out = self._probe(common=self._then(
            '      - from_trigger: ["{dir}/a.md", "{dir}/*.md"]\n        has: "x"'))
        self.assertEqual(len(out), 1, out)
        self.assertTrue(MA.has_parts(out[0], "contract.shape_trigger_glob"), out)

    def test_has_홀로는_잡는다(self):
        out = self._probe(common=self._then('      - path: documents\n        has: "x"'))
        self.assertEqual(len(out), 1, out)
        self.assertTrue(MA.has_parts(out[0], "contract.shape_has_alone"), out)

    def test_path_와_from_trigger_함께는_잡는다(self):
        out = self._probe(common=self._then(
            '      - path: documents\n        from_trigger: "{dir}/x.md"'))
        self.assertEqual(len(out), 1, out)
        self.assertTrue(MA.has_parts(out[0], "contract.shape_path_and_trigger"), out)

    def _probe(self, own=None, common=None):
        d = tempfile.mkdtemp()
        try:
            r = Path(d)
            (r / "documents").mkdir()
            o = c = None
            if own is not None:
                o = r / "documents" / "change_contract.yaml"
                o.write_text(own, encoding="utf-8")
            if common is not None:
                c = r / "common.yaml"
                c.write_text(common, encoding="utf-8")
            return contract_health(r, o, c)
        finally:
            shutil.rmtree(d, ignore_errors=True)

    # ── 축 A — 고유 계약 ────────────────────────────────────────────────
    def test_고유_계약의_없는_경로를_잡는다(self):
        out = self._probe(own=self.OWN_DEAD_PATH)
        self.assertEqual(len(out), 1, out)
        self.assertTrue(MA.has_parts(out[0], "contract.health_path_missing"), out)

    def test_고유_계약의_안_무는_glob_을_잡는다(self):
        out = self._probe(own=self.OWN_DEAD_GLOB)
        self.assertEqual(len(out), 1, out)
        self.assertTrue(MA.has_parts(out[0], "contract.health_glob_dead"), out)

    def test_고유_계약의_실재하는_경로는_안_잡는다(self):
        """🔴 짝 — 이것이 없으면 조건을 넓히다 전량 발화해도 초록이다."""
        self.assertEqual(self._probe(own=self.OWN_LIVE), [])

    # ── 축 B — 공통 계약 ────────────────────────────────────────────────
    def test_공통_계약의_박힌_이름을_잡는다(self):
        """🔴 3차 사고 재현 — 이 저장소에서 «실재해서» 축 A 로는 안 잡힌다."""
        out = self._probe(common=self.COMMON_PINNED_WHEN)
        self.assertEqual(len(out), 1, out)
        self.assertTrue(MA.has_parts(out[0], "contract.health_pinned"), out)

    def test_공통_계약의_then_경로도_본다(self):
        self.assertEqual(len(self._probe(common=self.COMMON_PINNED_THEN)), 1)

    def test_공통_계약의_모양은_안_잡는다(self):
        """🔴 짝 — 남의 저장소에 없는 트리거는 «정상» 이다."""
        self.assertEqual(self._probe(common=self.COMMON_SHAPES), [])

    # ── 축 C — 규칙 파일 «모양» (2026-09-14 · `Q-256` · 설계 DD-RM-05 의 «없으면» 칸) ──
    #   🔴 «조용히 무력해지는» 모양만 잡는다 — `title`·`then` 부재는 규칙을 죽이지 않는다.
    @staticmethod
    def _rules(*lines):
        return chr(10).join(("rules:",) + lines) + chr(10)

    LIVE_RULE = ("  - id: t", "    when:", '      files: ["documents"]',
                 "    then:", "      - path: documents", "        what: x")

    def test_모양_id_가_없으면_잡는다(self):
        out = self._probe(own=self._rules("  - title: x", "    when:", '      files: ["documents"]'))
        self.assertTrue(any(MA.has_parts(o, "contract.shape_no_id") for o in out), out)

    def test_모양_when_files_가_없으면_잡는다(self):
        out = self._probe(own=self._rules("  - id: t", "    when:", '      symbols: ["x"]'))
        self.assertTrue(any(MA.has_parts(o, "contract.shape_no_files") for o in out), out)

    def test_모양_then_의_what_이_없으면_잡는다(self):
        out = self._probe(own=self._rules("  - id: t", "    when:", '      files: ["documents"]',
                                          "    then:", "      - path: documents"))
        self.assertTrue(any(MA.has_parts(o, "contract.shape_no_what") for o in out), out)

    def test_모양_then_의_path_가_없으면_잡는다(self):
        out = self._probe(own=self._rules("  - id: t", "    when:", '      files: ["documents"]',
                                          "    then:", "      - what: x"))
        self.assertTrue(any(MA.has_parts(o, "contract.shape_no_path") for o in out), out)

    def test_모양_한_파일_안_id_중복을_잡는다(self):
        out = self._probe(own=self._rules(*self.LIVE_RULE, *self.LIVE_RULE))
        self.assertTrue(any(MA.has_parts(o, "contract.shape_dup_id") for o in out), out)

    def test_모양_고유_계약의_없는_guard_를_잡는다(self):
        out = self._probe(own=self._rules(*self.LIVE_RULE, "        guard: tests/nope.py::T"))
        self.assertTrue(any(MA.has_parts(o, "contract.shape_guard_missing") for o in out), out)

    def test_모양_온전한_규칙은_안_잡는다(self):
        """🔴 짝 — 실재하는 guard 까지 붙은 온전한 규칙은 조용해야 한다."""
        self.assertEqual(self._probe(own=self._rules(*self.LIVE_RULE, "        guard: documents")), [])

    def test_모양_공통_계약의_guard_는_안_본다(self):
        """🔴 짝 — 공통 계약의 가드는 저장소마다 다르다(축 B 와 같은 까닭)."""
        self.assertEqual(self._probe(common=self._rules(*self.LIVE_RULE, "        guard: tests/nope.py")), [])

    def test_모양_파일_사이_같은_id_는_중복이_아니다(self):
        """🔴 짝 — 고유 계약이 공통 계약을 같은 id 로 덮는 것은 의도다(`load_rules`)."""
        self.assertEqual(self._probe(own=self._rules(*self.LIVE_RULE),
                                     common=self._rules(*self.LIVE_RULE)), [])

    # ── 실물 ────────────────────────────────────────────────────────────
    def test_이_저장소의_계약이_건강하다(self):
        """🔴 본 시험 — 개명이 계약을 조용히 죽이면 여기서 깨진다."""
        root = Path(__file__).resolve().parent.parent
        out = contract_health(root, root / "documents" / "change_contract.yaml",
                              COMMON_CONTRACT)
        self.assertEqual(out, [], "계약에 발동할 수 없는 자리가 있다")




# ── 판 올림 환기 — `SR-110` · `DD-RM-38` (체계 §13) ─────────────────
#   🔴 «뜨는가» 와 «침묵하는가» 를 짝으로 둔다(tests/README.md) —
#      한쪽만 두면 조건을 넓히다 오탐이 늘어도 시험이 안 잡는다.
#   🔴 `fired()` 와 `pending()` 은 다르다 — 접힘은 «깨어난 뒤 done 이 되는 것» 이라
#      `fired()` 로는 잴 수 없다. 처음에 그렇게 써서 빨갛게 났다.
SPEC_RULE = "spec-changed-edition-judgment"
CODE_RULE = "code-changed-edition"

SPEC_FRAGMENT = "---\ntype: rule_file\n---\n\n# 어떤 규격 조각\n\n한 줄 고쳤다.\n"
MIGRATION = "| 버전 | 이전 버전에서 이 버전으로 갈 때 |\n|---|---|\n| v8.1 | 이행 없음 |\n"
MIGRATION2 = MIGRATION + "| v8.2 | 이행 없음 |\n"
MIG_PATH = "documents/documentation_system/migration_table.md"


@unittest.skipUnless(HAVE_GIT, "git 이 없다")
class EditionBumpAlert(unittest.TestCase):
    """규격이나 script 를 고친 채 닫으려 하면 «판을 올릴지» 를 묻는다."""

    def test_규격을_고치고_이행표를_안_고치면_뜬다(self):
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC_FRAGMENT)
            self.assertIn(SPEC_RULE, r.pending())

    def test_이행표를_함께_고치면_접힌다(self):
        """🔴 침묵을 «따로 구현하지 않는다» — then.path 가 정확한 경로라 git 이 접는다."""
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC_FRAGMENT)
            r.write(MIG_PATH, MIGRATION2)
            self.assertIn(SPEC_RULE, r.fired())         # 깨어나기는 한다
            self.assertNotIn(SPEC_RULE, r.pending())    # 화면에는 안 뜬다

    def test_규격_조각이_아니면_침묵한다(self):
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.commit()
            r.write("documents/Works/x/work_task.md", "# 진척 — 고쳤다.")
            self.assertNotIn(SPEC_RULE, r.fired())

    def test_생성기를_고쳐도_뜬다(self):
        """🔴 코드 표만 보지 «않는다» — 생성기가 바뀌면 생성물 꼴이 달라진다."""
        with _Repo() as r:
            r.write("scripts/gen_migration_table.py", "HEADER = 1\n")
            r.commit()
            r.write("scripts/gen_migration_table.py", "HEADER = 2\n")
            self.assertIn(CODE_RULE, r.pending())

    def test_hook_을_고쳐도_뜬다(self):
        with _Repo() as r:
            r.write("hooks/doc_check_notice.py", "X = 1\n")
            r.commit()
            r.write("hooks/doc_check_notice.py", "X = 2\n")
            self.assertIn(CODE_RULE, r.pending())

    def test_코드_규칙도_이행표로_접힌다(self):
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.write("scripts/check_docs.py", "X = 1\n")
            r.commit()
            r.write("scripts/check_docs.py", "X = 2\n")
            r.write(MIG_PATH, MIGRATION2)
            self.assertIn(CODE_RULE, r.fired())
            self.assertNotIn(CODE_RULE, r.pending())

    def test_script_가_아니면_침묵한다(self):
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.commit()
            r.write("documents/Works/x/work_task.md", "# 진척 — 고쳤다.")
            self.assertNotIn(CODE_RULE, r.fired())

    # ── answered_by — 「안 올린다」도 판단이다 (2026-09-10 · SR-110) ────────────
    #    🔴 then 만으로는 이 갈래가 «영영 안 접힌다» — 안 올리기로 정하면 고칠 문서가 없다.

    def test_안_올린다고_적으면_침묵한다(self):
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.write("documents/Works/x/work_task.md", "# 진척\n")
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC_FRAGMENT)
            r.write("documents/Works/x/work_task.md",
                    "# 진척\n판을 올리지 않는다 — 표기 정리라 따르는 쪽이 달라지지 않는다.\n")
            self.assertNotIn(SPEC_RULE, r.fired())      # 깨어나지도 «않는다»

    def test_코드_규칙도_안_올린다로_닫힌다(self):
        with _Repo() as r:
            r.write("scripts/check_docs.py", "X = 1\n")
            r.write("documents/Works/x/walkthrough.md", "# 보고\n")
            r.commit()
            r.write("scripts/check_docs.py", "X = 2\n")
            r.write("documents/Works/x/walkthrough.md", "# 보고\n판 올림 없음 — 동작이 같다.\n")
            self.assertNotIn(CODE_RULE, r.fired())

    def test_Implementation_의_Phase_에_적어도_닫힌다(self):
        """작업 단위가 `Works` 만이 아니다 — Feature 는 Phase 가 닫힌다(체계 §4.8.7)."""
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.write("documents/Implementation/u/f/feature_task/phase_01.md", "# P1\n")
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC_FRAGMENT)
            r.write("documents/Implementation/u/f/feature_task/phase_01.md",
                    "# P1\n판을 올리지 않는다 — 내부 표기만 바뀌었다.\n")
            self.assertNotIn(SPEC_RULE, r.fired())

    def test_작업_문서를_고쳐도_판정이_없으면_뜬다(self):
        """🔴 «파일을 고쳤나» 가 아니라 «그 판정을 적었나» 다 — 오탐의 반대쪽."""
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.write("documents/Works/x/work_task.md", "# 진척\n")
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC_FRAGMENT)
            r.write("documents/Works/x/work_task.md", "# 진척\n- [x] 1단계 끝\n")
            self.assertIn(SPEC_RULE, r.pending())

    def test_작업_문서_밖에_적으면_안_닫힌다(self):
        """판정은 «작업 문서» 에 남긴다 — 아무 데나 적어서 닫히면 흔적을 못 찾는다."""
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.write("documents/Reference/memo.md", "# 메모\n")
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC_FRAGMENT)
            r.write("documents/Reference/memo.md", "# 메모\n판을 올리지 않는다.\n")
            self.assertIn(SPEC_RULE, r.pending())

    def test_기존_규칙은_answered_by_에_영향받지_않는다(self):
        """🔴 새 키는 «선택» 이다 — 안 쓴 규칙의 동작이 바뀌면 안 된다."""
        with _Repo() as r:
            r.write("documents/Works/x/work_task.md", "# 진척\n")
            r.commit()
            r.write("documents/Works/x/work_task.md",
                    "# 진척\n판을 올리지 않는다.\n- [x] 끝\n")
            self.assertIn("work-task-updated", r.fired())

    def test_생성물만_바뀌면_판올림을_안_묻는다(self):
        """🔴 생성물은 «규격을 고친 것» 이 아니다 (Q-241).

        실측(2026-09-10 · 최근 60일): 이 규칙이 발동할 커밋 572 중
        «판을 안 올렸는데 트리거가 생성물뿐» 인 것이 278(49%) 이었다.
        절반이 소음이면 그 규칙은 곧 무시된다.
        """
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.write("documents/documentation_system/Tag.md", "# Tag\n")
            r.commit()
            r.write("documents/documentation_system/Tag.md", "# Tag\n| a | b |\n")
            self.assertNotIn(SPEC_RULE, r.fired())

    def test_규격_조각과_함께면_그대로_묻는다(self):
        """🔴 exclude 는 «트리거를 빼는» 것이지 규칙을 끄는 것이 아니다."""
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.write("documents/documentation_system/Tag.md", "# Tag\n")
            r.commit()
            r.write("documents/documentation_system/Tag.md", "# Tag\n| a | b |\n")
            r.write("documents/documentation_system/050_format.md", SPEC_FRAGMENT)
            self.assertIn(SPEC_RULE, r.pending())

    def test_ADR_에_적어도_닫힌다(self):
        """🔴 ADR 하나로 닫는 «기각» 은 작업 폴더를 안 만든다(doc-work §1.1).

        그 자리가 없으면 「안 올린다」를 적을 곳이 없어 규칙이 영영 안 접힌다.
        """
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.write("documents/Decisions/0001_x.md", "# ADR\n")
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC_FRAGMENT)
            r.write("documents/Decisions/0001_x.md", "# ADR\n판을 올리지 않는다.\n")
            self.assertNotIn(SPEC_RULE, r.pending())



# ── 억제 «표기» 를 넓혔다 (2026-09-11 · Q-244 · Phase 223) ──────────────────
#    🔴 재현 6/18 → 17/19. 좁게 쓰면 «현재형» 만 봤는데, 사람은 마감에 적으므로
#       과거형이 자연스럽다. 놓치던 까닭 넷을 각각 시험으로 박는다.

class TestEditionAnsweredByForms(unittest.TestCase):
    """판정이 «어떤 말투로» 적혀도 읽는다 (Q-244)."""

    def _silent(self, sentence: str) -> bool:
        with _Repo() as r:
            r.write(MIG_PATH, MIGRATION)
            r.write("documents/Works/x/work_task.md", "# 진척" + chr(10))
            r.commit()
            r.write("documents/documentation_system/050_format.md", SPEC_FRAGMENT)
            r.write("documents/Works/x/work_task.md", "# 진척" + chr(10) + sentence + chr(10))
            return SPEC_RULE not in r.fired()

    # ── 재현 — 실제로 저장소에 있던 말투다 ──────────────────────────

    def test_과거형을_읽는다(self):
        """🔴 본 시험 — 놓치던 것의 «아홉» 이 이 꼴이었다."""
        self.assertTrue(self._silent("판을 올리지 않았다 — 규격이 바뀐 것이 아니다."))

    def test_판_번호는_꼴을_읽는다(self):
        """삽입어(`번호`)와 조사 `는` 이 함께 낀 꼴."""
        self.assertTrue(self._silent("판 번호는 올리지 않았다 — 이미 하던 것의 명시다."))

    def test_강조_표기를_읽는다(self):
        """🔴 Phase 222 가 물린 자리 — 겹화살괄호가 낱말 사이에 낀다."""
        self.assertTrue(self._silent("## 판을 «안 올린다»"))

    def test_표_칸이_갈리면_못_읽는다(self):
        """🔴 «알려진 한계» 다 — 고치지 «않기로» 정했다 (2026-09-11 실측).

        「판을 올리나」와 「안 올린다」가 다른 칸에 있으면 사이가 길어 못 읽는다.
        사이를 24자까지 열면 재현이 19/19 가 되지만 **오탐이 둘 생긴다** —
        억제의 오탐은 «울어야 할 때 침묵하는 것» 이라 방향이 더 나쁘다.
        표로 적었으면 **꾸밈 없는 문장을 한 줄 더** 적는 것이 지금의 길이다.
        """
        self.assertFalse(self._silent("| 규격 판을 올리나 | **안 올린다** | 아래 |"))

    def test_종전_현재형도_그대로_읽는다(self):
        """회귀 — 넓히면서 옛 꼴을 잃지 않는다."""
        self.assertTrue(self._silent("판을 올리지 않는다 — 표기 정리다."))

    # ── 침묵하면 «안» 되는 자리 ─────────────────────────────────────

    def test_판정이_아니면_그대로_운다(self):
        """🔴 「판 올림」이 나온다고 판정이 아니다 — 맥락을 말하는 문장이다."""
        self.assertFalse(self._silent("생성기 차례는 판 올림 맥락에는 없다."))

    def test_판정을_안_적으면_그대로_운다(self):
        """대조군 — 아무 말도 없으면 물음이 살아 있어야 한다."""
        self.assertFalse(self._silent("- [x] 표기를 정리했다."))


class TestEditionAnsweredByTwins(unittest.TestCase):
    """🔴 두 규칙이 이 목록을 «각자» 갖는다 — 한쪽만 고치면 조용히 갈린다."""

    def test_두_규칙의_억제_표기가_같다(self):
        import yaml
        root = Path(__file__).resolve().parent.parent
        data = yaml.safe_load(
            (root / "documents" / "change_contract.yaml").read_text(encoding="utf-8"))
        got = {r["id"]: r["when"]["answered_by"]["content_re"]
               for r in data["rules"] if "answered_by" in r.get("when", {})}
        self.assertEqual(set(got), {SPEC_RULE, CODE_RULE}, "억제를 가진 규칙이 둘이 아니다")
        self.assertEqual(got[SPEC_RULE], got[CODE_RULE],
                         "두 규칙의 억제 표기가 갈렸다 — 한쪽만 고쳤다")


class EngineBasics(unittest.TestCase):
    """엔진 자신의 성질 — 사용 저장소가 엔진을 import 하지 않아도 되게 여기 둔다 (`Q-256` · 2026-09-14).

    🔴 `md_to_video` 의 시험이 엔진 «사본» 을 import 하다 사본이 걷히자 그 저장소의 시험 수집이 통째로 멈췄다.
       엔진은 이 저장소 한 곳에 살므로 그 성질의 시험도 여기 산다.
    """

    RULES = {"version": 1, "rules": [{
        "id": "demo", "title": "데모",
        "when": {"files": ["src/a.py"], "symbols": ["make_thing"]},
        "then": [{"path": "docs/a.md", "what": "표 갱신"}],
    }]}

    def test_매칭은_glob_과_폴더_꼴을_받는다(self):
        self.assertEqual(_matches(["documents/**"], ["documents/a/b.md"]), ["documents/a/b.md"])
        self.assertEqual(_matches(["src/a.py"], ["src/b.py"]), [])
        self.assertEqual(_matches(["*.md"], ["x.md"]), ["x.md"])

    def test_걸린_파일이_없으면_규칙을_건너뛴다(self):
        d = tempfile.mkdtemp()
        try:
            self.assertEqual(evaluate(Path(d), self.RULES, ["other/z.py"], None), [])
        finally:
            shutil.rmtree(d, ignore_errors=True)

    def test_all_은_조건을_무시한다(self):
        d = tempfile.mkdtemp()
        try:
            out = evaluate(Path(d), self.RULES, [], None, force_all=True)
            self.assertEqual([o["id"] for o in out], ["demo"])
        finally:
            shutil.rmtree(d, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()


@unittest.skipUnless(HAVE_GIT, "git 이 없다 — 이 시험은 «바뀐 줄» 을 git 으로 얻는다")
class CommonRuleLanguage(unittest.TestCase):
    """공통 규칙의 언어 — 설계 [DD-RM-05] «공통 규칙의 언어»(Q-509 3-3).

    🔴 판정선 셋 — 머리글 맞춤은 문서 언어 낱말로도 걸린다 · 본문 구절은 문서 언어 목록 + 한국어 목록 ·
       알림 글은 공통 규칙만 사전 이름으로(한국어 표시는 규칙 파일 글 그대로 · 고유 규칙은 파일 글).
    """

    def setUp(self):
        import display_language as DL
        import struct_words as SW
        self.DL, self.SW = DL, SW
        self.addCleanup(SW.bind, SW.BASE_LANGUAGE)
        self.addCleanup(DL.unbind)

    def _lang(self, r: "_Repo", lang: str) -> None:
        r.write(".doccheck.json", '{"doc_language": "%s"}' % lang)
        self.SW.bind_root(r.root)

    def test_영어_머리글로_설계를_신설해도_걸린다(self):
        with _Repo() as r:
            self._lang(r, "en")
            r.commit()
            r.write("documents/SDD/010_SDD_new.md", "# New\n\n| Item | Value |\n|---|---|\n| **Parent** | SyRS |\n")
            self.assertIn("design-header-to-syrs", r.fired())

    def test_영어_본문_구절은_영어_문서에서_걸린다(self):
        with _Repo() as r:
            self._lang(r, "en")
            r.write("documents/a.md", "# A\n")
            r.commit()
            r.write("documents/a.md", "# A\n\nCurrent bug: the export drops rows.\n")
            self.assertIn("doc-claims-bug", r.fired())

    def test_한국어_문서는_영어_구절로_걸리지_않는다(self):
        with _Repo() as r:
            self._lang(r, "ko")
            r.write("documents/a.md", "# A\n")
            r.commit()
            r.write("documents/a.md", "# A\n\nCurrent bug: the export drops rows.\n")
            self.assertNotIn("doc-claims-bug", r.fired())
            r.write("documents/a.md", "# A\n\n현재 버그: 행이 빠진다.\n")
            self.assertIn("doc-claims-bug", r.fired())

    def test_알림_글은_공통_규칙만_사전에서(self):
        import yaml
        raw = {x["id"]: x for x in yaml.safe_load(COMMON_CONTRACT.read_text(encoding="utf-8"))["rules"]}
        with _Repo() as r:
            r.write(".doccheck.json", '{"display_language": "ko"}')
            self.DL.bind(r.root)
            got = {x["id"]: x for x in evaluate(r.root, load_rules([COMMON_CONTRACT]), [], None, force_all=True)}
            self.assertEqual(got["doc-claims-bug"]["title"], raw["doc-claims-bug"]["title"])     # 한국어는 글 그대로
            self.assertEqual(got["doc-claims-bug"]["items"][0]["what"], raw["doc-claims-bug"]["then"][0]["what"])
            r.write(".doccheck.json", '{"display_language": "en"}')
            self.DL.bind(r.root)
            got = {x["id"]: x for x in evaluate(r.root, load_rules([COMMON_CONTRACT]), [], None, force_all=True)}
            self.assertTrue(got["doc-claims-bug"]["title"].startswith("Wrote "))
            own = r.write("own.yaml", "rules:\n  - id: doc-claims-bug\n    title: 고유 규칙 글\n"
                          "    when: {files: ['documents/**']}\n    then: [{path: a.md, what: 고유 할 일}]\n")
            got = {x["id"]: x for x in evaluate(r.root, load_rules([COMMON_CONTRACT, own]), [], None, force_all=True)}
            self.assertEqual(got["doc-claims-bug"]["title"], "고유 규칙 글")                    # 고유 규칙은 파일 글
