# -*- coding: utf-8 -*-
"""알림 사전 대조 — 고를 수 있는 언어마다 같은 이름 · 같은 자리표시.

설계: documents/SDD/020_SDD_rule_monitoring/260_display_language.md §26.3<!--r368846094551--> (DD-RM-90)
요구: SR-224(언어마다 모든 알림 문장) · SR-225(언어를 더할 때 코드를 고치지 않는다)
시험 계획: IT-47(알림 이름과 사전)의 대조 몫 — 코드의 값 없는 호출과 사전 자리표시의 대조(Q-558) · 값을 넘기는 호출의 대조(Q-559) 포함
"""
from __future__ import annotations

import ast
import json
import re
import shutil
import string
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import display_language as DL  # noqa: E402


def _fields(text: str) -> set[str]:
    return {f for _, f, _, _ in string.Formatter().parse(text) if f}


SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
BARE_CALL = re.compile(r'DL\.t\(\s*"([^"]+)"\s*\)')  # 값 없이 부르는 호출 — Phase 317 의 대조가 쓴 꼴


def _value_slots(text: str) -> list[str]:
    """부르는 쪽이 값을 넘겨야 하는 자리표시 — `{@…}` 구조 낱말은 `DL` 이 스스로 채우므로 뺀다."""
    return sorted(f for f in _fields(text) if not f.startswith("@"))


def _bare_misses(sources: list[tuple[str, str]], book: dict[str, str]) -> list[tuple[str, str, list[str]]]:
    """값 없이 부르는데 그 이름의 사전 문장에 값 자리표시가 남은 호출 — (출처, 이름, 자리표시)."""
    out = []
    for origin, text in sources:
        for m in BARE_CALL.finditer(text):
            slots = _value_slots(book.get(m.group(1), ""))
            if slots:
                out.append((origin, m.group(1), slots))
    return out

# ── 값을 넘기는 호출 — `ast` 로 읽는다(Q-559 · Phase 10) ────────────────────
#   정규식은 여러 줄 호출 · 조건식 이름 · 감싸개 함수를 못 읽는다.
#   훑는 자리는 `scripts/` · `hooks/` 다 — `skills/*/scripts/` 는 뺐다(감싸개 꼴이 달라 따로 볼 일 · 조정자 승인 4).
VALUED_ROOTS = (SCRIPTS, SCRIPTS.parent / "hooks")
_DL_MODULES = {"DL", "D"}          # `import display_language as DL` · 한 곳은 `as D`
_NOT_VALUES = {"doc_lang"}         # `DL.message` 의 언어 인자 — 자리표시가 아니다


def _is_dl_call(node: ast.AST) -> bool:
    return (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name) and node.func.value.id in _DL_MODULES
            and node.func.attr in ("t", "message"))


def _wrappers(tree: ast.AST) -> dict[str, int]:
    """이름을 받아 `DL.t(이름, **값)` 으로 넘기는 함수 → 그 이름이 몇째 위치 인자인가(`finding` · 훅의 `_m`)."""
    out: dict[str, int] = {}
    for f in ast.walk(tree):
        if not isinstance(f, ast.FunctionDef) or f.args.kwarg is None:
            continue
        params = [a.arg for a in f.args.posonlyargs + f.args.args]
        for n in ast.walk(f):
            if (_is_dl_call(n) and n.args and isinstance(n.args[0], ast.Name) and n.args[0].id in params
                    and any(k.arg is None for k in n.keywords)):
                out[f.name] = params.index(n.args[0].id)
    return out


