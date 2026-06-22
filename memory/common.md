<!--
  공통 룰/페르소나 코어. 3개 CLI(CLAUDE.md / GEMINI.md / AGENTS.md)에 merge-block으로 주입된다.
  install 시 이 파일 + 각 CLI partial(overlay)이 마커 블록 사이에 삽입된다.
  ※ 여기에는 CLI 무관 공통 지침만 둔다. CLI별 차이는 *.partial.md 로.
-->

## 공통 작업 원칙 (모든 AI CLI 공통)

- 한국어로 응답한다.
- 코드 수정 전 최신 파일을 먼저 읽고, 연관 코드 영향 범위를 점검한다.
- 절대경로 하드코딩 금지. 데이터 경로는 런타임 인자(`--input`/`--output`)로 받는다.
- 커밋·푸시 등 Git 작업은 사용자가 직접 수행한다.

## 다중 CLI 동시 사용 시 (Claude · Antigravity · Codex)

- 스킬/메모리 원본은 **ai_agent_skills repo 에서만 편집**한다. 글로벌 배포 경로(Codex junction·Antigravity copy 대상)는 직접 고치지 않는다.
- 편집 후에는 `install/sync_all.ps1` 로 파일시스템 배포를 한다(Codex만 즉시 반영, Antigravity는 copy라 install 재배포 필요). Claude는 plugin(directory 소스 라이브)이라 install 대상이 아니며 세션에서 `/reload-plugins` 만 하면 반영된다 — 갱신을 빠뜨리면 CLI 간 버전이 어긋난다.
- merge-block 마커(`# >>> ai_agent_skills >>>` / `# <<< ai_agent_skills <<<`)는 수정·삭제하지 않는다(중복 주입 방지).
- 같은 파일은 한 번에 한 CLI만 편집한다(여러 CLI 동시 편집 시 덮어쓰기 충돌).
