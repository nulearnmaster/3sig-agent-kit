# Spec — Agent-Friendly Website

## 1. `/.well-known/agent.json` (required)

The entry point an agent reads first. Schema: `schemas/agent.schema.json`.

Required fields:

- `name`, `description` — app name and one-line description
- `capabilities` — actually callable tools (name + description + input/output)
- `endpoints` — `mcp`, `openapi`, `llms`, `readme`, etc. URLs
- `limits` — e.g. `requests_per_minute`
- `policy` — usage policy URL

Optional fields: `auth` (method and scopes), `citation` (citation rules), `state` (state handling), `version`.

Rules:

- Do not list in capabilities a function that is not actually callable.
- The deployed file and the repository example must be identical.
- Validate with `tools/validate_agent.py` before deploying.

## 2. `/llms.txt` (required)

An agent-facing guide. More detailed than the SEO-era meta description. Includes purpose, section links, terminology, and cautions. Must include the `agent.json` link. (3sig.com already has one — just update it.)

## 3. `/README.md` (agent-facing, required)

Keep distinct from the GitHub README. A document so an agent understands the purpose, terminology, example calls, and cautions. Explains in natural language "what can be done on this site and how to call it."

## 4. Execution spec (when possible)

- **OpenAPI**: REST call spec. Put it at `/openapi.json`.
- **MCP**: tool server. Put the URL in `endpoints.mcp`.
- If neither exists, mark capabilities as `read_only`.

## 5. Data spec

Keep JSON-LD (WebSite/Organization, Article, etc.). If HTML and API facts differ, that is forbidden — a single source of truth is the principle.

## 6. Deployment locations

```
https://<domain>/.well-known/agent.json
https://<domain>/llms.txt
https://<domain>/README.md
https://<domain>/openapi.json   (if any)
```

## 7. Validation

```bash
python3 tools/validate_agent.py examples/3sig.com/agent.json
```

Deploy only after it passes. After deployment, confirm `/.well-known/agent.json` returns 200.

---

## 한국어

## 1. `/.well-known/agent.json` (필수)

에이전트가 가장 먼저 읽는 진입점. 스키마: `schemas/agent.schema.json`.

필수 필드:

- `name`, `description` — 앱 이름과 한 줄 설명
- `capabilities` — 실제로 호출 가능한 도구 목록 (이름 + 설명 + 입력/출력)
- `endpoints` — `mcp`, `openapi`, `llms`, `readme` 등 URL
- `limits` — `requests_per_minute` 등 속도 제한
- `policy` — 사용 정책 URL

선택 필드: `auth`(인증 방식·스코프), `citation`(인용 규칙), `state`(상태 유지 방식), `version`.

규칙:

- capabilities에 실제로 호출되지 않는 기능을 적지 않는다.
- 배포된 파일과 저장소 예시가 동일해야 한다.
- 배포 전 `tools/validate_agent.py`로 검증한다.

## 2. `/llms.txt` (필수)

에이전트용 안내 문서. 기존 SEO의 meta description보다 상세하다. 목적, 섹션 링크, 용어, 주의사항을 포함한다. `agent.json` 링크를 반드시 넣는다. (3sig.com은 이미 보유 — 갱신만 하면 된다.)

## 3. `/README.md` (에이전트용, 필수)

GitHub README와 구분한다. 에이전트가 목적·용어·예시 호출·주의사항을 이해하는 문서. "이 사이트에서 무엇을 할 수 있고, 어떻게 호출하는가"를 자연어로 설명한다.

## 4. 실행 규격 (가능하면)

- **OpenAPI**: REST 호출 규격. `/openapi.json`에 둔다.
- **MCP**: 도구 서버. `endpoints.mcp`에 URL을 둔다.
- 둘 다 없으면 capabilities는 `read_only`로 표시한다.

## 5. 데이터 규격

JSON-LD(WebSite/Organization, Article 등)를 유지한다. HTML과 API의 사실이 다르면 안 된다 — 단일 원본이 원칙이다.

## 6. 배포 위치

```
https://<도메인>/.well-known/agent.json
https://<도메인>/llms.txt
https://<도메인>/README.md
https://<도메인>/openapi.json   (있으면)
```

## 7. 검증

```bash
python3 tools/validate_agent.py examples/3sig.com/agent.json
```

통과해야 배포한다. 배포 후 `/.well-known/agent.json`이 200을 반환하는지 확인한다.

## Phase 1 — First execution layer (3sig.com, 1–2 hours)

Until these two endpoints exist, "less effort" is still zero:

- `GET /search.json?q=` — structured search results (not HTML).
- `GET /p/<id>.md` — one post as Markdown.

Rules for Phase 1: return the same facts as the HTML (single source of truth),
set `Content-Type` accordingly, and validate the manifest afterwards.

---

### Phase 1 — 첫 실행 층 (3sig.com, 1–2시간)

아래 두 엔드포인트가 생기기 전에는 "노력의 감소"가 아직 0이다.

- `GET /search.json?q=` — 구조화된 검색 결과 (HTML 아님).
- `GET /p/<id>.md` — 글 하나를 Markdown으로.

Phase 1 규칙: HTML과 동일한 사실(단일 원본)을 반환하고, `Content-Type`을
맞추며, 이후 매니페스트를 검증한다.
