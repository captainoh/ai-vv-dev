---
type: changelog_entry
updated: 2026-10-11
status: reviewed
tag: t214720095860
---

# 2026-10-11 · v8.251 — 밖 이름 캐시는 채택 저장소에서도 git 밖이다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | 052_reference.md 의 «캐시 파일의 규격» 표 git 칸 · `doc-seed` 의 Tag 단계 · `gen_tags.py --external` |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [seed_tool Phase 8](../../Implementation/documentation_system/seed_tool/feature_task/phase_08.md)<!--r792134624974--> · 대기열 `Q-302` |

## 왜 올리나

[판올림판정]<!--r822839541044--> 네 갈래 가운데 **하나**가 예다.

| 갈래 | 무엇이 |
|---|---|
| **기존 표기가 규격 밖이 되었다** | 채택한 저장소의 `.gitignore` 가 캐시를 무시하지 않는 배치 — 규격이 «채택할 때 넣는다» 를 적었다 |

`--external` 의 알림은 그 배치에서만 뜨고 막지 않는다 — 이행을 밟으면 사라진다.

## 무엇이 바뀌었나

**`Tag_external.md` 는 «미추적» 이다** — 설계(SDD_tag_tool §11.7)가 처음부터 그렇게 정했지만, 채택 절차가 그 줄을 넣지 않았다.

| 자리 | 바뀐 것 |
|---|---|
| 규격 | «캐시 파일의 규격» 표 git 칸 — «채택할 때 그 문서 루트의 `.gitignore` 에 넣는다» |
| 심기 | `doc-seed` 의 Tag 단계에 `.gitignore` 한 줄 — 조건이 없다 |
| 도구 | `--external` 이 만든 캐시가 git 에 잡히면 알린다 — 막지 않는다 · git 밖이면 판정하지 않는다 |

**실측(2026-10-11)** — 규격 저장소만 무시하고 따르는 저장소 여섯은 무시하지 않았다(`triangle_game` 은 세 루트 모두).

## 따르는 쪽이 할 일

1. **문서 루트마다** 그 루트의 `.gitignore`(없으면 만든다)에 `Tag_external.md` 한 줄을 더한다.
   흡수한 module 의 루트(`backend/` 같은)는 그 폴더의 `.gitignore` 다 — 단독 저장소로 되돌려 보낼 때 따라간다.
2. `git check-ignore documents/Tag_external.md` 가 루트마다 성공하는지 본다.
3. 이미 커밋된 캐시가 있으면 `git rm --cached` 로 추적에서 뺀다 — 파일은 그 기기에 남는다.
