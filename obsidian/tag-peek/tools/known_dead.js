"use strict";

/*
 * Tag Peek — 공개본 내보내기가 넘긴 «뺀 닻» 번호 ([SDD_tag_tool §16]<!--r678006650716--> · 2026-11-30)
 *
 * 공개 사본에는 비밀 · 사업 문서가 빠져 그 닻을 가리키는 참조가 «대상 없음» 으로 남는다 — 요구 SR-184 가 정한 동작이다.
 * 내보내기는 그 번호 목록을 이미 알고, 사본의 자체 검사를 돌릴 때 그 파일의 경로를 환경 변수로 넘긴다.
 * logic_check.js 는 그 번호만 «닻 없음» 셈에서 뺀다 — 목록 밖 번호는 그대로 센다.
 * 환경 변수가 없으면 빈 목록이다 — 셈도 출력도 바뀌지 않는다.
 *
 * logic_check.js 가 이것을 부르고, 회귀가 합성 입력으로 맞댄다.
 */

const fs = require("fs");

const KNOWN_DEAD_ENV = "TAG_PEEK_KNOWN_DEAD";
const NUM = /^\d{12,}$/;

/**
 * 뺀 닻 번호 — Set. 환경 변수가 없거나 비었으면 빈 Set.
 * 경로를 받았는데 못 읽으면 던진다 — 빈 목록으로 삼키면 관문이 까닭을 모른 채 실패한다.
 * env 를 주지 않으면 이 프로세스의 환경에서 읽는다.
 */
function loadKnownDead(env) {
  const file = env ? env[KNOWN_DEAD_ENV] : process.env.TAG_PEEK_KNOWN_DEAD;
  if (!file) return new Set();
  const text = fs.readFileSync(file, "utf8");
  return new Set(text.split(/\r?\n/).map((s) => s.trim()).filter((s) => NUM.test(s)));
}

/** 그래프의 «닻 없음» 가운데 목록의 번호를 가리키는 참조 수 — 색인에 있는 번호는 세지 않는다 */
function countKnownDead(recs, index, known) {
  if (!known || !known.size) return 0;
  let n = 0;
  for (const src in recs) {
    for (const ref of recs[src].refs || []) {
      if (known.has(ref[0]) && !index.has(ref[0])) n++;
    }
  }
  return n;
}

module.exports = { KNOWN_DEAD_ENV, loadKnownDead, countKnownDead };
