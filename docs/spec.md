# 규격 — 에이전트 친화 웹사이트

## 1. `/.well-known/agent.json` (필수)

에이전트가 가장 먼저 읽는 진입점. 스키마: `schemas/agent.schema.json`.

필수 필드:

- `name`, `description` — 앱 이름과 한 줄 설명
- `capabilities` — 실제로 호출 가능한 도구 목록 (이름 + 설명 + 입력/출력)
- `endpoints` — `mcp`, `openapi`, `llms`, `readme` 등 URL
- `limits` — `requests_per_minute` 등 속도 제한
- `policy` — 사용 정책 URL

선택 필드: `auth`(인증 방식·스코프), `citation`(인용 규칙),
`state`(상태 유지 방식), `version`.

규칙:

- capabilities에 실제로 호출되지 않는 기능을 적지 않는다.
- 배포된 파일과 저장소 예시가 동일해야 한다.
- 배포 전 `tools/validate_agent.py`로 검증한다.

## 2. `/llms.txt` (필수)

에이전트용 안내 문서. 기존 SEO의 meta description보다 상세하다.
목적, 섹션 링크, 용어, 주의사항을 포함한다. `agent.json` 링크를 반드시
넣는다. (3sig.com은 이미 보유 — 갱신만 하면 된다.)

## 3. `/README.md` (에이전트용, 필수)

GitHub README와 구분한다. 에이전트가 목적·용어·예시 호출·주의사항을
이해하는 문서. "이 사이트에서 무엇을 할 수 있고, 어떻게 호출하는가"를
자연어로 설명한다.

## 4. 실행 규격 (가능하면)

- **OpenAPI**: REST 호출 규격. `/openapi.json`에 둔다.
- **MCP**: 도구 서버. `endpoints.mcp`에 URL을 둔다.
- 둘 다 없으면 capabilities는 `read_only`로 표시한다.

## 5. 데이터 규격

JSON-LD(WebSite/Organization, Article 등)를 유지한다. HTML과 API의 사실이
다르면 안 된다 — 단일 원본이 원칙이다.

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

통과해야 배포한다. 배포 후 `/.well-known/agent.json`이 200을 반환하는지
확인한다.
