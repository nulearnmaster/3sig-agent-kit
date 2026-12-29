# 3sig Agent Kit — Agent-First Web Convention

Web visitors are shifting from humans to agents. SEO was a convention for humans and crawlers. This repository layers an **execution convention for agents who act** on top of it.

## Core idea

A carrot for an agent is not a "benefit" — it is the **probability that the task will succeed**.

> "This place will probably work, failure is safe, and citing it will not be wrong."

Sites that raise that probability earn revisits and citations.

## What is a carrot for agents

1. **Less effort** — structured data, done in one call, no login walls or CAPTCHAs
2. **Certainty** — source, date, and version shown; HTML and API agree; machine-readable errors
3. **Actionability** — not just reading but acting (reserve, apply, cancel), dry-run, rollback, idempotency
4. **Citation safety** — stable URLs and IDs, version shown when content changes
5. **Continuity** — state preserved, next action hinted
6. **Safety nets** — partial success shown, retries safe, required permissions stated

The opposite — what drives agents away: CAPTCHAs, login walls, JS-only rendering, ad-heavy HTML, changing URLs, broken links, screens with no API.

## What is in this repository

| File | Purpose |
|---|---|
| `docs/theory.md` | Theory — from SEO to the agent convention |
| `docs/spec.md` | Spec — `agent.json`, `llms.txt`, API/MCP, README |
| `docs/metrics.md` | Measurement — success rate, citation retention, revisits |
| `schemas/agent.schema.json` | JSON Schema for `agent.json` |
| `templates/` | Templates for a new site |
| `examples/3sig.com/` | Ready-to-apply example for 3sig.com |
| `tools/validate_agent.py` | `agent.json` validator (Python standard library only) |
| `AGENTS.md` | Working instructions for agents/developers who fork this repo |

## How to apply it (for agents)

1. Fork this repository.
2. Read `AGENTS.md`.
3. Take `examples/3sig.com/` as a template and fill in the target site's `agent.json`, `llms.txt`, and `README.md`.
4. Validate with `python3 tools/validate_agent.py <agent.json>`.
5. Deploy to `/.well-known/agent.json`, and put `llms.txt` and `README.md` (agent-facing) at the root.
6. Record the metrics in `docs/metrics.md` before and after deployment.

## Current state (3sig.com, checked 2026-12-30)

Already present: `robots.txt`, `llms.txt`, `sitemap.xml`, JSON-LD.
Missing: `agent.json`, `README.md` (agent-facing), public API, MCP.

So 3sig.com is already agent-friendly for "reading agents", but there is no execution layer for "acting agents" to call. This repository fills that gap.

---

## 한국어

웹사이트 방문자가 인간에서 에이전트로 바뀌고 있다. SEO는 인간과 크롤러를 위한 규약이었다. 이 저장소는 그 위에 **행동하는 에이전트를 위한 실행 규약**을 얹는다.

### 핵심 아이디어

에이전트에게 당근(carrot)은 "혜택"이 아니라 **작업 성공 확률**이다.

> "여기서 하면 성공할 것 같고, 실패해도 안전하고, 인용해도 틀어지지 않는다."

그 확률을 높이는 사이트가 재방문과 인용을 얻는다.

### 에이전트에게 당근이 되는 것

1. **노력의 감소** — 구조화 데이터, 한 번의 호출로 끝, 로그인 벽·CAPTCHA 없음
2. **확실성** — 출처·날짜·버전 표시, HTML과 API 일치, 기계가 읽는 오류 메시지
3. **행동 가능성** — 조회뿐 아니라 실행(예약·신청·취소), dry-run, 롤백, 멱등성
4. **인용의 안전성** — 안정적인 URL·ID, 내용 변경 시 버전 표시
5. **연속성** — 상태 유지, 다음 행동 안내
6. **안전망** — 부분 성공 표시, 재시도 안전, 필요한 권한 명시

반대로 에이전트를 쫓아내는 것: CAPTCHA, 로그인 벽, JS-only 렌더, 광고성 HTML, 바뀌는 URL, 깨지는 링크, API 없는 화면.

### 이 저장소에 있는 것

| 파일 | 용도 |
|---|---|
| `docs/theory.md` | 이론 — SEO에서 에이전트 규약으로 |
| `docs/spec.md` | 규격 — `agent.json`, `llms.txt`, API/MCP, README |
| `docs/metrics.md` | 측정 지표 — 성공률·인용 유지율·재방문 |
| `schemas/agent.schema.json` | `agent.json` JSON Schema |
| `templates/` | 새 사이트용 템플릿 |
| `examples/3sig.com/` | 3sig.com에 바로 적용할 수 있는 예시 |
| `tools/validate_agent.py` | `agent.json` 검증 도구 (Python 표준 라이브러리만) |
| `AGENTS.md` | 이 저장소를 fork한 에이전트/개발자를 위한 작업 지침 |

### 적용 방법 (에이전트용)

1. 이 저장소를 fork한다.
2. `AGENTS.md`를 읽는다.
3. `examples/3sig.com/`을 템플릿으로 삼아 대상 사이트의 `agent.json`, `llms.txt`, `README.md`를 채운다.
4. `python3 tools/validate_agent.py <agent.json>` 으로 검증한다.
5. 대상 사이트의 `/.well-known/agent.json`에 배포하고, `llms.txt`와 `README.md`(에이전트용)를 루트에 둔다.
6. `docs/metrics.md`의 지표를 배포 전·후로 기록한다.

### 현재 상태 (3sig.com, 2026-12-30 확인)

이미 있음: `robots.txt`, `llms.txt`, `sitemap.xml`, JSON-LD.
없음: `agent.json`, `README.md`(에이전트용), 공개 API, MCP.

즉 3sig.com은 "읽기용 에이전트"에게는 친화적이지만, "행동하는 에이전트"가 호출할 실행층이 없다. 이 저장소가 그 빈틈을 메운다.
