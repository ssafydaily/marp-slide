# Skills

## 1. 스킬의 필요성

### 스킬이란?

- `SKILL.md` 파일에 지시사항을 작성하면 클로드가 이를 **자신의 도구 상자(toolkit)에 추가**한다.
- 공식 정의 : 지시사항, 스크립트, 리소스를 담은 **폴더**로, 에이전트가 필요할 때 **찾아서 동적으로 불러오는** 능력 단위

> "Skills are reusable, filesystem-based resources that give Claude domain-specific expertise:
> workflows, context, and best practices that turn a general-purpose agent into a specialist."
> — 범용 에이전트를 **전문가(specialist)** 로 바꿔 주는 재사용 가능한 리소스

- 공식 블로그의 비유 : 스킬을 만드는 것은 **신입 사원용 온보딩 가이드**를 만드는 것과 같다.
  - 클로드는 이미 똑똑하지만, **우리 팀의 절차·규칙·도구 사용법**은 모른다.
  - 스킬은 그 "우리만의 방식"을 문서와 코드로 넘겨주는 수단이다.


------

### 왜 필요한가? ① 반복 제거

- 프롬프트는 **대화 단위**의 일회성 지시 → 대화가 바뀌면 같은 설명을 다시 해야 한다.
- 스킬은 **필요할 때 자동으로 로드**되므로 한 번 만들면 계속 재사용된다.

> 공식 문서가 말하는 스킬을 만들 시점
> - 같은 지시사항, 체크리스트, 다단계 절차를 **채팅창에 계속 붙여넣고 있을 때**
> - `CLAUDE.md` 의 어떤 섹션이 "사실"이 아니라 **"절차"로 커져 버렸을 때**


### 왜 필요한가? ② 컨텍스트 절약 — 점진적 공개(Progressive Disclosure)

- 스킬의 핵심 설계 원칙 : **필요한 만큼만, 필요한 순간에** 컨텍스트에 올린다.

| 단계 | 언제 로드되나 | 로드되는 내용 | 비용 |
|------|--------------|--------------|------|
| Level 1 : 메타데이터 | 시작 시 항상 | `name`, `description` | 스킬당 약 100 토큰 |
| Level 2 : 본문 | 스킬이 트리거될 때 | `SKILL.md` 본문 | 5k 토큰 미만 |
| Level 3+ : 부가 파일 | 실제로 필요할 때 | 참고 문서, 스크립트 등 | 접근 전까지 0 |

- 그래서 스킬을 **많이 설치해도 컨텍스트 부담이 거의 없다.**
  - 트리거되기 전까지는 이름과 설명만 컨텍스트를 차지
- `CLAUDE.md` 와의 차이

| 구분 | CLAUDE.md | Skill |
|------|-----------|-------|
| 로드 시점 | 세션 시작 시 **항상** 전부 | 메타데이터만 상주, 본문은 **사용할 때** |
| 적합한 내용 | 항상 지켜야 할 사실·규칙 | 특정 작업의 절차·참고 자료 |
| 긴 문서의 비용 | 매 세션 토큰 소모 | 필요할 때까지 거의 0 |

> "Unlike CLAUDE.md content, a skill's body loads only when it's used,
> so long reference material costs almost nothing until you need it."


### 왜 필요한가? ③ 스크립트로 결정적(deterministic) 실행

- 스킬에는 지시문뿐 아니라 **실행 가능한 스크립트**를 함께 넣을 수 있다.
- 클로드가 스크립트를 실행하면 **스크립트 코드 자체는 컨텍스트에 올라가지 않고, 출력 결과만** 토큰을 소모한다.
  - 예 : `validate_form.py` 실행 → `"Validation passed"` 같은 결과만 컨텍스트에 들어감
- 매번 코드를 새로 생성하는 것보다 **효율적이고**, 코드는 결정적이므로 **일관되고 반복 가능한** 결과를 낸다.

> 01장의 워크플로우 vs 에이전트 비교와 연결
> - 스크립트 = 정해진 경로(정적 워크플로우)
> - 언제·어떻게 쓸지 판단 = 모델(동적 에이전트)
> - → 스킬은 두 방식을 **하이브리드**로 결합한다.


### 왜 필요한가? ④ 조합과 공유

- **조합(Compose)** : 여러 스킬을 결합해 복잡한 다단계 작업을 수행
- **공유(Share)**
  - 개인 : `~/.claude/skills/`
  - 프로젝트 : `.claude/skills/` (git 커밋으로 팀 공유)
  - 플러그인으로 배포
- **표준** : Agent Skills **오픈 표준**을 따르므로 여러 AI 도구에서 동작
  - 클로드 코드는 여기에 호출 제어, 서브에이전트 실행, 동적 컨텍스트 주입 등을 확장

