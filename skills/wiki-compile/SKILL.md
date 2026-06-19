---
name: wiki-compile
description: >-
  Compile and maintain the 2-layer Dev_Wiki LLM wiki. Use when creating a project wiki, updating it after code/doc changes, onboarding a project, or adding/removing a project from the integrated vault. Orchestrates Dev_Wiki's scripts (scaffold_wiki, sync_wiki, provenance, check_wiki_staleness, recompile_stale, build_dhf) and applies the Diátaxis + source-provenance compile rules for Pass A (project notes) and Pass B (top-level index + cross-topic MOCs).
version: 0.1.0
user-invocable: true
---

# wiki-compile

Dev_Wiki LLM Wiki(2계층) 컴파일·운영을 일관된 규칙으로 수행하는 스킬. 결정적 작업은 Dev_Wiki의 스크립트가, 노트 작성·합성(Pass A/B)은 LLM이, **커밋은 사람이** 한다.

> 설계 단일 출처(SoT): `Dev_Wiki/documents/architecture_design/`의 03(구현)·04(작성규칙)·10(staleness)·11(워크플로). 본 스킬은 그 절차를 실행 가능 형태로 압축한다. **규칙이 충돌하면 그 문서가 우선.**

## 언제 쓰나
- 프로젝트 위키 **최초 구성**(scaffold→Pass A→baseline→sync→Pass B).
- 코드/문서 변경 후 **업데이트**(드리프트 감지→재컴파일→rebaseline→sync→Pass B).
- 통합 vault에 프로젝트 **추가/삭제**.

## 0. 전제·위치
- 도구는 **Dev_Wiki**에 있다(`scaffold_wiki.py`·`sync_wiki.py`·`provenance.py`·`check_wiki_staleness.py`·`recompile_stale.py`·`build_dhf.py`). 이 스킬은 도구를 **복제하지 않고 호출**한다(드리프트 방지).
- 의존성: Git, Python3, `pip install pyyaml`.
- 모든 명령은 Dev_Wiki에서 `--config ./wiki.config.yaml`로 실행(절대경로 하드코딩 금지). 워크스페이스가 다르면 `--workspace <경로>`.
- 대상은 `wiki.config.yaml`의 `projects:`에 등록돼 있어야 한다.

## 1. 불변 규칙 (반드시 준수)
- **Diátaxis 분류**: 각 노트 `type`은 `concept|guide|decision|reference|moc` 중 하나. 주제가 아니라 "독자 의도"로 분류(04 §2).
- **provenance**: 모든 노트 frontmatter에 `source:`(실제 코드/문서 경로). 확인 못 한 내용은 쓰지 말거나 `status: draft`. 추정은 "추정" 명시(환각 방지, 04 §6).
- **단방향**: `Dev_Wiki/wiki/projects/*`(사본)는 **편집 금지**. 수정은 원본 프로젝트 `wiki/`에서.
- **교차 링크**: 통합 vault에서 프로젝트 노트 인용은 전체경로 `[[projects/<name>/...]]`. 일반명(index 등)도 전체경로.
- **커밋은 사람**. 스킬/LLM은 파일 생성·동기화·리포트까지.
- **계획 승인**: 대규모 Pass A 전 인벤토리(노트 목록·source 매핑)를 사용자에게 보이고 범위·깊이를 확인.

## 2. 시나리오별 절차

### A. 최초 구성 / 온보딩
```
python scaffold_wiki.py  --config ./wiki.config.yaml [--only <name>]     # 골격
# (Pass A) ↓ references/pass-prompts.md 의 Pass A 프롬프트로 LLM이 <project>/wiki/** 작성
python provenance.py write --config ./wiki.config.yaml [--only <name>]   # baseline
python sync_wiki.py       --config ./wiki.config.yaml [--only <name>] --check-drift
# (Pass B) ↓ Pass B 프롬프트로 LLM이 Dev_Wiki/wiki/index.md·_moc/* 합성
# 검증 → 사람이 커밋
```

### B. 업데이트 (코드/문서 변경 후)
```
python provenance.py check --config ./wiki.config.yaml [--only <name>] [--mark-stale]
python recompile_stale.py list --config ./wiki.config.yaml              # 재컴파일 큐
# (Pass A 재컴파일) LLM이 큐 노트의 source 재독해→본문 갱신→status 복귀
python recompile_stale.py rebaseline --config ./wiki.config.yaml --only <name>
python sync_wiki.py --config ./wiki.config.yaml --only <name> --check-drift
# 영향 시 (Pass B) 재합성 → 검증 → 커밋
```

### C. 프로젝트 추가
`wiki.config.yaml`에 등록 → `scaffold --only <new>` → Pass A → `provenance write --only <new>` → `sync --only <new> --check-drift` → Pass B(index/_moc에 신규 연결) → 검증 → 커밋.

### D. 프로젝트 삭제/개명
`wiki.config.yaml`에서 제거 → 사본 수동 삭제(`Remove-Item -Recurse -Force ./wiki/projects/<old>`, 전역 prune 없음) → Pass B(링크 제거) → 깨진 `[[projects/<old>/...]]` 0건 확인 → 커밋.

## 3. Pass A / Pass B 프롬프트
[references/pass-prompts.md](references/pass-prompts.md) 참조 — 컴파일러(Pass A)·합성기(Pass B) System Prompt 운영본.

## 4. 레이아웃·staleness 분기
- **검사**: `check_wiki_staleness.py`(Tier 1, 레이아웃 무관 — baseline 자동 해석) 또는 `provenance.py check`(Tier 2, 콘텐츠 해시·git 무관).
- 프로젝트 wiki를 git 추적/gitignore 모두 Tier 1 통합본이 동작. **둘 다 gitignore(사본도 미추적)면 Tier 2만** 신뢰(10 §8.4).
- CI 게이트는 `Dev_Wiki/ci/wiki-staleness.yml` 템플릿 사용(양쪽 fetch-depth:0).

## 5. 검증 체크리스트
- 깨진 위키링크 0, 모든 노트 `source` 보유, index에서 전 노트 도달.
- `provenance.py check` drift/broken 0.
- (규제용) `build_dhf.py --vault ./wiki --output ./build/DHF.md --version <v> --date <YYYY-MM-DD> --fail-on-gap --fail-on-stale`.

## 참고
- 상세 절차/트러블슈팅: `Dev_Wiki/documents/architecture_design/11_Workflow.md`.
- 작성 규칙: 04 / staleness: 10 / 구현: 03.
