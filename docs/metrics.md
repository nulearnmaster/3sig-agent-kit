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
