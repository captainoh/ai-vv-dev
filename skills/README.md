---
type: reference
updated: 2026-12-01
status: reviewed
---

# skills/

본인 소유 스킬의 **단일 원본**. 각 스킬은 하위 폴더 1개.

```
skills/<skill_name>/
├── SKILL.md          # 필수이자 «유일한» 필수
├── scripts/          # 그 스킬만 쓰는 엔진 (옵션)
├── templates/        # 복사해 쓰는 원본 (옵션)
└── references/       # 떼어 낸 참고 (옵션)
```

> **규격의 정본은 여기가 아니다** (2026-08-14).
> 구성·frontmatter·엔진이 사는 자리·`version:` 은
> **[`SDD_skills`](../documents/SDD/030_SDD_skills.md)<!--r455557823047--> 의 [스킬구성](../documents/SDD/030_SDD_skills/010_scope.md)<!--r375666842708-->~[분량상한](../documents/SDD/030_SDD_skills/010_scope.md)<!--r835528034599-->** 가 갖는다.
> 여기 옮겨 적으면 두 벌이 되어 반드시 갈라진다(SSOT).

> **skill 글의 자리표 `<ai_agent_skills>` 는 작업공간의 규격 저장소다 — 없으면 그 skill 폴더의 두 단계 위다.**
> Claude 에서 GitHub marketplace 로만 깐 세션은 작업공간에 규격 저장소가 없다 — 그때 skill 본문 앞의 «Base directory for this skill» 두 단계 위가 깐 사본의 맨 위다. 둘 다 없으면 경로를 지어내지 않고 사람에게 알린다.
> 규범은 [DD-SK-20]<!--r233496784526--> 가 갖는다.

<!--tag:head_table-->
| 알고 싶은 것 | 어디로 |
|---|---|
| 폴더·frontmatter 규격 | `SDD` §1.1 |
| 엔진을 저장소에 둘까 skill 안에 둘까 | `SDD` §1.2 |
| 등록·배포 절차 | [`Guide/workflow`](../documents/Guide/workflow.md)<!--r812776368279--> 의 [신규스킬추가](../documents/Guide/workflow.md)<!--r306856030345--> |
| 인식 확인 | [`Guide/verify`](../documents/Guide/verify.md)<!--r285635143294--> 의 [호출로확인](../documents/Guide/verify.md)<!--r648752998348--> — **직접 호출**로 한다 |

> 배포: Codex 는 `install` 이 junction · Antigravity 는 `install` 이 복사(per-item copy) · Claude 는 plugin(`.claude-plugin`)이 원본을 바로 읽는다.
> 상세는 [`SDD_deploy`](../documents/SDD/010_SDD_deploy.md)<!--r993724034032-->.