> 공식 블로그 : 사용 사례마다 맞춤 에이전트를 따로 만드는 대신,
> **조합 가능한 능력(composable capabilities)** 으로 하나의 에이전트를 전문화한다.


------

### 정리 : 공식 문서의 3가지 핵심 이점

| 이점 | 원문 | 의미 |
|------|------|------|
| 전문화 | **Specialize Claude** | 도메인 특화 작업에 맞게 능력을 맞춤 |
| 반복 감소 | **Reduce repetition** | 한 번 만들고 자동으로 사용 |
| 능력 조합 | **Compose capabilities** | 스킬을 결합해 복잡한 다단계 작업 수행 |

> 참고
> - https://code.claude.com/docs/en/skills
> - https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
> - https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

-----------------------------

## 2. 클로드 코드에서 스킬의 위치


### 저장 위치와 적용 범위

| 위치 | 경로 | 적용 범위 |
|------|------|-----------|
| 엔터프라이즈 | 관리형 설정 디렉터리의 `.claude/skills/<스킬명>/SKILL.md` | 조직이 배포한 머신의 **모든 사용자** |
| 개인 | `~/.claude/skills/<스킬명>/SKILL.md` | 이 머신의 **내 모든 프로젝트** |
| 프로젝트 | `.claude/skills/<스킬명>/SKILL.md` | **이 저장소**의 세션 (커밋하면 팀 전체 공유) |
| 중첩(Nested) | `<하위폴더>/.claude/skills/<스킬명>/SKILL.md` | 그 하위 폴더에서 시작했거나, 그 폴더의 파일을 다룰 때 |
| 추가 디렉터리 | `--add-dir` 로 추가한 폴더의 `.claude/skills/` | 해당 세션 |
| 플러그인 | `<플러그인>/skills/<스킬명>/SKILL.md` | 플러그인이 활성화된 곳, `/플러그인명:스킬명` 으로 호출 |

- 개인 스킬(`~/.claude/skills/`)은 로컬 머신 전용
  - Cowork, 클라우드 세션에서는 읽지 않는다.

> 범위가 넓을수록 "조직 표준", 좁을수록 "특정 작업 전용"
> - 엔터프라이즈 : 회사 보안·배포 규칙
> - 개인 : 나만의 작업 습관
> - 프로젝트 : 팀이 공유하는 저장소별 절차
> - 플러그인 : 여러 저장소·팀에 배포하는 패키지


### 프로젝트 스킬의 탐색 규칙

- 클로드 코드는 **시작한 디렉터리부터 저장소 루트까지** 모든 상위 폴더의 `.claude/skills/` 를 로드한다.
  - 예 : `packages/frontend/` 에서 시작해도 루트의 스킬을 사용할 수 있다.
- 시작 디렉터리 **아래** 의 `.claude/skills/` (중첩 스킬)는 시작 시 로드되지 않는다.
  - 클로드가 그 하위 폴더의 파일을 **처음 읽거나 편집할 때** 로드되고, 이후 세션 내내 유지
  - 미리 쓰고 싶다면 `/add-dir <하위폴더>` 실행

```
repo/
├── .claude/skills/deploy/        → /deploy           (루트, 시작 시 로드)
└── apps/web/
    └── .claude/skills/deploy/    → /apps/web:deploy  (해당 폴더 작업 시 로드)
```

> 모노레포에서 **패키지별로 다른 절차** 를 둘 수 있다.

![스킬 저장 위치와 적용 범위](images/02_skill_locations.svg)


------

### 이름이 겹칠 때의 우선순위

- **엔터프라이즈 > 개인 > 프로젝트**
  - 세 곳에 모두 `deploy` 가 있으면 `/deploy` 는 엔터프라이즈 스킬이 실행된다.
- **스킬 > `.claude/commands/`** : 같은 이름이면 스킬이 이긴다.
- **플러그인 스킬** 은 `플러그인명:스킬명` 으로 네임스페이스가 붙어 충돌하지 않는다.
- **루트 vs 중첩** : 둘 다 로드되며, 중첩 스킬은 경로 접두사가 붙는다. (`/apps/web:deploy`)
- **추가 디렉터리** : 기존 스킬이 원래 이름을 유지하고, 추가된 쪽은 접두사가 붙는다.
  - 예 : `--add-dir ../cli` → 프로젝트는 `/verify`, 추가 폴더는 `/cli:verify`


### 커스텀 명령어(`.claude/commands/`)와의 관계

- **커스텀 명령어는 스킬로 통합되었다.**
  - 기존 `.claude/commands/deploy.md` 도 그대로 동작하며 `/deploy` 로 호출된다.
  - 부가 파일이 필요하면 `.claude/skills/deploy/SKILL.md` 로 옮기면 된다. (호출 방법은 동일)
