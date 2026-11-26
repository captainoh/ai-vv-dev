"use strict";

/*
 * Tag Peek — 시간 판정을 할지 가른다 (Q-529 · 2026-11-26)
 *
 * `check_all` 은 회귀를 조각으로 나눠 동시에 돌릴 때 각 조각에 `CHECK_ALL_TEST_SHARDS=<조각 수>` 를 넘긴다.
 * 그 값이 2 이상이면 CPU 를 나눠 써 배치가 실제로 느려진다 — 재는 법으로는 걸러지지 않았다
 * (같은 부하에서 CPU 시간과 시계 시간이 함께 늘었다). 그래서 그때는 시간 판정만 건너뛴다.
 * 혼자 돌릴 때(신호 없음 · 1)는 기준 그대로 판정한다.
 *
 * logic_check.js 가 이것을 부르고, 회귀가 저장소 전체를 돌리지 않고 합성으로 맞댄다.
 */

const SHARDS_ENV = "CHECK_ALL_TEST_SHARDS";

/** 나란히 돌고 있으면 조각 수, 아니면 0 */
function parallelShards(env) {
  const n = Number.parseInt((env || {})[SHARDS_ENV] || "", 10);
  return Number.isFinite(n) && n > 1 ? n : 0;
}

/**
 * 시간 판정 — { judge: 판정했나, pass: 통과인가, note: 출력에 남길 말 }
 * judge 가 false 면 통과 · 실패를 세지 않는다.
 */
function timingVerdict(msPerRound, limitMs, env) {
  const shards = parallelShards(env);
  const measured = msPerRound.toFixed(1) + "ms";
  if (shards) {
    return { judge: false, pass: true,
      note: "나란히 실행(조각 " + shards + ") — 시간 판정 건너뜀(측정값 " + measured + ")" };
  }
  return { judge: true, pass: msPerRound < limitMs, note: measured };
}

module.exports = { SHARDS_ENV, parallelShards, timingVerdict };
