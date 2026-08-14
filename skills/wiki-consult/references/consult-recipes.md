---
type: reference
updated: 2026-06-19
status: reviewed
---

# wiki-consult 질의 레시피

작업 유형별 검색어와 진입 노트 패턴. (Vault = `Dev_Wiki/wiki`)

## ⚡ 속도 규칙 (먼저)
- **벌크 파일 읽기 우선**: `Grep`으로 후보 찾고 `Read`로 일괄. MCP 단건 `read-note` 직렬 남발 금지.
- **병렬 호출**: 후보 노트 K개, 그리고 손댈 노트의 source는 **한 메시지에서 동시에** 읽는다(직렬 금지).
- **lazy source**: 모든 노트가 아니라 실제로 쓸 노트의 `source`만 검증.
- 목표 왕복 ≈ 검색1 + 병렬노트1 + 병렬source1 + 종합 (3~4턴).

## 질의어 만들기
`<프로젝트명> <도메인/기능> <증상/동작>` 조합. 너무 좁으면 넓혀 2~3회 반복.
- 예: `triangle_game bloc`, `supabase rls policy`, `firebase app-ads`, `ai_agent_skills manifest deploy`.

## 작업 유형별 패턴
| 작업 | 질의어 예 | 진입 노트 |
|------|-----------|-----------|
| 구조 온보딩 | `<proj> architecture` | `projects/<proj>/index` → `concepts/clean-architecture` |
| 상태관리/이벤트 | `<proj> bloc state` | `concepts/bloc-pattern` |
| DI/등록 | `<proj> dependency injection locator` | `concepts/dependency-injection` |
| 빌드/배포 | `<proj> build release deploy` | `guides/mobile-build`·`guides/ios-deploy` |
| 인증(교차) | `auth oauth` | `_moc/auth` → 클라/백엔드 노트 |
| 매치메이킹(교차) | `matchmaking` | `_moc/matchmaking` |
| 결정 근거 | `why <기술>` | `decisions/*` |
| 명령/환경 | `<proj> command env` | `reference/commands`·`reference/env-variables` |
| 영상 파이프라인 | `md_to_video pipeline agent` | `projects/md_to_video/concepts/pipeline-architecture` |
| 자막이 안 먹음 | `md_to_video subtitle caption` | `concepts/subtitle-two-consumers`(자동 자막 ↔ 씬 자막 **비상속**) |
| 설정이 반영 안 됨 | `md_to_video config cascade` | `concepts/config-cascade` → `reference/config-keys` |
| 캐시가 갱신 안 됨 | `md_to_video cache render` | `concepts/incremental-cache`(새 렌더 인자는 **스텝 인자**에 넣어야 무효화) |

## 교차 주제(_moc) 우선
풀스택/여러 프로젝트가 얽히면 개별 프로젝트보다 `_moc/{auth,deploy,matchmaking,tech-stack}`를 먼저 읽어 전체 흐름을 잡고, 거기서 `[[projects/<name>/...]]`로 내려간다.

## source 검증 체크
- 노트의 `source:` 경로를 `read-note`가 아니라 **파일 읽기**로 확인(시그니처·상수·스키마).
- 불일치/`status: stale` 발견 시: 그대로 쓰지 말고 보고 → `wiki-compile`로 갱신 권유.

## 미연결(MCP 없음) fallback
- `Dev_Wiki/wiki/index.md` 부터 파일로 따라 읽는다 → `projects/<name>/index.md` → 카테고리 노트.

> ⚠️ **`<project>/wiki/` 를 조회 대상으로 쓰지 마라(레이아웃 B).**
> 프로젝트의 `wiki/` 는 gitignore 된 **작업 사본**이라 클론 직후 비어 있다.
> 거기가 비었다고 "위키가 없다"고 판단하면 안 된다 — 조회는 **항상 커밋된 금고 `Dev_Wiki/wiki/`** 에서.
