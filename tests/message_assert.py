# -*- coding: utf-8 -*-
"""시험이 알림의 «문장» 이 아니라 «이름» 을 단언하게 돕는다.

설계: documents/SDD/020_SDD_rule_monitoring/260_display_language.md §26.3<!--r368846094551--> (DD-RM-90)

시험은 문장을 손으로 적지 않는다 — 알림 이름과 값을 주면 사전이 그 언어의 문장을 만들고,
출력에 그 문장이 있는지 본다. 그래서 사전의 문장을 다듬어도 시험이 깨지지 않고,
언어를 더해도 시험이 늘지 않는다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import display_language as DL  # noqa: E402


def rendered(name: str, lang: str = DL.DEFAULT_LANGUAGE, **values: object) -> str:
    """그 언어 사전에서 꺼낸 문장 — 출력하는 자리가 내는 것과 같다."""
    return DL.message(name, lang, **values)


def assert_has_message(testcase, output: str, name: str,
                       lang: str = DL.DEFAULT_LANGUAGE, **values: object) -> None:
    """출력에 그 알림이 있나 — 실패하면 이름과 기대 문장을 함께 보인다."""
    want = rendered(name, lang, **values)
    testcase.assertIn(want, output, f"알림 {name}({lang}) 이 출력에 없다 — 기대: {want!r}")


def assert_no_message(testcase, output: str, name: str,
                      lang: str = DL.DEFAULT_LANGUAGE, **values: object) -> None:
    """출력에 그 알림이 없나."""
    want = rendered(name, lang, **values)
    testcase.assertNotIn(want, output, f"알림 {name}({lang}) 이 나오면 안 된다 — {want!r}")