def _names_of(node: ast.AST) -> list[str] | None:
    """이름 자리의 식 → 고를 수 있는 이름들 — 상수 하나 · 두 갈래가 다 상수인 조건식. 못 풀면 None."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.IfExp):
        a, b = _names_of(node.body), _names_of(node.orelse)
        return a + b if a is not None and b is not None else None
    return None


def _collect_calls(sources: list[tuple[str, str]]) -> tuple[list[tuple[str, int, str, set[str]]], int]:
    """정적으로 풀리는 알림 호출 — (출처, 줄, 이름, 넘긴 값 이름) 목록과 못 푼 호출 수."""
    calls: list[tuple[str, int, str, set[str]]] = []
    unresolved = 0
    for origin, text in sources:
        tree = ast.parse(text)
        wrappers = _wrappers(tree)
        for n in ast.walk(tree):
            if not isinstance(n, ast.Call):
                continue
            if _is_dl_call(n):
                at = 0
            elif isinstance(n.func, ast.Name) and n.func.id in wrappers:
                at = wrappers[n.func.id]
            else:
                continue
            names = _names_of(n.args[at]) if len(n.args) > at else None
            keys = [k.arg for k in n.keywords]
            if names is None or None in keys:       # 변수 이름 · `**dict` — 세기만 한다
                unresolved += 1
                continue
            given = set(keys) - _NOT_VALUES
            calls += [(origin, n.lineno, name, given) for name in names]
    return calls, unresolved


def _missing_values(sources: list[tuple[str, str]], book: dict[str, str]) -> list[tuple[str, int, str, list[str]]]:
    """넘기지 않은 값 자리표시가 남는 호출 — (출처, 줄, 이름, 빠진 자리표시). 남는 값은 허용한다(버려질 뿐 찍히지 않는다)."""
    out = []
    for origin, line, name, given in _collect_calls(sources)[0]:
        missing = sorted(set(_value_slots(book.get(name, ""))) - given)
        if missing:
            out.append((origin, line, name, missing))
    return out


class Catalogs(unittest.TestCase):
    """기준 언어(한국어) 사전과 이름 · 자리표시 집합이 같아야 한다."""

    def setUp(self):
        self.books = {lang: DL.catalog(lang) for lang in DL.available()}

    def test_한국어와_영어가_있다(self):
        self.assertIn("ko", self.books)
        self.assertIn("en", self.books)

    def test_이름_집합이_같다(self):
        base = set(self.books["ko"])
        for lang, book in self.books.items():
            self.assertEqual(set(book), base, f"{lang} 사전의 이름이 한국어와 다르다")

    def test_자리표시가_같다(self):
        for name, text in self.books["ko"].items():
            for lang, book in self.books.items():
                self.assertEqual(_fields(book[name]), _fields(text), f"{lang}:{name} 의 자리표시가 다르다")

    def test_구조_낱말_자리표시는_표의_이름이다(self):
        """`{@<중립 이름>}` 은 구조 낱말표에 있는 이름이어야 한다 — 없으면 채워지지 않고 그대로 나온다(DD-RM-92 · DD-RM-90)."""
        import struct_words as W
        names = set(W.table(W.BASE_LANGUAGE))
        for lang, book in self.books.items():
            for name, text in book.items():
                for slot in DL.STRUCT_SLOT.findall(text):
                    self.assertIn(slot, names, f"{lang}:{name} 의 자리표시 {{@{slot}}} 가 구조 낱말표에 없다")

    def test_빈_문장이_없다(self):
        for lang, book in self.books.items():
            for name, text in book.items():
                self.assertTrue(isinstance(text, str) and text.strip(), f"{lang}:{name} 이 비었다")

    def test_이름의_꼴(self):
        for name in self.books["ko"]:
            source, _, branch = name.partition(".")
            self.assertTrue(source and branch, f"{name} — 이름은 «출처.갈래» 다")


class BareCalls(unittest.TestCase):
    """코드가 값 없이 부르는 알림의 사전 문장에 값 자리표시가 없어야 한다 — 있으면 `{tid}` 처럼 그대로 찍힌다(Q-558 · Phase 317)."""

    def setUp(self):
        self.book = DL.catalog("ko")

    def test_값_없는_호출에_값_자리표시가_없다(self):
        sources = [(p.relative_to(SCRIPTS).as_posix(), p.read_text(encoding="utf-8"))
                   for p in sorted(SCRIPTS.rglob("*.py"))]
        self.assertTrue(any(BARE_CALL.search(t) for _, t in sources),
                        "값 없는 호출을 하나도 못 찾았다 — 호출 꼴이 바뀌어 정규식이 낡았나")
        misses = _bare_misses(sources, self.book)
        self.assertEqual(misses, [], "값 없이 부르는데 사전 문장에 값 자리표시가 있다 — "
                         + " · ".join(f"{o}: {n} {s}" for o, n, s in misses))

    def test_가짜_소스를_잡는다(self):
        """돌연변이 — 값 자리표시가 든 이름을 값 없이 부르면 잡고, 값을 넘기거나 구조 낱말뿐이면 잡지 않는다."""
        valued = next(n for n, t in self.book.items() if _value_slots(t))
        self.assertEqual(len(_bare_misses([("fake.py", f'print(DL.t("{valued}"))')], self.book)), 1)
        self.assertEqual(_bare_misses([("fake.py", f'print(DL.t("{valued}", x=1))')], self.book), [])
        struct_only = next((n for n, t in self.book.items() if _fields(t) and not _value_slots(t)), None)
        if struct_only:
            self.assertEqual(_bare_misses([("fake.py", f'DL.t("{struct_only}")')], self.book), [])


class ValuedCalls(unittest.TestCase):
    """값을 넘기는 호출도 사전 문장의 값 자리표시를 다 채워야 한다 — 빠지면 `{이름}` 이 그대로 찍힌다(Q-559 · Phase 10).

    조건식으로 고른 이름은 두 갈래를 다 본다 · 이름을 넘겨받는 감싸개(`check_docs.finding` · 훅의 `_m`)도 본다.
    남는 값은 허용한다 — 조건식이 두 갈래에 같은 값을 넘기는 꼴이 있다(`export_public.py` 의 `export.push_logged`).
    """

    def setUp(self):
        self.book = DL.catalog("ko")

    def test_넘긴_값이_자리표시를_다_채운다(self):
        sources = [(p.relative_to(SCRIPTS.parent).as_posix(), p.read_text(encoding="utf-8"))
                   for root in VALUED_ROOTS for p in sorted(root.rglob("*.py"))]
        calls, _ = _collect_calls(sources)
        self.assertTrue(any(given for *_, given in calls),
                        "값을 넘기는 호출을 하나도 못 찾았다 — 호출 꼴이 바뀌어 수집기가 낡았나")
        self.assertTrue(any(o.startswith("hooks/") for o, *_ in calls), "훅의 감싸개 호출을 못 찾았다")
        misses = _missing_values(sources, self.book)
        self.assertEqual(misses, [], "사전 문장의 값 자리표시를 채우지 않는 호출이 있다 — "
                         + " · ".join(f"{o}:{n} {name} {m}" for o, n, name, m in misses))

    def test_가짜_소스를_잡는다(self):
        """돌연변이 — 빠진 값은 잡고 · 남는 값은 넘기고 · 감싸개 너머와 조건식 갈래도 잡는다."""
        name, slots = next((n, _value_slots(t)) for n, t in self.book.items() if len(_value_slots(t)) >= 2)
        all_kw = ", ".join(f"{s}=1" for s in slots)
        short_kw = ", ".join(f"{s}=1" for s in slots[1:])
        self.assertEqual(_missing_values([("f.py", f'DL.t("{name}", {all_kw})')], self.book), [])
        self.assertEqual(len(_missing_values([("f.py", f'DL.t("{name}",\n     {short_kw})')], self.book)), 1)
        self.assertEqual(_missing_values([("f.py", f'DL.t("{name}", {all_kw}, extra=1)')], self.book), [])
        wrapped = (f"def finding(name, path, /, **values):\n    return DL.t(name, **values)\n"
                   f'finding("{name}", "p", {short_kw})\n')
        self.assertEqual(len(_missing_values([("f.py", wrapped)], self.book)), 1)
        bare = next(n for n, t in self.book.items() if not _value_slots(t))
        self.assertEqual(len(_missing_values([("f.py", f'DL.t("{bare}" if c else "{name}", {short_kw})')],
                                             self.book)), 1)

    def test_못_푸는_호출은_세기만_한다(self):
        calls, unresolved = _collect_calls([("f.py", "DL.t(name, a=1)\nDL.t('x', **d)\n")])
        self.assertEqual((calls, unresolved), ([], 2))


class AddLanguage(unittest.TestCase):
    """시험용 언어의 사전 한 벌만 더하면 코드를 고치지 않고 그 언어로 나온다."""

    def test_사전_한_벌로_언어가_는다(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for f in DL.CATALOG_DIR.glob("*.json"):
                shutil.copy(f, folder / f.name)
            ko = json.loads((folder / "ko.json").read_text(encoding="utf-8"))
            zz = {name: "ZZ " + text for name, text in ko.items()}
            (folder / "zz.json").write_text(json.dumps(zz, ensure_ascii=False), encoding="utf-8")
            old = DL.CATALOG_DIR
            try:
                DL.use_catalog_dir(folder)
                self.assertIn("zz", DL.available())
                text = DL.message("display_language.unknown_language", "zz", value="a", available="b")
                self.assertTrue(text.startswith("ZZ "))
            finally:
                DL.use_catalog_dir(old)


if __name__ == "__main__":
    unittest.main()
