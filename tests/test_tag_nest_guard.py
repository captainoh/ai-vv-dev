# -*- coding: utf-8 -*-
"""도구가 «중첩형» 을 만들지 않는가 (체계 §5.3.1 · 요구 SR-55 · 예정 102).

중첩형은 링크의 «표시 글자» 안에 Tag 가 든 형태이고 규격 밖이다.
`검사 D15` 가 그것을 «재고» 있는데, 정작 그것을 만든 것이 사람이 아니라 도구였다 —
체계 §5.3.1 이 *"사람이 건 링크 위에 도구가 Tag 를 덧씌워 생겼다"* 고 적는다.

🔴 세 갈래를 2026-08-22 에 재현했고 2026-08-23 에 이 시험으로 굳혔다.
   갈래 하나(정규식이 경로를 못 읽던 것)는 `Phase 18` 에서 이미 막혔다.

🔴 «대조군» 을 함께 둔다 — 링크 표시 글자 «밖» 의 부착·갱신은 계속 돌아야 한다.
   경계를 잘못 그으면 중첩은 막히는데 정상 동작도 함께 멈춘다. 그것은 조용한 회귀다.

🔴 `TestCase` 로 쓴다 — 맨 함수로 쓰면 `unittest discover` 가 수집하지 않는다.
   실측(2026-08-23): `unittest` 457건 · `pytest` 588건으로 **131건이 안 돈다.**
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GEN = REPO / "scripts" / "gen_tags.py"

SEC = "478213905566"     # 절 닻 — 제목 층이 둘 이상
FILE = "725539448784"    # 파일 닻 — 제목 층 하나(H1)라 «부착» 대상이다


class NestGuard(unittest.TestCase):
    """한 줄을 넣고 `--sync-refs` 를 돌린 뒤 그 줄이 어떻게 됐나를 본다."""

    def sync(self, line: str, *args: str) -> str:
        with tempfile.TemporaryDirectory() as td:
            docs = Path(td) / "documents"
            (docs / "documentation_system").mkdir(parents=True)
            (docs / "documentation_system" / "03b.md").write_bytes(
                f"## 9.9 새 이름 [체계 §10.9]<!--t{SEC}-->\n".encode("utf-8"))
            (docs / "guide.md").write_bytes(
                f"# 안내 [안내]<!--t{FILE}-->\n".encode("utf-8"))
            target = docs / "a.md"
            target.write_bytes((line + "\n").encode("utf-8"))
            subprocess.run([sys.executable, str(GEN), "--root", td,
                            "--sync-refs", *args],
                           capture_output=True, text=True, encoding="utf-8")
            return target.read_text(encoding="utf-8").rstrip("\n")

    # ── 세 갈래 — 링크 표시 글자 «안» 은 손대지 않는다 ──────────────

    def test_infer_does_not_nest_inside_link_text(self) -> None:
        """갈래 1 — 추론이 표시 글자 안 평문 절 번호를 치환해 «없던» 중첩을 만든다.

        `[체계 §10.9 를 본다](…)` → `[[체계 §10.9]<!--r…--> 를 본다](…)`
        🔴 원본에는 중첩이 «없었다» — 도구가 만든 것이다.
        """
        line = "[체계 §10.9 를 본다](documentation_system/03b.md) 다"
        self.assertEqual(self.sync(line, "--auto-key"), line)

    def test_attach_does_not_touch_inside_link_text(self) -> None:
        """갈래 2 — 부착이 표시 글자 안 참조에 경로를 넣는다. 기본 실행에서 돈다.

        이미 중첩인 줄이라 «만드는» 것은 아니지만, 도구가 그 자리를 **건드린다.**
        고칠 사람이 볼 자리를 도구가 먼저 바꾸면 무엇이 원본이었는지 잃는다.
        """
        line = f"[앞 [안내]<!--r{FILE}--> 뒤](documentation_system/03b.md) 다"
        self.assertEqual(self.sync(line), line)

    def test_prefix_migration_does_not_touch_inside_link_text(self) -> None:
        """갈래 3 — 옛 접두형이 링크 «안» 에 있으면 이행이 그것을 다시 쓴다.

        접두형 이행은 옳은 동작이지만(체계 §5.3.1 v8.105), 표시 글자 «안» 에서는
        중첩을 갱신하는 셈이 되어 규격 밖 형태가 **살아남는다.**
        """
        line = f"[체계 §2.1[구성]<!--r{SEC}--> 참고](documentation_system/03b.md) 다"
        self.assertEqual(self.sync(line), line)

    # ── 대조군 — 표시 글자 «밖» 은 종전대로 돈다 (계획서 V4) ────────

    def test_attach_still_works_outside_link_text(self) -> None:
        """🔴 부착 자리는 `]` 바로 뒤라 표시 글자 «밖» 이다 — 계속 돌아야 한다."""
        got = self.sync(f"[안내]<!--r{FILE}--> 다")
        self.assertEqual(got, f"[안내](guide.md)<!--r{FILE}--> 다")

    def test_section_number_still_follows_outside_link_text(self) -> None:
        """대조군 — 경로형의 절 번호 갱신(`Phase 18` 이 살린 것)이 죽지 않는다."""
        got = self.sync(f"[체계 §2.1](documentation_system/03b.md)<!--r{SEC}--> 다")
        self.assertEqual(
            # 🔴 «§9.9» 다 — 별명이 대괄호가 아니라 «실제 절 번호» 에서 나온다(v8.194).
            got, f"[체계 §9.9](documentation_system/03b.md)<!--r{SEC}--> 다")


if __name__ == "__main__":
    unittest.main()
