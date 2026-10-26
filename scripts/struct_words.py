# -*- coding: utf-8 -*-
"""구조 낱말 뒤의 병기를 떼고 견준다 — 공용 함수.

설계: documents/SDD/020_SDD_rule_monitoring/220_structural_words.md §22.1<!--r371928992937--> (DD-RM-59)

구조 낱말은 검사기와 생성기가 «낱말 그대로» 찾는 말이다 — 구역 제목 · 머리글 표 열쇠 · 대기열 절 이름.
병기는 그 뒤에 다른 언어를 괄호로 덧붙인 꼴이다 — `변경이력(Change History)` · `진입점 (Entry Point)`.

🔴 자리마다 정규식을 따로 고치지 않는다 — 낱말을 찾는 자리가 이 모듈을 지난다.
   구역 제목은 «여기서 절이 끝난다» 는 경계 표지로도 쓰여, 한 자리만 빠져도 다른 검사가 엉뚱한 절에서 운다.
🔴 표준 라이브러리만 쓴다 — `check_docs.py` 는 생성기 전용 `gen_common` 을 가져오지 않는다.
"""
from __future__ import annotations

import re

# 끝의 괄호 한 묶음 — 병기의 꼴이다. 정규식 조각으로도 쓴다(굵은 글씨 «안» 처럼 $ 로 끝나지 않는 자리).
GLOSS = r"(?:\s*\([^()]*\))?"
_TAIL = re.compile(r"\s*\([^()]*\)\s*$")


def strip_gloss(text: str) -> str:
    """끝의 괄호 병기를 한 번 뗀다 — 떼고 남은 것이 비면 원문 그대로."""
    m = _TAIL.search(text)
    if not m:
        return text
    head = text[:m.start()]
    return head if head.strip() else text


def heading_re(word: str, level: int) -> str:
    """번호와 병기를 모두 받는 제목 정규식 — `## 3. 완료 (Done)` 도 `## 완료` 로 본다."""
    return rf"^#{{{level}}}\s*(?:\d+\.\s*)?{re.escape(word)}{GLOSS}\s*$"
