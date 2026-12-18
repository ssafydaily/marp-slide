# AI Agent

## AI 에이전트

**오픈 AI**
> - [AI 에이전트 개발 가이드](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/)
> - 사용자를 대신하여 독립적으로 작업을 수행하는 시스템
> - 샘 알트만 "3가지 관찰" 에서 AI 에이전트를 "가상의 동료" 로 언급


--------



**앤트로픽**
[Building effective agents](https://www.anthropic.com/research/building-effective-agents)

> - 자율적으로 주어진 일을 수행하는 에이전틱 시스템
>   - 워크플로우(Workflows)는 사전에 정의된 코드 경로를 통해 LLM과 도구를 조율(orchestrate)하는 시스템
>   - 반면, 에이전트(Agents)는 LLM이 스스로의 프로세스와 도구 사용을 동적으로 지휘하며, 작업을 완수하는 방식에 대한 제어권을 유지하는 시스템

--------

**구글**
[AI 에이전트란?](https://cloud.google.com/discover/what-are-ai-agents?hl=ko)

> - AI를 사용해 사용자를 대신하여 목표를 추구하고 태스크를 완료하는 소프트웨어
> - 추론 / 계획 / 기억 이 가능하고 일정 수준의 자율성으로 의사결정, 학습, 조정 수행


-------

## 공통 정의

> **AI 에이전트란, AI(LLM)가 스스로 판단하고 계획해서 사용자를 대신해 주어진 목표를 자율적으로 완수하는 시스템이다.**

## 핵심 키워드 3가지

1. **위임 (Delegation)**: 사람이 하던 일을 대신 처리합니다.
2. **자율성 (Autonomy)**: 매 단계마다 사람이 지시하지 않아도 독립적으로 움직입니다.
3. **판단 (Reasoning)**: 정해진 경로를 따르지 않고, 무엇을 어떤 도구로 할지 AI가 스스로 결정합니다.


---------

## AI 에이전트는 필수

- AI 선도 기업의 최상위 전략이자 미션은 에이전트 구축
- OpenAI 에이전트 모드 출시
- MS copilot 스튜디오 출시
- Google 에이전트 스페이스 출시
- Anthropic MCP 표준 공개


-------------

OpenAI, Anthropic, Google의 최신 에이전트 기술 현황을 확인해서 정리해 드리겠습니다.

주요 3사는 공통적으로 **① 에이전트를 만드는 SDK**, **② 외부와 연결하는 표준 프로토콜**, **③ 실행·운영 인프라**를 제공합니다.

## OpenAI

- **Responses API**: 에이전트를 만들 때 쓰는 기본 API입니다. 기존 Chat Completions API의 단순함에 Assistants API의 도구 사용 능력을 더한 형태입니다. Web 검색, 파일 검색, 컴퓨터 조작 같은 내장 도구를 함께 쓸 수 있습니다.
- **Agents SDK**: 오픈소스 프레임워크이고 Python과 TypeScript 버전이 있습니다. 역할별로 에이전트를 나누어 정의하고, 에이전트끼리 제어권을 넘기는 handoff와 입출력 안전 점검(guardrail)을 지원합니다. 실험 프로젝트였던 Swarm을 대체한 것으로, OpenAI가 아닌 다른 회사의 모델에서도 동작합니다.
- **Agents API**: 에이전트 루프를 OpenAI가 관리하는 Codex harness에서 실행하는 방식입니다. 루프를 직접 짜고 싶다면 Responses API를, SDK에 맡기고 싶다면 Agents SDK를 고르면 됩니다.
- **AGENTS.md**: 코딩 에이전트에게 프로젝트 규칙, 빌드 방법 같은 맥락을 알려 주는 파일 형식입니다. 사실상의 업계 표준으로 자리잡았습니다.

## Anthropic

- **MCP (Model Context Protocol)**: AI와 외부 도구, 데이터를 연결하는 표준 프로토콜입니다. 2024년 11월에 처음 공개됐고, 이후 Microsoft Copilot, ChatGPT, Gemini도 채택했습니다. 공개된 MCP 서버는 10,000개가 넘습니다.
- **Claude Agent SDK**: Claude Code 내부에서 쓰는 harness를 그대로 가져다 자신만의 에이전트 앱을 만들 수 있게 한 도구입니다. Subagent, Hook, MCP, Session을 지원합니다.
- **Agent Skills**: 특정 작업을 처리하는 방법을 `SKILL.md` 파일로 정리해 두고, 에이전트가 필요할 때 불러 쓰게 하는 방식입니다. SDK에서는 `.claude/skills/` 디렉터리에 둔 파일로 정의합니다.

## Google

- **ADK (Agent Development Kit)**: 오픈소스 에이전트 프레임워크입니다. Python ADK는 v1.0.0에 도달해 production 환경에서 쓸 수 있는 수준이 됐습니다. Java 버전도 있고, 모델과 배포 환경을 자유롭게 고를 수 있습니다.
- **A2A (Agent2Agent) 프로토콜**: 에이전트끼리 통신하기 위한 표준입니다. ADK, LangGraph, Crew.ai 등 어떤 프레임워크나 회사에서 만든 에이전트든 서로 대화할 수 있게 해 줍니다.
- **Vertex AI Agent Engine**: 에이전트를 production에 배포하고 관리하며 규모를 늘리는 managed 서비스입니다. Tracing과 모니터링도 제공합니다.

## 한눈에 비교

| 구분 | OpenAI | Anthropic | Google |
|---|---|---|---|
| 개발 SDK | Agents SDK | Claude Agent SDK | ADK |
| 핵심 표준 | AGENTS.md | **MCP** (에이전트와 도구 연결) | **A2A** (에이전트끼리 연결) |
| 실행 인프라 | Agents API, Responses API | Claude Code harness | Vertex AI Agent Engine |

## 업계 흐름

경쟁사끼리도 표준은 함께 만드는 쪽으로 가고 있습니다. 2025년 12월 Linux Foundation 산하에 **Agentic AI Foundation (AAIF)**이 생겼습니다. Anthropic, Block, OpenAI가 공동 설립했고 Google, Microsoft, AWS 등이 후원합니다. Anthropic의 MCP, Block의 goose, OpenAI의 AGENTS.md가 첫 프로젝트로 기증됐습니다.

교육 자료에서는 "**MCP = 에이전트가 도구를 쓰는 방법, A2A = 에이전트가 다른 에이전트와 협업하는 방법**"으로 정리하면 두 표준의 역할을 쉽게 구분할 수 있습니다.

-------------

# AI 에이전트는 최종 목표가 아닌 과정이다.

=> AGI로 가는 과정


--------------

# AI 에이전트 어떤계 있나?
- 코딩 에이전트
  - cursor, cline, claude code
- 고객 서비스: 인간 대신 고객 응대
  - Salesforce AgentForce
- ChatGPT 에이전트








