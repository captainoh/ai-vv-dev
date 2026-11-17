# -*- coding: utf-8 -*-
"""접점 시험 자동화 — `IT-02` · `IT-12` · `IT-13` · `IT-33` · `IT-44`.

**단위 시험과 성격이 다르다.** 여기 있는 것은 합성 자료가 아니라
**이 장치의 «실제 배포 상태»** 를 본다. 그래서 파일을 갈라 두었다.

🔴 **대상이 없으면 «건너뛴다»(skip)** — 실패가 아니다.
   이 저장소는 여러 장치·여러 CLI 로 배포되고, 어떤 장치는 그 CLI 를 안 쓴다.
   없는 것을 실패로 보고하면 **초록이 아닌 상태가 정상이 되어** 곧 무시된다.

🔴 **배포를 «실행하지» 않는다.** 셋 다 읽기만 한다.
   `IT-06`(마커 밖 보존)은 여기 없다 — `test_merge_block.py` 가 합성한 파일로 자동으로 잰다.
"""

from __future__ import annotations

import hashlib
import re
import unittest
from pathlib import Path

from helpers import REPO

WORKSPACE = REPO.parent          # ai_agent_skills 의 부모가 작업공간 루트다
PLACEHOLDER = re.compile(r"\$\{[A-Z_]+\}")

MARK_BEGIN = "ai_agent_skills"   # 마커 판정 — 여는 줄에 `>>>`, 닫는 줄에 `<<<`


