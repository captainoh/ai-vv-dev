# -*- coding: utf-8 -*-
"""규격버전 이행표의 경로 — 상수 하나.

설계: documents/SDD/020_SDD_rule_monitoring/020_overview.md §2.4<!--r252669589737--> (DD-RM-86)

이행표는 생성기(`gen_migration_table.py`)가 줄을 세우고, 검사기(`check_docs.py` 의 `check_doc_size`)가
그 문서를 크기 문턱에서 뺀다 — 둘이 같은 경로를 봐야 한다.

🔴 경로를 자리마다 따로 적지 않는다 — 생성기와 검사기가 이 상수를 들여온다.
🔴 표준 라이브러리만 쓴다 — `check_docs.py` 는 생성기 전용 `gen_common` 을 가져오지 않는다
   (`struct_words.py` · `doc_scope.py` 와 같은 경계). 그래서 상수를 생성기에 두지 않는다.
"""
from __future__ import annotations

TABLE_REL = "documents/documentation_system/migration_table.md"
