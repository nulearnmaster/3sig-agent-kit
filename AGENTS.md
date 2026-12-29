# AGENTS.md — 이 저장소를 fork한 에이전트용 지침

당신은 이 저장소를 fork해서 어떤 웹사이트를 에이전트 친화적으로 개편하는
작업을 맡았다. 아래 순서를 따른다.

## 원칙

- 표현층(HTML·SEO)과 실행층(agent.json·API·MCP)을 분리하되,
  **단일 원본(single source of truth)**을 유지한다. HTML에 적힌 사실과
  API가 주는 사실이 다르면 안 된다.
- 당근은 "혜택"이 아니라 작업 성공 확률이다. `docs/theory.md`를 먼저 읽는다.
- 기존 파일(`llms.txt`, JSON-LD 등)은 버리지 않는다. 그 위에 얹는다.

## 절차

1. 대상 사이트를 브라우저로 접속해 현재 상태를 확인한다
   (홈, `robots.txt`, `llms.txt`, `sitemap.xml`, JSON-LD).
2. `examples/3sig.com/`을 복사해 `examples/<도메인>/`로 만든다.
3. `agent.json`을 채운다. 필수: `name`, `description`, `capabilities`,
   `endpoints`, `limits`, `policy`. 선택: `auth`, `citation`, `state`.
4. `README.md`(에이전트용)를 채운다 — 목적, 용어, 주의사항, 예시 호출.
5. `llms.txt`를 갱신한다. 기존 내용은 유지하고 agent.json 링크를 추가한다.
6. `python3 tools/validate_agent.py examples/<도메인>/agent.json` 으로 검증한다.
   실패하면 고친다. 통과해야 배포한다.
7. 배포 위치:
   - `/.well-known/agent.json`
   - `/llms.txt`
   - `/README.md` (에이전트용; GitHub README와 구분해 둔다)
8. `docs/metrics.md`의 지표로 배포 전·후를 기록한다.

## 금지

- CAPTCHA·봇 차단을 우회하려 하지 않는다. 대신 agent.json에 정식 경로를 제공한다.
- API가 없는 기능을 "가능하다"고 쓰지 않는다. capabilities는 실제로
  호출되는 것만 적는다.
- 비밀번호·토큰·비밀 키를 저장소에 커밋하지 않는다.
- 검증 도구가 실패한 상태로 배포하지 않는다.

## 완료 기준

- `agent.json` 검증 통과
- `llms.txt`에 agent.json 링크 존재
- 배포된 `/.well-known/agent.json`이 200을 반환하고 내용이 동일함
