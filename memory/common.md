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
