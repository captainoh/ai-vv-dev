---
type: traceability
updated: 2026-08-28
status: reviewed
tag: t180225282494
---

# 사슬 집계 — 어디까지 이어졌나

| 항목 | 내용 |
|------|------|
| **성격** | **지금 상태**다 — 표는 생성물이고 판단은 사람이 쓴다 |
| **생성** | `python scripts/gen_traceability.py --root <루트>` |

> **표 머리 두 줄은 생성기가 찾는 표지다** — 글자 하나도 바꾸지 않는다.
> 바꾸면 생성기가 못 찾아 그 자리에서 선다.

> **없는 단은 «열을 내지 않는다»** — 도구형에는 `MRS/` 가 없다([체계 §1.1](documentation_system/01_scope.md)<!--r675127520621-->).
> 빈칸은 「대응이 없다」로 읽히는데 사실은 **「그 단이 없다」** 이므로 섞지 않는다.

---

## 1. 단별 현황

| 단 | 항목 | 이어짐 | 끊김 |
|---|---:|---:|---:|
| OCD | 11 | 11 | 0 |
| SyRS | 58 | 58 | 0 |
| SDD | 42 | 34 | 8 |
| Impl | 15 | 8 | 7 |
| Test | 27 | — | — |

## 2. 끊긴 자리

| 항목 | 어디서 멎나 |
|---|---|
| `DD-DS-05` | SDD — 아래가 받지 않았다 |
| `DD-DS-08` | SDD — 아래가 받지 않았다 |
| `DD-DS-09` | SDD — 아래가 받지 않았다 |
| `DD-DS-10` | SDD — 아래가 받지 않았다 |
| `DD-DS-11` | SDD — 아래가 받지 않았다 |
| `DD-RM-09` | SDD — 아래가 받지 않았다 |
| `DD-RM-15` | SDD — 아래가 받지 않았다 |
| `DD-RM-18` | SDD — 아래가 받지 않았다 |
| `Implementation/Skills/doc_procedure` | Impl — 아래가 받지 않았다 |
| `Implementation/Skills/pandoc_slide` | Impl — 아래가 받지 않았다 |
| `Implementation/Skills/repo_ops` | Impl — 아래가 받지 않았다 |
| `Implementation/documentation_system/doc_rules` | Impl — 아래가 받지 않았다 |
| `Implementation/rule_monitoring/helpers` | Impl — 아래가 받지 않았다 |
| `Implementation/rule_monitoring/spec_layer` | Impl — 아래가 받지 않았다 |
| `Implementation/rule_monitoring/surface_checker` | Impl — 아래가 받지 않았다 |

## 3. 판단

(작성 예정)

## 변경이력

- **2026-08-28** — 신설. 씨앗만 두었다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 단(stage) | 사슬의 한 층. `MRS`·`OCD`·`SyRS`·`SDD`·구현·시험 |
| 이어짐 | 그 항목을 **아래 단이 받은** 것 |
| 끊김 | 상위는 섰는데 **받는 아래가 없는** 것 |
