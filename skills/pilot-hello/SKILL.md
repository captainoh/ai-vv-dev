---
name: pilot-hello
description: Pilot skill to verify cross-CLI deployment (junction recognition, frontmatter tolerance). Use only for plumbing validation of the ai_agent_skills repo; prints a greeting via scripts/hello.py.
version: 0.1.0
---

# pilot-hello

ai_agent_skills 저장소의 배포 파이프라인 검증용 최소 스킬.

## 사용
경로 비종속 원칙 확인용. 인자로만 입출력을 받는다.

```
python scripts/hello.py --name <이름>
```
