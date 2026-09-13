---
name: wiki-compile
description: >-
  Maintain the top-level Dev_Wiki cross-project layer (Pass B — index.md and _moc/*). IMPORTANT — Pass A (per-project note compilation into Dev_Wiki/wiki/projects/*) was HALTED on 2026-07-27; do NOT compile, sync, or rebaseline project notes anymore. Project documents/ is now the source of current fact. Use this skill only to edit the cross-project comparison notes (tech stack, deploy, auth) directly in Dev_Wiki/wiki/, or to restart Pass A if that decision is ever reversed — the scripts (restore_wiki, sync_wiki, provenance, recompile_stale) are kept intact for that case. If reversing, remember layout B: ALWAYS run restore_wiki.py first, otherwise an empty project wiki will wipe committed notes.
user-invocable: true
---

# wiki-compile

> [!WARNING]
> ## 2026-07-27 — Pass A 중단
>
> **프로젝트 노트 컴파일(`Dev_Wiki/wiki/projects/*`)을 더 이상 하지 않는다.**
> `sync_wiki` · `restore_wiki` · `recompile_stale` · `provenance` 를 **실행하지 않는다.**
>
> | 층 | 상태 |
> |---|---|
> | **Pass A** — 프로젝트별 노트 | **중단(동결)** — 노트 131개는 그 시점 스냅샷으로 보존 |
> | **Pass B** — `index.md` · `_moc/*` | **유지** — `Dev_Wiki/wiki/` 에서 **직접 편집**한다 |
>
> **왜** — (1) 압축 효과가 실측으로 부정됨(2026-07-20) (2) 노트의 42% 가 낡음
> (3) 새 문서 체계에서 `documents/` 자체가 현재 상태를 유지하게 됨.
> **경위 문서는 사라졌다**(2026-09-09 확인) — `documentation_system_v5.md` 는 쪼개졌고 그 `§9` 를 그대로 받은 자리가 없다. **위 세 가지가 근거의 전부다.**
>
> **되돌리려면** — 스크립트를 그대로 남겨 두었다. 재개 시 layout B 규칙(`restore_wiki.py` 를 **반드시 먼저**)을 지킬 것.

Dev_Wiki 최상위 횡단 층(Pass B)을 운영하는 스킬. 노트 작성·합성은 LLM이, **커밋은 사람이** 한다.

> 설계 단일 출처(SoT): `Dev_Wiki/documents/architecture_design/`의 03(구현)·04(작성규칙)·10(staleness)·11(워크플로). 본 스킬은 그 절차를 실행 가능 형태로 압축한다. **규칙이 충돌하면 그 문서가 우선.**

## 언제 쓰나
- 프로젝트 위키 **최초 구성**(scaffold→Pass A→baseline→sync→Pass B).
- 코드/문서 변경 후 **업데이트**(드리프트 감지→재컴파일→rebaseline→sync→Pass B).
- 통합 vault에 프로젝트 **추가/삭제**.

## 0. 전제·위치
- 도구는 **Dev_Wiki**에 있다(`restore_wiki.py`·`scaffold_wiki.py`·`sync_wiki.py`·`provenance.py`·`check_wiki_staleness.py`·`recompile_stale.py`·`build_dhf.py`). 이 스킬은 도구를 **복제하지 않고 호출**한다(드리프트 방지).
- 의존성: Git, Python3, `pip install pyyaml`.
- 모든 명령은 Dev_Wiki에서 `--config ./wiki.config.yaml`로 실행(절대경로 하드코딩 금지). 워크스페이스가 다르면 `--workspace <경로>`.
- 대상은 `wiki.config.yaml`의 `projects:`에 등록돼 있어야 한다.

## 0-A. ⚠️ 레이아웃 B — 원본은 Dev_Wiki다. 무엇을 하든 **복원부터** [레이아웃B복원]<!--t151643249843-->

이 워크스페이스는 **레이아웃 B(스냅샷형)**를 쓴다.

| | 위치 | git | 역할 |
|---|---|---|---|
| **원본(내구 저장소)** | `Dev_Wiki/wiki/` | ✅ 커밋 | 위키의 진짜 원본 |
| 작업 사본 | `<project>/wiki/` | ❌ `.gitignore` | 편집·재컴파일용 임시 공간 |

**클론 직후 프로젝트의 `wiki/`는 비어 있다.** 그 상태로 `sync_wiki.py`를 돌리면 빈 원본이 커밋된 노트를 덮어써 **노트가 사라진다**(2026-07-12에 4개 프로젝트 75개 노트가 실제로 유실됨).

```powershell
python restore_wiki.py --config ./wiki.config.yaml [--only <name>]   # ★ 모든 작업의 0단계
```

- 잊어도 `sync_wiki.py`가 `[ABORT]`로 막는다(원본 노트 < 사본 노트일 때). 그때는 위 명령으로 복원한 뒤 재개한다.
- `restore_wiki.py`는 **프로젝트 쪽에 금고에 없는 노트가 있으면 중단**한다(방금 쓴 Pass A 결과를 덮어쓰지(overwrite) 않도록). 버릴 것이면 `--force`.
- 금고 전용 산출물(`_GENERATED.md`·`_sync_manifest.json`)은 복원하지 않는다.

> 설계 문서 02·03·04·11 본문은 **레이아웃 A**(프로젝트 wiki = 원본)를 전제로 쓰여 있다.
> 실제 채택은 **B**다 — 충돌하면 `Dev_Wiki/README.md` §1과 `11_Workflow.md` §0-A가 우선한다.

## 1. 불변 규칙 (반드시 준수)
- **Diátaxis 분류**: 각 노트 `type`은 `concept|guide|decision|reference|moc` 중 하나. 주제가 아니라 "독자 의도"로 분류(04 §2).
- **provenance**: 모든 노트 frontmatter에 `source:`(실제 코드/문서 경로). 확인 못 한 내용은 쓰지 말거나 `status: draft`. 추정은 "추정" 명시(환각 방지, 04 §6).
- **작업 전 복원(레이아웃 B)**: 어떤 시나리오든 `restore_wiki.py`가 **0단계**다([레이아웃B복원]<!--r151643249843-->). 건너뛰면 커밋된 노트가 지워진다.
- **편집 방향**: `Dev_Wiki/wiki/projects/*`는 **직접 편집 금지**(다음 sync가 "사본 오염"으로 차단). 편집은 **복원 → 프로젝트 `wiki/`에서 수정 → sync** 순서로. 금고는 *저장소*이지 *편집 대상*이 아니다.
- **교차 링크**: 통합 vault에서 프로젝트 노트 인용은 전체경로 `[[projects/<name>/...]]`. 일반명(index 등)도 전체경로.
- **커밋은 사람**. 스킬/LLM은 파일 생성·동기화·리포트까지.
- **계획 승인**: 대규모 Pass A 전 인벤토리(노트 목록·source 매핑)를 사용자에게 보이고 범위·깊이를 확인.

## 2. 시나리오별 절차

> **모든 시나리오의 0단계**: `python restore_wiki.py --config ./wiki.config.yaml`
> (신규 프로젝트 온보딩이라 금고에 사본이 없으면 `[SKIP]` 되고 그냥 넘어간다 — 안전하다.)

### A. 최초 구성 / 온보딩
```
python restore_wiki.py   --config ./wiki.config.yaml                     # 0) 기존 프로젝트 복원
python scaffold_wiki.py  --config ./wiki.config.yaml [--only <name>]     # 골격
# (Pass A) ↓ references/pass-prompts.md 의 Pass A 프롬프트로 LLM이 <project>/wiki/** 작성
python provenance.py write --config ./wiki.config.yaml [--only <name>]   # baseline
python sync_wiki.py       --config ./wiki.config.yaml [--only <name>] --check-drift
# (Pass B) ↓ Pass B 프롬프트로 LLM이 Dev_Wiki/wiki/index.md·_moc/* 합성
# 검증 → 사람이 커밋(Dev_Wiki)
```

### B. 업데이트 (코드/문서 변경 후)
```
python restore_wiki.py --config ./wiki.config.yaml --only <name>        # 0) 작업 사본 복원(필수)
python provenance.py check --config ./wiki.config.yaml [--only <name>] [--mark-stale]
python recompile_stale.py list --config ./wiki.config.yaml              # 재컴파일 큐
# (Pass A 재컴파일) LLM이 큐 노트의 source 재독해→본문 갱신→status 복귀
python recompile_stale.py rebaseline --config ./wiki.config.yaml --only <name>
python sync_wiki.py --config ./wiki.config.yaml --only <name> --check-drift
# 영향 시 (Pass B) 재합성 → 검증 → 커밋
```
> `rebaseline`만 돌리고 노트를 안 고치면 **거짓 신선**이 된다. 기계는 "근거가 바뀌었다"까지만 안다 — 그 변경이 노트를 틀리게 만들었는지는 LLM/사람이 판단한다.

### C. 프로젝트 추가
`wiki.config.yaml`에 등록(**먼저** — scaffold가 config를 읽는다) → `restore_wiki.py`(기존 프로젝트 보호) → `scaffold --only <new>` → Pass A → `provenance write --only <new>` → `sync --only <new> --check-drift` → Pass B(index/_moc에 신규 연결) → 검증 → 커밋.

### D. 프로젝트 삭제/개명
`wiki.config.yaml`에서 제거 → 사본 수동 삭제(`Remove-Item -Recurse -Force ./wiki/projects/<old>`, 전역 prune 없음) → Pass B(링크 제거) → 깨진 `[[projects/<old>/...]]` 0건 확인 → 커밋.

## 3. Pass A / Pass B 프롬프트
[references/pass-prompts.md](references/pass-prompts.md) 참조 — 컴파일러(Pass A)·합성기(Pass B) System Prompt 운영본.

## 4. 레이아웃·staleness 분기
- 이 워크스페이스는 **레이아웃 B**(§0-A) — 프로젝트 wiki는 gitignore, **Dev_Wiki 사본이 커밋된다.**
  따라서 Tier 1(`check_wiki_staleness.py`)의 baseline은 **Dev_Wiki 사본의 커밋 시각**으로 잡힌다.
  프로젝트 노트를 방금 복원·재작성만 하고 아직 커밋 전이면 **"평가 불가"**로 나온다(정상 — 조용한 green 대신 정직한 보류).
- **Tier 2(`provenance.py check`)가 주력이다** — 콘텐츠 해시 기반이라 git 상태와 무관하게 항상 신뢰할 수 있고 **토큰이 0**이다. 자주 돌려라.
- CI 게이트(`Dev_Wiki/ci/wiki-staleness.yml`)는 **프로젝트 저장소 기준이라 레이아웃 B에서는 무력**하다(fresh checkout에 gitignore된 wiki가 없다). **Dev_Wiki 체크아웃 기준**으로 돌려야 한다.

## 5. 검증 체크리스트
- 깨진 위키링크 0, 모든 노트 `source` 보유, index에서 전 노트 도달.
- `provenance.py check` drift/broken 0.
- **원본(금고) == 작업 사본**: 동기화 후 `Dev_Wiki/wiki/projects/<name>` 과 `<project>/wiki` 의 노트 수·내용이 같은가.
- `source:`에 **자주 바뀌는 파일**(누적 변경이력 로그·자동 생성 파일)을 넣지 않았는가 — 넣으면 커밋마다 해시가 바뀌어 노트가 **영구 stale**이 된다.
- `source:`가 **디렉터리가 아니라 파일 경로**인가 — 디렉터리는 하위 아무 변경에나 낡음 오탐이 터진다.
- (규제용) `build_dhf.py --vault ./wiki --output ./build/DHF.md --version <v> --date <YYYY-MM-DD> --fail-on-gap --fail-on-stale`.

## 참고
- **채택 레이아웃·운영 사이클·안전장치: `Dev_Wiki/README.md`** (충돌 시 최우선).
- 상세 절차/트러블슈팅: `Dev_Wiki/documents/architecture_design/11_Workflow.md`(§0-A가 레이아웃 B를 명시).
- 작성 규칙: 04 / staleness: 10 / 구현: 03. (본문은 레이아웃 A 전제 — [레이아웃B복원]<!--r151643249843--> 참고)

## 변경 이력
- **0.2.0 (2026-07-12)** — 레이아웃 B 명문화 + `restore_wiki.py` 반영.
  프로젝트 wiki가 gitignore되어 클론 직후 비는데 그대로 sync해 **4개 프로젝트 75개 노트가 유실된 사고**를 반영했다.
  §0-A 신설(원본=Dev_Wiki, 복원이 0단계), 시나리오 A/B/C에 복원 단계 추가, 편집 방향 규칙 정정,
  §4를 레이아웃 B 기준으로 수정(Tier 2 주력·CI 무력), 검증 체크리스트에 원본↔사본 일치·source 선정 규칙 추가.
- **0.1.0** — 최초 작성.
