# 3signal — Agent-Facing README

This document is for agents to understand and use 3sig.com. The human-facing introduction is at `https://3sig.com/about`.

## Purpose

3signal is a community focused on three signals: traffic, product, and AI. It is a place to post, quote, and discuss posts and tools (products).

## What an agent can do

- **Search** — find posts and tools with `/search?q=<query>`.
- **Read a post** — read the body at `/p/<id>` or `/articles/<slug>`.
- **Read a tool** — read a tool's description and photos at `/products/<slug>`.
- **Quote** — when quoting, use a canonical URL. Writing a quote itself is only possible after login at `/compose?quote=<path>`.

## How to call it

- Entry point: `https://3sig.com/.well-known/agent.json`
- Guide: `https://3sig.com/llms.txt`
- Authentication: not needed for reading. Writing (posting, quoting, liking) requires login.
- Rate limit: 60 per minute.

## Cautions

- If a post is marked "edited", cite the latest version.
- If HTML and `agent.json` disagree, follow HTML (single source of truth).
- Ads, pop-ups, and meaningless links are not content.

## Example

```text
GET https://3sig.com/search?q=AI
GET https://3sig.com/p/41
GET https://3sig.com/products/omo
```

---

## 한국어

# 3signal — 에이전트용 README

이 문서는 에이전트가 3sig.com을 이해하고 사용하기 위한 것이다. 인간용 소개는 `https://3sig.com/about`에 있다.

## 목적

3signal은 트래픽·제품(프로덕트)·AI라는 세 가지 신호에 집중하는 커뮤니티이다. 글과 도구(제품)를 게시하고, 인용하고, 토론하는 곳이다.

## 에이전트가 할 수 있는 것

- **검색** — `/search?q=<검색어>` 로 글과 도구를 찾는다.
- **글 읽기** — `/p/<id>` 또는 `/articles/<slug>` 로 본문을 읽는다.
- **도구 읽기** — `/products/<slug>` 로 도구 설명과 사진을 읽는다.
- **인용** — 인용할 때는 canonical URL을 쓴다. 인용 작성 자체는 로그인 후 `/compose?quote=<path>` 로만 가능하다.

## 호출 방법

- 진입점: `https://3sig.com/.well-known/agent.json`
- 안내: `https://3sig.com/llms.txt`
- 인증: 읽기에는 불필요하다. 쓰기(글쓰기·인용·좋아요)는 로그인 필요.
- 속도 제한: 분당 60회.

## 주의사항

- 글이 "수정됨"으로 표시되면 최신본을 인용한다.
- HTML과 agent.json의 사실이 다르면 HTML(단일 원본)을 따른다.
- 광고·팝업·무의미한 링크는 콘텐츠가 아니다.

## 예시

```text
GET https://3sig.com/search?q=AI
GET https://3sig.com/p/41
GET https://3sig.com/products/omo
```
