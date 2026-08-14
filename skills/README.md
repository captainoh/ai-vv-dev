---
type: reference
updated: 2026-06-13
status: reviewed
---

# skills/

본인 소유 스킬의 **단일 원본**. 각 스킬은 하위 폴더 1개.

```
skills/<skill_name>/
├── SKILL.md          # frontmatter(name, description, version[, allowed-tools]) + 본문
├── scripts/          # 실제 엔진 — 절대경로 금지, --input/--output 인자만
└── references/ docs/ # (옵션)
```

`SKILL.md` frontmatter 예:
```yaml
---
name: my-skill
description: 언제 이 스킬을 쓰는지 명확히. (모델이 이걸 보고 호출 판단)
version: 0.1.0
---
```

> 배포: Antigravity/Codex 는 `install` 이 junction. Claude 는 `.claude-plugin` 패키징으로 로드(README 참조).
