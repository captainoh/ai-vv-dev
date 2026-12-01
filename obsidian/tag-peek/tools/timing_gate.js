"use strict";

/*
 * Tag Peek — 걸린 시간을 «기록» 할지 가른다 (Q-529 · 2026-11-26 → Q-539 (1) · 2026-12-01)
 *
 * 걸린 시간은 판정하지 않는다 — 설계 [DD-TT-14]<!--r678006650716--> «배치의 성능은 고정 합성 입력으로 잰다».
 * 성능 판정은 synth_graph.js 의 연산 횟수 · 규모 비율이 맡고, 여기는 실제 문서로 잰 시간을 «남기기만» 한다.
 * 2026-12-01 까지는 «한 회가 60ms 미만» 을 판정했는데, 혼자 돌려도 63.7ms · 공개본 관문에서 70ms 로 흔들렸다.
 *
 * `check_all` 은 회귀를 조각으로 나눠 동시에 돌릴 때 각 조각에 `CHECK_ALL_TEST_SHARDS=<조각 수>` 를 넘긴다.
 * 그 값이 2 이상이면 CPU 를 나눠 써 시간이 뜻이 없다 — 그때는 기록도 건너뛴다.
 */

const SHARDS_ENV = "CHECK_ALL_TEST_SHARDS";

/** 나란히 돌고 있으면 조각 수, 아니면 0 */
function parallelShards(env) {
  const n = Number.parseInt((env || {})[SHARDS_ENV] || "", 10);
  return Number.isFinite(n) && n > 1 ? n : 0;
}

/**
 * 시간 기록 — { record: 남기나, note: 출력에 남길 말 }
 * 어느 쪽이든 통과 · 실패를 세지 않는다.
 */
function timingRecord(msPerRound, env) {
  const shards = parallelShards(env);
  const measured = msPerRound.toFixed(1) + "ms";
  if (shards) {
    return { record: false, note: "나란히 실행(조각 " + shards + ") — 시간 기록 건너뜀" };
  }
  return { record: true, note: "한 회 " + measured + " — 기록만 한다(판정하지 않는다)" };
}

module.exports = { SHARDS_ENV, parallelShards, timingRecord };
