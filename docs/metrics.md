# Metrics — Measuring Agent-Friendliness

Click- and conversion-centric SEO metrics become meaningless in the agent era. Replace them with task-success-centric metrics.

## Core metrics

| Metric | Definition | Target direction |
|---|---|---|
| Success rate per call | Share of `agent.json` capability calls that succeed | ↑ |
| Citation retention rate | Share of cited URLs still alive and accurate after 30 days | ↑ |
| Revisit interval | Mean time until an agent visits the same site again | ↓ |
| Token/call cost | Tokens and tool calls spent to complete a task | ↓ |
| Error recovery rate | Share of errors followed by a correct retry that succeeds | ↑ |

## How to measure

1. Record the metrics above for one week before deployment and one week after.
2. Aggregate the agent call logs by capability.
3. Periodically crawl cited links to check they are still alive.
4. Aggregate error codes in failure logs and fix the guidance in `agent.json`.

## Caution

- The goal is not "make agents visit a lot" but "make agents succeed." 
- Without measurement, improvement is impossible. Leave a baseline before deployment.

---

## 한국어

클릭·전환 중심의 SEO 지표는 에이전트 시대에 무의미해진다. 대신 작업 성공 중심 지표로 바꾼다.

### 핵심 지표

| 지표 | 정의 | 목표 방향 |
|---|---|---|
| 호출 1회당 성공률 | agent.json의 capability 호출 중 성공한 비율 | ↑ |
| 인용 유지율 | 인용한 URL이 30일 뒤에도 살아 있고 내용에 맞은 비율 | ↑ |
| 재방문 간격 | 에이전트가 같은 사이트를 다시 방문하는 평균 시간 | ↓ |
| 토큰/호출당 비용 | 작업 완성에 쓴 토큰·도구 호출 수 | ↓ |
| 오류 복구율 | 오류를 받은 뒤 올바른 재시도로 성공한 비율 | ↑ |

### 측정 방법

1. 배포 전 1주, 배포 후 1주의 위 지표를 기록한다.
2. 에이전트 호출 로그를 capability별로 집계한다.
3. 인용 링크를 주기적으로 크롤해 살아 있는지 확인한다.
4. 실패 로그의 오류 코드를 집계해 `agent.json`의 안내를 고친다.

### 주의

- 지표는 "사이트를 많이 방문하게"가 목적이 아니라 "작업을 성공하게"가 목적이다.
- 측정 없이 배포하면 개선이 불가능하다. 배포 전 기준선을 남긴다.

## Baseline — 2026-12-30, before Phase 1

Full report: `docs/baseline-2026-12-30.md` (source: `~/Projects/owner-research-1230/agent-baseline/BASELINE.md`).
27 runs (Sol · Glimmer · Qwen4 × tasks A–C × 3), read-only, 08:50–08:57 KST.

- Success: 26/27 (Sol 9/9, Qwen4 9/9, Glimmer 8/9) — already saturated, so Phase 1 effect will show in tokens/calls/bytes, not success rate.
- Median per run: 30,265 tokens, 6 tool calls, 645,175 bytes received — while the answer body is under 1 KB (`/p/40`: 729 B of 91,486 B HTML).
- 23/27 runs scanned the whole sitemap; `agent.json` found 0/27, `llms.txt` 1/27. New endpoints must hook into places agents already go: sitemap, `robots.txt`, HTML `<link rel="alternate">`, and 404 pages.
- Search: multi-word queries return 404 (HTML 45 KB); 7 of 10 search-using runs hit 404 and fell back to sitemap scanning. `/search.json` must return `200 + []` on zero results and search body text.
- Phase 1 cannot fix: hand-encoded Korean URLs (only A–C failure), `/p/37` answered instead of canonical `/p/36`, and the source inconsistency on 갈비스 (meta: paid, body: free by default).

Re-measure after deployment with `./run.sh` in `~/Projects/owner-research-1230/agent-baseline/`.

---

### 기준선 — 2026-12-30, Phase 1 배포 전

전체 보고서: `docs/baseline-2026-12-30.md` (원본: `~/Projects/owner-research-1230/agent-baseline/BASELINE.md`).
27판(Sol · Glimmer · Qwen4 × 과제 A–C × 3), 읽기 전용, 08:50–08:57 KST.

- 성공: 26/27 (Sol 9/9, Qwen4 9/9, Glimmer 8/9) — 이미 포화 상태라 Phase 1 효과는 성공률이 아니라 토큰·호출·바이트에서 보일 것.
- 한 판 중앙값: 토큰 30,265 · 도구 호출 6 · 받은 바이트 645,175 — 답 본문은 1 KB 안팎(`/p/40`: HTML 91,486 B 중 본문 729 B).
- 27판 중 23판이 sitemap을 통째 훑음; `agent.json` 발견 0/27, `llms.txt` 1/27. 새 끝점은 에이전트가 이미 가는 곳(sitemap · robots.txt · HTML `<link rel="alternate">` · 404 본문)에 걸어야 한다.
- 검색: 여러 낱말이면 404(HTML 45 KB); 검색을 쓴 10판 중 7판이 404를 받고 sitemap 훑기로 돌아감. `/search.json`은 0건에 `200 + []`를 주고 본문까지 찾아야 한다.
- Phase 1로 못 고치는 것: 한글 주소 손 인코딩(유일한 A–C 실패), `/p/37`을 정식 주소로 답함, 갈비스 원본 모순(meta: 유료 / 본문: 기본 무료).

배포 후 `~/Projects/owner-research-1230/agent-baseline/`에서 `./run.sh`로 같은 과제를 다시 잰다.
