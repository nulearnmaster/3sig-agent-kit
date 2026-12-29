# AGENTS.md — Instructions for agents who fork this repository

You forked this repository to make a website agent-friendly. Follow the steps below.

## Principles

- Separate the presentation layer (HTML, SEO) from the execution layer (`agent.json`, API, MCP), but keep a **single source of truth**. The facts in HTML and the facts from the API must not differ.
- A carrot is not a benefit but the probability of task success. Read `docs/theory.md` first.
- Do not throw away existing files (`llms.txt`, JSON-LD, etc.). Layer on top of them.

## Procedure

1. Visit the target site in a browser and check the current state (home, `robots.txt`, `llms.txt`, `sitemap.xml`, JSON-LD).
2. Copy `examples/3sig.com/` to `examples/<domain>/`.
3. Fill in `agent.json`. Required: `name`, `description`, `capabilities`, `endpoints`, `limits`, `policy`. Optional: `auth`, `citation`, `state`.
4. Fill in `README.md` (agent-facing) — purpose, terminology, example calls, cautions.
5. Update `llms.txt`. Keep existing content and add the `agent.json` link.
6. Validate with `python3 tools/validate_agent.py examples/<domain>/agent.json`. Fix failures. Deploy only after it passes.
7. Deploy to:
   - `/.well-known/agent.json`
   - `/llms.txt`
   - `/README.md` (agent-facing; keep distinct from the GitHub README)
8. Record the metrics in `docs/metrics.md` before and after deployment.

## Prohibited

- Do not try to bypass CAPTCHAs or bot blocks. Instead, provide an official path in `agent.json`.
- Do not claim a capability is possible when there is no API for it. List only capabilities that are actually callable.
- Do not commit passwords, tokens, or secret keys to this repository.
- Do not deploy while the validator fails.

## Definition of done

- `agent.json` validation passes
- `llms.txt` contains a link to `agent.json`
- The deployed `/.well-known/agent.json` returns 200 with identical content

---

## 한국어

당신은 이 저장소를 fork해서 어떤 웹사이트를 에이전트 친화적으로 개편하는 작업을 맡았다. 아래 순서를 따른다.

### 원칙

- 표현층(HTML·SEO)과 실행층(agent.json·API·MCP)을 분리하되, **단일 원본(single source of truth)**을 유지한다. HTML에 적힌 사실과 API가 주는 사실이 다르면 안 된다.
- 당근은 "혜택"이 아니라 작업 성공 확률이다. `docs/theory.md`를 먼저 읽는다.
- 기존 파일(`llms.txt`, JSON-LD 등)은 버리지 않는다. 그 위에 얹는다.

### 절차

1. 대상 사이트를 브라우저로 접속해 현재 상태를 확인한다 (홈, `robots.txt`, `llms.txt`, `sitemap.xml`, JSON-LD).
2. `examples/3sig.com/`을 복사해 `examples/<도메인>/`로 만든다.
3. `agent.json`을 채운다. 필수: `name`, `description`, `capabilities`, `endpoints`, `limits`, `policy`. 선택: `auth`, `citation`, `state`.
4. `README.md`(에이전트용)를 채운다 — 목적, 용어, 예시 호출, 주의사항.
5. `llms.txt`를 갱신한다. 기존 내용은 유지하고 agent.json 링크를 추가한다.
6. `python3 tools/validate_agent.py examples/<도메인>/agent.json` 으로 검증한다. 실패하면 고친다. 통과해야 배포한다.
7. 배포 위치:
   - `/.well-known/agent.json`
   - `/llms.txt`
   - `/README.md` (에이전트용; GitHub README와 구분해 둔다)
8. `docs/metrics.md`의 지표로 배포 전·후를 기록한다.

### 금지

- CAPTCHA·봇 차단을 우회하려 하지 않는다. 대신 agent.json에 정식 경로를 제공한다.
- API가 없는 기능을 "가능하다"고 쓰지 않는다. capabilities는 실제로 호출되는 것만 적는다.
- 비밀번호·토큰·비밀 키를 저장소에 커밋하지 않는다.
- 검증 도구가 실패한 상태로 배포하지 않는다.

### 완료 기준

- `agent.json` 검증 통과
- `llms.txt`에 agent.json 링크 존재
- 배포된 `/.well-known/agent.json`이 200을 반환하고 내용이 동일함