def marker_block(path: Path) -> list[str] | None:
    """merge-block 마커 «사이» 만 잘라 낸다. 마커가 없으면 None."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    b = e = None
    for i, ln in enumerate(lines):
        if MARK_BEGIN in ln and ">>>" in ln:
            b = i
        elif MARK_BEGIN in ln and "<<<" in ln:
            e = i
    if b is None or e is None or e <= b:
        return None
    return lines[b + 1:e]


def need(path: Path) -> Path:
    if not path.exists():
        raise unittest.SkipTest(f"대상이 없다 — 이 장치에 배포되지 않았다: {path}")
    return path


class TestMarkerBlocks(unittest.TestCase):
    """`IT-12` — 작업 원칙이 두 파일에서 갈라지지 않는가 (`SR-09`).

    🔴 `IT-10` 은 두 파일이 «놓였는지» 만 본다. **내용이 같은지는 안 본다** —
       실제로 `WP-21` 스냅샷 예외가 **한 달 가까이 한쪽에만** 있었다(2026-07-30 신설 근거).
    """

    def test_claude_and_gemini_blocks_are_identical(self):
        a = marker_block(need(WORKSPACE / "CLAUDE.md"))
        g = marker_block(need(WORKSPACE / "GEMINI.md"))
        if a is None or g is None:
            self.skipTest("마커 구간이 없다 — 부트스트랩 전이다")
        ha = hashlib.sha256("\n".join(a).encode()).hexdigest()
        hg = hashlib.sha256("\n".join(g).encode()).hexdigest()
        self.assertEqual(ha, hg,
                         f"마커 «안» 이 다르다 — CLAUDE {len(a)}줄 / GEMINI {len(g)}줄. "
                         "마커 밖(부록·변경이력)은 비교 대상이 아니다")

    def test_marker_block_is_not_empty(self):
        """빈 구간이 «같다» 로 통과하는 것을 막는다."""
        a = marker_block(need(WORKSPACE / "CLAUDE.md"))
        if a is None:
            self.skipTest("마커 구간이 없다")
        self.assertGreater(len(a), 50, "마커 구간이 지나치게 짧다 — 주입이 깨졌을 수 있다")


CODEX_DOC_LIMIT = 32768   # Codex `project_doc_max_bytes` 기본값 — 프로젝트 층을 «합쳐서» 자른다


def repo_agents() -> list[Path]:
    """작업공간 바로 아래 저장소의 `AGENTS.md` 중 «적용기가 관리하는» 것 — 마커가 있는 파일."""
    out = []
    for d in sorted(p for p in WORKSPACE.iterdir() if p.is_dir() and (p / ".git").exists()):
        f = d / "AGENTS.md"
        if f.is_file() and marker_block(f) is not None:
            out.append(f)
    return out


class TestRepoAgents(unittest.TestCase):
    """`IT-33` — Codex 가 읽는 저장소 `AGENTS.md` 가 작업 원칙과 같고 상한 안인가 (`SR-128` · `SR-129`).

    🔴 `IT-12` 와 축이 다르다 — 저쪽은 두 작업공간 파일이 «같은가», 이쪽은 원칙이 Codex 자리에 «닿는가» 다.
    🔴 git 이 추적하는 `AGENTS.md` 는 적용기가 건너뛴다(ADR-0040) — 마커가 없어 여기서도 대상이 아니다.
       그 저장소가 빠졌다는 사실은 적용기의 `-Validate` 가 알린다.
    """

    def test_repo_agents_blocks_match_workspace(self):
        ref = marker_block(need(WORKSPACE / "CLAUDE.md"))
        files = repo_agents()
        if ref is None or not files:
            self.skipTest("저장소 AGENTS.md 가 없다 — 적용기를 돌리기 전이다")
        for f in files:
            with self.subTest(repo=f.parent.name):
                self.assertEqual(marker_block(f), ref,
                                 "마커 «안» 이 작업공간 CLAUDE.md 와 다르다 — 적용기를 다시 돌린다")

    def test_repo_agents_within_codex_limit(self):
        files = repo_agents()
        if not files:
            self.skipTest("저장소 AGENTS.md 가 없다 — 적용기를 돌리기 전이다")
        for f in files:
            with self.subTest(repo=f.parent.name):
                self.assertLessEqual(f.stat().st_size, CODEX_DOC_LIMIT,
                                     "Codex 가 뒤(저장소 고유 지시)를 자른다 — SR-129")


ANTIGRAVITY_DOC_LIMIT = 24000   # Antigravity 대화형이 작업공간 `GEMINI.md` 를 싣는 앞 바이트(2026-09-15 실측)
TAIL_RESERVE = 2000             # 마커 밖 꼬리 몫 — 2026-11-17 꼬리 1,490 + 작업공간 고유 규약에 적을 몫(확신도 낮음)
TEMPLATE = REPO / "profiles" / "workspace" / "CLAUDE.template.md"
APPLICATOR = REPO / "install" / "bootstrap_profile.ps1"
PROFILE_BEGIN = "<!-- >>> ai_agent_skills profile >>> -->"
PROFILE_END = "<!-- <<< ai_agent_skills profile <<< -->"


def marker_section_bytes(template: bytes) -> int:
    """템플릿이 주입되면 마커 구간이 몇 바이트가 되나 — 마커 두 줄과 그 앞뒤 줄바꿈 둘을 더한다.

    닻을 참조로 낮추는 치환(`t` → `r`)은 길이를 바꾸지 않는다(설계 DD-TM-04).
    2026-11-17 작업공간 `GEMINI.md` 의 끝 마커 끝 자리(22,367)와 바이트까지 같다.
    """
    return len(template) + len(PROFILE_BEGIN.encode()) + len(PROFILE_END.encode()) + 2


def within_template_budget(template: bytes) -> bool:
    return marker_section_bytes(template) <= ANTIGRAVITY_DOC_LIMIT - TAIL_RESERVE


class TestAntigravityLoad(unittest.TestCase):
    """`IT-44` — Antigravity 가 읽는 작업공간 `GEMINI.md` 가 상한 안이고 템플릿이 예산 안인가 (`SR-219`).

    🔴 `IT-33` 과 CLI 가 다르다 — 저쪽은 Codex 의 저장소 `AGENTS.md`, 이쪽은 작업공간 `GEMINI.md` 다.
    🔴 템플릿 예산은 저장소 안 파일이라 어디서나 돈다 — 작업공간이 없는 장치에서는 `GEMINI.md` 몫만 건너뛴다.
    🔴 상한 값 자체(대화형 실측)는 여기서 못 잰다 — 시험 계획 §4 의 수동 몫이다.
    """

    def test_workspace_gemini_within_limit(self):
        g = need(WORKSPACE / "GEMINI.md")
        self.assertLessEqual(g.stat().st_size, ANTIGRAVITY_DOC_LIMIT,
                             "Antigravity 가 꼬리(작업공간 고유 규약부터)를 자른다 — SR-219")

    def test_template_within_budget(self):
        n = marker_section_bytes(TEMPLATE.read_bytes())
        self.assertTrue(within_template_budget(TEMPLATE.read_bytes()),
                        f"주입될 마커 구간 {n} 바이트 — 예산 {ANTIGRAVITY_DOC_LIMIT - TAIL_RESERVE}"
                        f"(상한 {ANTIGRAVITY_DOC_LIMIT} − 꼬리 예비분 {TAIL_RESERVE})을 넘는다")

    def test_budget_rejects_a_template_over_budget(self):
        """돌연변이 — 예산을 한 바이트 넘긴 사본을 판정이 실제로 거절하는가."""
        over = ANTIGRAVITY_DOC_LIMIT - TAIL_RESERVE - marker_section_bytes(b"") + 1
        self.assertTrue(within_template_budget(b"x" * (over - 1)))
        self.assertFalse(within_template_budget(b"x" * over))
        self.assertFalse(within_template_budget(TEMPLATE.read_bytes() + b"x" * 3000))

    def test_applicator_and_test_share_the_limit(self):
        m = re.search(r"^\$AntigravityDocLimit\s*=\s*(\d+)", APPLICATOR.read_text(encoding="utf-8"), re.M)
        self.assertIsNotNone(m, "적용기에 $AntigravityDocLimit 이 없다 — 크기 판정이 빠졌다")
        self.assertEqual(int(m.group(1)), ANTIGRAVITY_DOC_LIMIT,
                         "적용기와 시험의 상한 값이 다르다 — 한쪽만 운다(설계 DD-TM-06 곁 «상한 값»)")


class TestPlaceholders(unittest.TestCase):
    """`IT-13` — 치환되지 않은 플레이스홀더가 «산출물» 에 남지 않는가 (`SR-14`).

    🔴 **간접층은 실패를 조용히 통과시킨다.** 치환 안 된 `${WORKSPACE_ROOT}` 가
       오류 없이 살아남은 실사고가 있다 — **읽는 주체가 없으면 아무도 모른다.**
    🔴 `profiles/` **원본에는 남아 있는 것이 정상**이다. 그래서 대상에 넣지 않는다.
    """

    OUTPUTS = (
        "CLAUDE.md",
        "GEMINI.md",
        ".claude/settings.local.json",
    )

    def test_workspace_outputs_are_expanded(self):
        checked = 0
        for rel in self.OUTPUTS:
            f = WORKSPACE / rel
            if not f.exists():
                continue
            checked += 1
            left = PLACEHOLDER.findall(f.read_text(encoding="utf-8", errors="replace"))
            self.assertEqual(left, [], f"{rel} 에 치환 안 된 플레이스홀더: {left}")
        if not checked:
            self.skipTest("작업공간 산출물이 없다 — 부트스트랩 전이다")

    def test_global_settings_is_expanded(self):
        f = Path.home() / ".claude" / "settings.json"
        need(f)
        left = PLACEHOLDER.findall(f.read_text(encoding="utf-8", errors="replace"))
        self.assertEqual(left, [], f"전역 설정에 치환 안 된 플레이스홀더: {left}")

    def test_profile_sources_still_have_placeholders(self):
        """반대쪽 — 원본에는 **있어야 한다.** 없으면 치환 대상 자체가 사라진 것이다."""
        src = REPO / "profiles"
        found = any(PLACEHOLDER.search(p.read_text(encoding="utf-8", errors="replace"))
                    for p in src.rglob("*") if p.is_file())
        self.assertTrue(found, "profiles/ 원본에 플레이스홀더가 하나도 없다 — 규약이 바뀌었나")


def _norm_hash(p: Path) -> str:
    """«선언된 변환» 을 걷어 낸 뒤의 해시 (2026-09-09 · SDD §16.3 · DD-RM-36).

    배포기가 사본에서 **닻을 참조로 낮춘다.** 그래서 원본과 사본은 이제
    바이트로 같지 않다 — 「같다」의 뜻이 «변환을 걷어 내면 같다» 로 바뀌었다.

    🔴 **양쪽에 같은 정규화를 건다** — 그래서 이 시험은 «사본에 닻이 남았나» 는
       못 본다. 그 축은 `검사 D15`(`check_deploy_tags`)가 갖는다.
       한 시험에 둘을 물리면 어느 쪽이 깨졌는지 못 가른다.
    """
    raw = p.read_bytes().replace(b"<!--t", b"<!--r")
    return hashlib.sha256(raw).hexdigest()


class TestDeployMatrix(unittest.TestCase):
    """`IT-02` — 선언한 대로 배치됐는가 (`SR-01`·`SR-02`).

    🔴 **`manifest.yaml` 이 정본이고 시험은 그것을 읽는다.** 목록을 여기 옮겨 적으면
       규칙이 늘 때마다 갈라진다 — 「목록이 낡는 것」(`SR-35`)을 시험에서 되풀이하지 않는다.
    🔴 `enabled: false` 인 CLI 와 root 가 없는 CLI 는 **건너뛴다.**
    🔴 **`local.config.yaml` 을 함께 읽는다** — 설치기가 그것으로 `enabled` 를 덮기 때문이다.
       manifest 만 믿으면 그 장치에서만 켜 둔 CLI 의 누락이 **통째로 안 보인다**
       (2026-08-04 실측 — `codex` 가 manifest 에서 `false` 인데 실제로는 배포되고 있었다).
       그 파일은 git 미추적이라 다른 장치엔 없다 — 없으면 manifest 만 쓴다.
    """

    @classmethod
    def setUpClass(cls):
        try:
            import yaml
        except ImportError:
            raise unittest.SkipTest("pyyaml 이 없다 — 이 시험만 건너뛴다(표준 라이브러리 밖)")
        cls.mf = yaml.safe_load((REPO / "manifest.yaml").read_text(encoding="utf-8"))
        local = REPO / "local.config.yaml"
        if local.is_file():
            ov = yaml.safe_load(local.read_text(encoding="utf-8")) or {}
            for name, patch in (ov.get("clis") or {}).items():
                cls.mf.setdefault("clis", {}).setdefault(name, {}).update(patch or {})

    def _cli_root(self, name: str) -> Path | None:
        cli = (self.mf.get("clis") or {}).get(name)
        if not cli or not cli.get("enabled"):
            return None
        root = str(cli.get("root", "")).replace("~", str(Path.home()), 1)
        p = Path(root)
        return p if p.is_dir() else None

    def test_declared_targets_exist(self):
        """선언한 대상이 실제로 배치돼 있는가 — 모드마다 «무엇이 있어야 하나» 가 다르다."""
        missing, checked = [], 0
        for rule in self.mf.get("rules") or []:
            mode = rule.get("mode", "")
            for cli, rel in (rule.get("map") or {}).items():
                root = self._cli_root(cli)
                if root is None:
                    continue
                dest = root / str(rel)
                if mode == "copy-file":
                    checked += 1
                    if not dest.is_file():
                        missing.append(f"{rule.get('id')} → {cli}:{rel} (파일 없음)")
                elif rule.get("granularity") == "per-item":
                    src = REPO / str(rule.get("src", "")).rstrip("/")
                    if not src.is_dir():
                        continue
                    for item in sorted(p for p in src.iterdir() if p.is_dir()):
                        checked += 1
                        if not (dest / item.name).exists():
                            missing.append(f"{rule.get('id')} → {cli}:{rel}/{item.name}")
                else:
                    checked += 1
                    if not dest.exists():
                        missing.append(f"{rule.get('id')} → {cli}:{rel}")
        if not checked:
            self.skipTest("enabled 이면서 root 가 있는 CLI 가 없다")
        self.assertEqual(missing, [],
                         f"선언과 배치가 어긋난다 {len(missing)}건 — install.ps1 재실행이 필요할 수 있다")

    def test_copy_deployments_match_the_repo(self):
        """copy 배포본이 저장소와 «같은가» — 해시로 잰다 (ADR-0024 · SDD §1.3).

        🔴 **어긋날 수 있는 배포는 copy 하나뿐이다.** junction 과 directory 소스는
           저장소가 곧 실물이라 대조할 것이 없다 — 그래서 mode 로 거른다.
        🔴 이 시험이 `version:` 을 대신한다. 그 필드는 «사람이 올려야» 잡혔고,
           올리지 않는 것이 바로 잡으려던 문제였다(순환). 해시는 규율을 요구하지 않는다.
        🔴 «내용» 만 본다 — 시각·권한은 배포 방식마다 달라 판정에 못 쓴다.
        """
        stale, checked = [], 0
        for rule in self.mf.get("rules") or []:
            if rule.get("mode") != "copy":
                continue
            src_root = REPO / str(rule.get("src", "")).rstrip("/")
            if not src_root.is_dir():
                continue
            # 🔴 배포 단위는 «폴더» 다 — `granularity: per-item` 이 그렇게 정한다.
            #    루트를 통째로 훑으면 `skills/.doc_warnings.json`(생성물)·`README.md` 처럼
            #    «배포 대상이 아닌» 파일까지 세어 첫 실행부터 거짓으로 운다(2026-08-29 실측).
            items = [p for p in sorted(src_root.iterdir()) if p.is_dir()]
            for cli, rel in (rule.get("map") or {}).items():
                root = self._cli_root(cli)
                if root is None:
                    continue
                for f in sorted(x for d in items for x in d.rglob("*")):
                    if not f.is_file() or "__pycache__" in f.parts:
                        continue
                    dest = root / str(rel) / f.relative_to(src_root)
                    checked += 1
                    if not dest.is_file():
                        stale.append(f"{rule.get('id')} → {cli}:{dest.name} (없다)")
                    elif _norm_hash(dest) != _norm_hash(f):
                        stale.append(f"{rule.get('id')} → {cli}:{f.relative_to(src_root)}")
        if not checked:
            self.skipTest("copy 모드로 배포되는 CLI 가 없다")
        self.assertEqual(stale, [],
                         f"배포본이 저장소와 다르다 {len(stale)}건 — install.ps1 을 다시 돌린다")

    def test_manifest_declares_at_least_one_rule(self):
        """정본이 비면 위 시험이 «전부 통과» 로 보인다."""
        self.assertTrue(self.mf.get("rules"), "manifest.yaml 에 배포 규칙이 없다")

    def test_manifest_shape_is_as_expected(self):
        """이 시험이 «전제하는 모양» 을 확인한다 — 스키마가 바뀌면 위 시험이 조용히 빈다.

        🔴 변경 계약은 «문서 사이» 만 본다. `manifest.yaml` 형식이 바뀌어도
           `tests/` 를 함께 보라고 짚어 줄 규칙이 없다 — 그 자리를 이 시험이 메운다.
           키가 사라지면 `.get()` 이 조용히 빈 값을 돌려주어 **「전부 통과」로 보인다.**
        """
        clis = self.mf.get("clis")
        self.assertIsInstance(clis, dict, "clis 가 없다 — CLI 별 root/enabled 를 못 읽는다")
        for name, cfg in clis.items():
            self.assertIn("root", cfg, f"clis.{name} 에 root 가 없다")
            self.assertIn("enabled", cfg, f"clis.{name} 에 enabled 가 없다")
        for rule in self.mf["rules"]:
            self.assertIn("id", rule, f"규칙에 id 가 없다: {rule}")
            self.assertTrue(rule.get("map") or rule.get("mode") == "none",
                            f"규칙 {rule.get('id')} 에 map 이 없다 — 어디로 가는지 알 수 없다")


if __name__ == "__main__":
    unittest.main()
