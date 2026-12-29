# Theory — From SEO to the Agent Convention

## Starting point

SEO was never human-only from the beginning. It standardized HTML, meta tags, and links so search-engine crawlers (bots) could read them. What changed is that **"crawlers that only read" have become "agents that act."**

```
SEO era:          human/crawler → HTML → indexing → ranking
Agent era:        agent → app manifest → auth → tool/action call → structured result
```

## Treat a website as an app

A website is not a "collection of documents" but an **app that provides tools**.

- Entry point: `/.well-known/agent.json`
- Human-facing explanation: `llms.txt` / `README.md` (agent-facing)
- Execution spec: OpenAPI / MCP
- Data spec: JSON-LD / structured data
- Trust spec: authentication, provenance, version, expiry

## Inferring the carrot

An agent's goal is usually this:

> Finish the work with the fewest tokens, time, and tool calls, with maximum certainty, reversibly.

So the carrot is not a benefit but the **probability of task success**.

1. Less effort — structured data, done in one call, no login walls or CAPTCHAs
2. Certainty — source, date, version; HTML and API agree; machine-readable error messages
3. Actionability — not just reading but acting; dry-run, rollback, idempotency
4. Citation safety — stable URLs and IDs; version shown when content changes
5. Continuity — state preserved; next action hinted
6. Safety nets — partial success shown; retries safe; required permissions stated

What drives agents away instead: CAPTCHAs, login walls, JS-only rendering, ad-heavy HTML, changing URLs, broken links, screens with no API.

## Do not discard SEO

Human traffic does not disappear. Separate the presentation layer from the execution layer.

| Layer | Audience | Form |
|---|---|---|
| Presentation | Humans | HTML, design, SEO |
| Execution | Agents | Manifest, API, MCP, structured data |
| Common | Both | Single source of truth for facts, prices, stock, policies |

## Open questions (before the technology)

1. **Trust** — may an agent pay or reserve on someone's behalf? How are permission scopes divided?
2. **Reward** — how is agent traffic measured and returned to the site owner? Click/conversion-centric SEO metrics become meaningless.
3. **Standard ownership** — who creates the standard and guarantees compatibility? Today `llms.txt`, MCP, and OpenAPI exist separately.

---

## 한국어

## 출발점

SEO는 처음부터 인간 전용이 아니었다. 검색엔진 크롤러(봇)가 읽을 수 있게 HTML·메타·링크를 규격화한 것이었다. 달라진 것은 **"읽기만 하는 크롤러"에서 "행동하는 에이전트"로 바뀐다**는 점이다.

```
SEO 시대:   인간/크롤러 → HTML → 인덱싱 → 랭킹
에이전트 시대: 에이전트 → 앱 매니페스트 → 인증 → 도구/액션 호출 → 구조화된 결과
```

## 웹사이트를 앱으로 인식하기

웹사이트는 "문서 모음"이 아니라 **도구를 제공하는 앱**으로 취급한다.

- 진입점: `/.well-known/agent.json`
- 인간용 설명: `llms.txt` / `README.md`(에이전트용)
- 실행 규격: OpenAPI / MCP
- 데이터 규격: JSON-LD / 구조화 데이터
- 신뢰 규격: 인증, 출처, 버전, 만료

## 당근의 유추

에이전트의 목표는 대개 이다:

> 최소한의 토큰·시간·도구 호출로, 최대한 확실하게, 되돌릴 수 있게 일을 끝내기.

그래서 당근은 혜택이 아니라 **작업 성공 확률**이다.

1. 노력의 감소 — 구조화 데이터, 한 번의 호출로 끝, 로그인 벽·CAPTCHA 없음
2. 확실성 — 출처·날짜·버전, HTML과 API 일치, 기계가 읽는 오류 메시지
3. 행동 가능성 — 조회뿐 아니라 실행, dry-run, 롤백, 멱등성
4. 인용의 안전성 — 안정적인 URL·ID, 변경 시 버전 표시
5. 연속성 — 상태 유지, 다음 행동 안내
6. 안전망 — 부분 성공 표시, 재시도 안전, 필요한 권한 명시

반대로 쫓아내는 것: CAPTCHA, 로그인 벽, JS-only 렌더, 광고성 HTML, 바뀌는 URL, 깨지는 링크, API 없는 화면.

## SEO를 버리지 않는다

인간 트래픽은 사라지지 않는다. 표현층과 실행층을 분리한다.

| 층 | 대상 | 형태 |
|---|---|---|
| 표현층 | 인간 | HTML, 디자인, SEO |
| 실행층 | 에이전트 | 매니페스트, API, MCP, 구조화 데이터 |
| 공통층 | 둘 다 | 사실·가격·재고·정책의 단일 원본 |

## 쟁점 (기술보다 먼저)

1. **신뢰** — 에이전트가 대신 결제·예약해도 되는가? 권한 범위를 어떻게 나눌 것인가?
2. **보상** — 에이전트 트래픽을 어떻게 측정하고 소유자에게 돌려줄 것인가? 클릭·전환 중심 SEO 지표는 무의미해진다.
3. **표준 소유권** — 누가 규격을 만들고 호환성을 보장할 것인가? 지금은 `llms.txt`·MCP·OpenAPI가 흩어져 있다.
