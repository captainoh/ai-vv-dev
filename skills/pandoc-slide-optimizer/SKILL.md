---
name: pandoc-slide-optimizer
description: >-
  Optimizes slide layouts in Pandoc markdown files to fit a user-defined line range per slide by grouping sections under a unified heading, supporting customizable slide levels (Version 8). Use when restructuring a Pandoc Markdown deck so each slide's line count stays within a min/max range, optionally generating a PPTX.
---

# Pandoc Slide Optimizer (Version 8)

## When to Use

<!--tag:head_table-->
| Trigger | Where to start |
|---|---|
| A Pandoc deck has slides that overflow or run too short | **Quick Start** |
| You need a `.pptx` from that deck as well | Quick Start — `--reference-doc` is optional |
| A run produced the wrong grouping | **Arguments** — check `--slide-level` first |
| Something failed to run at all | **Common Mistakes** — `uv run`, not `python` |

**When not to call it** — the deck's line counts are already inside the range you want.
This skill rewrites heading structure; it never edits the text itself.

---

## Overview
This skill restructures Pandoc Markdown slide decks so each slide's line count falls within a user-specified range. It groups adjacent slide headings (based on `--slide-level`), demotes them to subheadings, and generates a unified slide title while strictly preserving the original text content. Optionally it generates a `.pptx` via Pandoc and post-processes spacing with `python-pptx`.

## Dependencies
- **Markdown optimization (core)**: none (standard library only).
- **PPTX generation (optional)**: `pandoc` on PATH.
- **PPTX spacing post-process (optional)**: `python-pptx` (skipped gracefully if not installed).

> 경로 비종속: 스킬/데이터 경로를 하드코딩하지 않는다. 입출력은 항상 `--input`/`--output` 런타임 인자로 받는다.

## Quick Start
스킬 디렉터리 기준 상대 경로로 실행한다(절대경로 사용 금지):
```bash
uv run scripts/optimize_slides.py --input <input.md> --output <output.md> --min-lines 22 --max-lines 60 --slide-level 2
```

## Arguments
- `--input` (required): 입력 마크다운 파일 경로.
- `--output` (optional): 출력 경로. 생략 시 입력 디렉터리에 제목 기반 파일명으로 생성.
- `--min-lines` (required): 슬라이드 최소 라인 수.
- `--max-lines` (required): 슬라이드 최대 라인 수.
- `--reference-doc` (optional): 참조 PPTX 경로. 생략 시 입력 디렉터리의 `template_pandoc.pptx`가 있으면 자동 사용.
- `--slide-level` (optional): Pandoc slide level (기본 2).

## Example
22~60 라인, slide-level 2로 최적화:
```bash
uv run scripts/optimize_slides.py --input <my_deck.md> --output <my_deck_optimized.md> --min-lines 22 --max-lines 60 --slide-level 2
```

## Common Mistakes
- **`python` 대신 `uv run` 사용**: 의존성/경로 해석을 위해 `uv run`으로 실행.
- **min/max 역전**: `--min-lines` ≤ `--max-lines` 보장.
- **절대경로 하드코딩**: 입출력 경로는 호출 시점 인자로만 전달(이식성).

## Glossary

| Term | Plain meaning |
|---|---|
| slide level | The heading depth Pandoc treats as a slide break (`--slide-level`) |
| grouping | Merging adjacent short slides under one unified heading |
| demotion | Pushing the merged headings one level down so they become subheadings |
| reference doc | A `.pptx` whose styles the generated deck inherits |
| line range | The `--min-lines` / `--max-lines` window each slide must fall inside |