- 새로 만드는 작업은 **스킬을 권장** — 부가 파일(문서, 스크립트)을 함께 둘 수 있기 때문


### 변경 사항 반영

- 클로드 코드는 스킬 디렉터리를 **감시** 한다.
  - 개인 / 프로젝트 / `--add-dir` 의 `.claude/skills/` 에서 추가·수정·삭제하면 **현재 세션에 바로 반영**
- 새 스킬이 보이지 않으면 `/reload-skills` 실행
- 스킬 삭제 = 해당 스킬 **폴더를 삭제**

> 참고
> - https://code.claude.com/docs/en/skills


-------------------

## 3. 스킬의 구조와 실행

### 스킬의 기본 구조

- 스킬 하나 = **폴더 하나**, 필수 파일은 `SKILL.md` 뿐이다.
- 폴더 이름이 기본 명령어 이름이 된다. (`deploy/` → `/deploy`)

```
my-skill/
├── SKILL.md        (필수 - 개요와 안내)
├── reference.md    (상세 문서 - 필요할 때 로드)
├── examples.md     (사용 예시 - 필요할 때 로드)
└── scripts/
    └── helper.py   (유틸 스크립트 - 로드하지 않고 실행만)
```

> - `SKILL.md` 는 500줄 이하로 유지하고, 부가 파일은 `SKILL.md` 에서 언제 읽을지 안내한다.
> - 1장의 **점진적 공개** 가 폴더 구조로 구현된 형태

### SKILL.md

- YAML 프론트매터 + 마크다운 본문

![SKILL.md 구조](images/03_skill_md_structure.svg)


#### 동적 컨텍스트 주입

- `` !`명령어` `` : 스킬 내용이 클로드에게 전달되기 **전에** 셸 명령을 실행하고, 그 줄을 **명령의 출력으로 치환**한다.
  - 클로드는 명령이 아니라 **실제 데이터**를 받는다.
  - 명령은 클로드가 아니라 **클로드 코드(하네스)** 가 실행한다.

```markdown
---
description: Summarizes uncommitted changes and flags anything risky.
---

## Current changes

!`git diff HEAD`

## Instructions

Summarize the changes above in two or three bullet points, ...
```

- 위 스킬을 호출하면 `` !`git diff HEAD` `` 자리에 **현재 diff 내용이 채워진 상태**로 클로드에게 전달된다.

| 규칙 | 내용 |
|------|------|
| 인식 위치 | `!` 가 **줄 맨 앞** 이거나 **공백 바로 뒤** 일 때만 |
| 여러 줄 명령 | ` ```! ` 로 여는 코드 블록 사용 |
| 출력 처리 | 평문으로 삽입, 출력 안의 `!` 는 **다시 실행하지 않음** |
| 실행 셸 | `shell` 필드로 지정 (`bash` 기본, Git Bash 없는 Windows 는 `powershell`) |
| 실행 위치 | 세션 셸의 현재 작업 디렉터리 |
| 끄기 | 설정에서 `"disableSkillShellExecution": true` |

> 클로드가 직접 Bash 도구를 호출하는 것과의 차이
> - 도구 호출을 왕복할 필요 없이 **첫 응답부터 실제 데이터에 근거** 해서 작업한다.
> - 공식 문서 : 열린 파일로 추측하는 대신 *"grounded in your actual working tree"*

#### 사용자 입력부터 SKILL.md 실행까지

![SKILL.md 실행 과정](images/04_skill_execution_flow.svg)

- 렌더링된 스킬 내용은 **하나의 메시지** 로 대화에 들어가 이후 턴에도 남는다.
  - 클로드 코드는 이후 턴에 스킬 파일을 **다시 읽지 않는다.**
  - 따라서 작업 내내 지켜야 할 내용은 일회성 단계가 아닌 **상시 지침** 으로 작성한다.


---------------------------

## 실습: 깃허브 스킬 5종 만들기

- 이슈생성, 커밋, PR 생성, PR 리뷰, 리뷰 반영 까지 이어지는 개발 사이클을 클로드 코드 스킬로 구성하기

> 기능 설명
> - 이슈(issue) : 수정할 버그나 추가할 기능을 작업 항목으로 기록
> - 커밋(commit) : 코드 변경을 작은 단위로 저장한 기록
> - PR(pull request) : 내가 만든 변경을 원본에 합치기 전에 설명하고 검토를 요청하는 과정
> - 리뷰(review) : 변경을 다른 사람이 확인하고 의견을 남기는 과정
> - 리뷰 반영 : 받은 의견에 맞춰 코드를 다시 수정하고 필요한 기록을 추가하는 단계

### 01 실습 준비

- `gh` 설치하기
```sh
# 윈도우
winget install --id GitHub.cli

# MacOS
brew install gh
```

- 설치 확인
```sh
gh --version
gh auth login
gh auth status
```