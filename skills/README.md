---
type: reference
updated: 2026-08-14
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
> **[`skill_layer_design`](../documents/SDD/skill_layer_design.md)<!--r455557823047--> §1.1~§1.4** 가 갖는다.
> 여기 옮겨 적으면 두 벌이 되어 반드시 갈라진다(SSOT).

| 알고 싶은 것 | 어디로 |
|---|---|
| 폴더·frontmatter 규격 | `SDD` §1.1 |
| 엔진을 저장소에 둘까 skill 안에 둘까 | `SDD` §1.2 |
| 등록·배포 절차 | [`Guide/workflow`](../documents/Guide/workflow.md)<!--r812776368279--> §5.1 |
| 인식 확인 | [`Guide/verify`](../documents/Guide/verify.md)<!--r285635143294--> §2-1 — **직접 호출**로 한다 |

> 배포: Antigravity/Codex 는 `install` 이 junction. Claude 는 `.claude-plugin` 패키징으로 로드.
> 상세는(count) [`typed_manifest_design`](../documents/SDD/typed_manifest_design.md)<!--r993724034032-->.
