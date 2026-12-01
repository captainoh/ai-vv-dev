"use strict";

/*
 * Tag Peek — 배치 성능을 «고정 합성 입력» 으로 잰다 (Q-539 (1) · Q-535 · 2026-12-01)
 *
 * 설계 [DD-TT-14]<!--r678006650716--> «배치의 성능은 고정 합성 입력으로 잰다»:
 *   같은 seed 와 크기로 늘 같게 짓는 그래프 위에서, 배치 한 회의 힘 계산 횟수와
 *   크기를 두 배로 했을 때 그 횟수가 몇 배가 되나를 판정한다. 걸린 시간으로 판정하지 않는다.
 *
 * 왜 시간이 아닌가 — 실제 문서로 잰 시간은 문서가 늘거나 장치 · 함께 도는 부하가 바뀌면 코드가 같아도 달라진다
 * (2026-11-30 혼자 63.7ms · 공개본 관문 70ms 로 «한 회 60ms 미만» 을 넘었다).
 * 횟수와 비율은 «먼 노드를 묶는 배치(대략 N log N)가 모든 쌍을 세는 꼴(N²)로 되돌아갔나» 를 장치와 무관하게 가른다.
 *
 * 기준값은 시험이 갖는다(이 파일의 LIMITS · 설계는 재는 법만 정한다).
 */

/** 32비트 seed 의 결정적 난수 — Math.random 을 쓰지 않는다(같은 seed 면 같은 그래프). */
function rng(seed) {
  let a = seed >>> 0;
  return function () {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/**
 * 합성 그래프 — 노드 n 개 · 간선은 «앞 노드 하나에 잇기» n-1 개 + 덤 n/2 개.
 * 실제 문서 그래프처럼 이어진 덩어리 하나에 곁가지가 붙은 꼴이다. 같은 (seed, n) 이면 늘 같다.
 */
function makeGraph(seed, n) {
  const r = rng(seed);
  const nodes = [];
  for (let i = 0; i < n; i++) nodes.push({ id: "s" + i });
  const edges = [];
  for (let i = 1; i < n; i++) edges.push({ s: Math.floor(r() * i), t: i });
  for (let k = 0; k < Math.floor(n / 2); k++) {
    const s = Math.floor(r() * n);
    const t = Math.floor(r() * n);
    if (s !== t) edges.push({ s, t });
  }
  return { nodes, edges };
}

/**
 * 배치 한 회의 힘 계산 횟수 — 반발력 함수(`repulse`)가 불린 수를 센다.
 * api 는 main.js 를 실은 vm 상자다: seedPositions · layoutStep · repulse 를 갖는다.
 * 🔴 최상위 함수는 상자의 전역이라, 바꿔 끼우면 layoutStep 과 repulse 자신의 되부름이 모두 그것을 거친다.
 *    main.js 를 고치지 않고 센다 — 끝나면 원래 함수로 되돌린다.
 */
function countRepulse(api, graph, rounds) {
  const orig = api.repulse;
  let calls = 0;
  api.repulse = function () {
    calls++;
    return orig.apply(this, arguments);
  };
  try {
    api.seedPositions(graph.nodes);
    for (let i = 0; i < rounds; i++) api.layoutStep(graph.nodes, graph.edges, 30, 20, null);
  } finally {
    api.repulse = orig;
  }
  return calls / rounds;
}

/** 시험이 갖는 기준값 — 재는 법은 설계, 값은 여기(설계 [DD-TT-14]<!--r678006650716-->). */
const LIMITS = {
  seed: 20261201,
  n: 500,
  rounds: 3,
  perNodeMax: 100, // N 에서 노드 하나당 힘 계산 횟수 상한 — 2026-12-01 지금 배치 63.6 · 모든 쌍이면 N(500) 가까이
  ratioMax: 2.6,   // 횟수(2N) / 횟수(N) 상한 — 2026-12-01 지금 2.23 · N log N 이면 2 를 조금 넘고 N² 면 4 에 가깝다
};

/** N 과 2N 에서 잰다. */
function measure(api, limits) {
  const L = limits || LIMITS;
  const a = countRepulse(api, makeGraph(L.seed, L.n), L.rounds);
  const b = countRepulse(api, makeGraph(L.seed, 2 * L.n), L.rounds);
  return { n: L.n, perNode: a / L.n, ratio: b / a, callsN: a, calls2N: b };
}

/** 판정 — { pass, note } */
function perfVerdict(m, limits) {
  const L = limits || LIMITS;
  const okNode = m.perNode <= L.perNodeMax;
  const okRatio = m.ratio <= L.ratioMax;
  const note =
    "N=" + m.n + " 노드당 " + m.perNode.toFixed(1) + "회(상한 " + L.perNodeMax + ")" +
    " · 2N/N " + m.ratio.toFixed(2) + "배(상한 " + L.ratioMax + ")";
  return { pass: okNode && okRatio, okNode, okRatio, note };
}

module.exports = { rng, makeGraph, countRepulse, measure, perfVerdict, LIMITS };
