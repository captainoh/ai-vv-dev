# -*- coding: utf-8 -*-
"""표면 검사의 «좌표 실재» 대조 — 빈 줄이 통과하던 것을 막는다 (2026-08-26).

🔴 종전에는 `lo <= n <= hi` 범위로만 재어 **빈 줄 좌표가 통과했다**
   (실측: `010_categories.md` L76 · 검토자가 빈 줄을 근거로 냈다).
   빈 줄은 근거가 될 수 없다 — 「그 문서에 있나」의 답이 «있다» 가 되면 안 된다.

🔴 «없는 줄» 과 «물을 수 없는 줄» 은 다르다 — 둘 다 버리지만 말이 다르다.
   앞엣것은 지어내기이고 뒤엣것은 **검토자가 엉뚱한 자리를 봤다**는 신호다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_surface as S  # noqa: E402

DOC = """---
type: sdd
updated: 2026-08-26
status: reviewed
---

# 시험용 설계

본문 첫 줄이다.

`검사 D15` 를 부른다.

```python
IT-01 = "펜스 안이라 묻지 않는다"
```

마지막 본문 줄이다.

## 변경이력

- **2026-08-26** — 여기는 변경이력이라 묻지 않는다.
"""


def _write(tmp: Path) -> str:
    d = tmp / "documents" / "SDD"
    d.mkdir(parents=True)
    (d / "x.md").write_text(DOC, encoding="utf-8")
    return "documents/SDD/x.md"


def _grade(tmp: Path, rel: str, line: int):
    ans = f"ITEM C1 JUDGE Yes LINES L{line}\n"
    return S.verify(tmp, rel, "SDD", ["C1"], ans)[0]


def test_blank_line_is_rejected(tmp_path: Path) -> None:
    """빈 줄은 «물을 수 있는 줄» 이 아니다 — 이 시험이 막는 실제 사고다."""
    rel = _write(tmp_path)
    item, grade, why = _grade(tmp_path, rel, 8)      # 빈 줄
    assert grade == "오류", (grade, why)
    assert "물을 수 있는 줄이 아니다" in why


def test_missing_line_says_so(tmp_path: Path) -> None:
    """파일에 아예 없는 줄은 «지어내기» 다 — 말이 달라야 한다."""
    rel = _write(tmp_path)
    _, grade, why = _grade(tmp_path, rel, 999)
    assert grade == "오류", (grade, why)
    assert "그 문서에 없는 줄" in why


def test_fence_line_is_rejected(tmp_path: Path) -> None:
    """코드 펜스 «안» 은 묻지 않은 자리다 — 근거로 받지 않는다."""
    rel = _write(tmp_path)
    _, grade, why = _grade(tmp_path, rel, 14)        # 펜스 안
    assert grade == "오류", (grade, why)
    assert "물을 수 있는 줄이 아니다" in why


def test_real_line_still_passes(tmp_path: Path) -> None:
    """🔴 좁히면서 «지금 통과하던 것» 까지 막으면 안 된다."""
    rel = _write(tmp_path)
    _, grade, _ = _grade(tmp_path, rel, 11)          # `검사 D15` 가 있는 줄 = C1 후보
    assert grade == "통과"
