---
marp: true
theme: dark-plus-code
paginate: true
header: 'Claude Code 보안 · 데이터 사용 · ZDR'
style: |
  /* 표가 많은 문서라 표 글자 크기를 조금 줄임 */
  table { font-size: 21px; }
  th { background-color: #cbdbe7; color: #0f0f0d; }
  /* lead 페이지는 어두운 배경이므로 제목/본문을 밝게 */
  section.lead h1 { color: #ffffff; }
  section.lead h2 { color: #0f0f0d; }
  section.lead p  { color: #e0e0e0; }
---

<!--
-- build (이 파일이 있는 폴더에서 실행)
marp claude_security_slides.md --theme-set ../../dark-plus-code.css          # HTML
marp claude_security_slides.md --theme-set ../../dark-plus-code.css --pdf    # PDF
-->

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _header: '' -->

# Claude Code 보안 가이드

## 보안(Security) · 데이터 사용(Data usage) · 제로 데이터 보존(ZDR)

원문: code.claude.com/docs — security / data-usage / zero-data-retention (한글 번역·정리)

---

## 목차

<div class="cols">
<div>

**Part 1. 보안 (Security)**
- 보안 접근 방식과 권한 아키텍처
- 내장 보호 장치
- 프롬프트 인젝션 방어
- MCP · IDE · 클라우드 실행 보안
- 보안 모범 사례와 취약점 보고

</div>
<div>

**Part 2. 데이터 사용 (Data usage)**
- 학습 정책 · 피드백 · 데이터 보존
- 데이터 흐름과 암호화
- 텔레메트리와 제공자별 기본 동작

**Part 3. 제로 데이터 보존 (ZDR)**
- 적용 범위 · 미적용 대상
- ZDR에서 비활성화되는 기능
- 모델 가용성 · 신청 방법

</div>
</div>

---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _header: '' -->

# Part 1
## 보안 (Security)

Claude Code의 보안 장치와 안전한 사용을 위한 모범 사례

---

## 보안 기반 (Security foundation)

- 코드의 보안은 **최우선 과제**
- Claude Code는 Anthropic의 포괄적인 보안 프로그램에 따라 **보안을 핵심으로 설계·개발**됨
- 보안 관련 자료는 **Anthropic Trust Center** (trust.anthropic.com) 에서 확인
  - SOC 2 Type 2 보고서
  - ISO 27001 인증서 등

<div class="callout info">
<div class="callout-title">INFO</div>
보안 인증·컴플라이언스 문서가 필요하다면 Trust Center가 1차 출처입니다.
</div>

---

## 권한 기반 아키텍처 (Permission-based architecture)

세션의 **권한 모드(permission mode)** 가 Claude가 *묻지 않고* 수행할 수 있는 작업을 결정
→ 대화형 터미널·VS Code 세션의 기본 시작 모드는 **Auto 모드**

| 모드 | 동작 |
| - | - |
| **Auto 모드** | 별도의 **분류기(classifier) 모델**이 사용자 대신 작업을 검토하고, 안전하지 않다고 판단되는 작업을 차단. 사용자가 명시한 ask / deny 규칙은 그대로 적용되며, 조직이 Auto 모드를 끌 수도 있음 |
| **Manual 모드** | **읽기 전용 권한**으로 시작. 파일 편집·테스트 실행·명령 실행 시 먼저 질문하고, 사용자는 *1회 승인* 또는 *이후 계속 허용*을 선택. `ls`, `cat`, `git status` 같은 내장 읽기 전용 명령은 묻지 않고 실행 |

- 권한은 **사용자와 조직이 직접 구성** → 상세 내용은 *Permissions* 문서 참고

---

## 내장 보호 장치 (Built-in protections) ①

에이전트 시스템의 위험을 줄이기 위한 장치들

- **샌드박스 Bash 도구**
  - Bash 명령을 **파일시스템·네트워크 격리** 환경에서 실행, `/sandbox` 로 설정
- **작업 디렉터리 경계 (Working directory boundary)**
  - Manual 모드에서 시작 폴더(및 하위 폴더) **밖**을 파일 도구로 읽고 쓰기 전에 질문
  - 자동 메모리 파일 등 Claude Code 자체 파일은 묻지 않고 읽고 씀
  - 경계는 *권한 프롬프트*일 뿐 → 승인한 Bash 명령은 사용자 계정이 쓸 수 있는 **어디든** 쓸 수 있음
  - 프롬프트 없이 읽을 폴더 → **추가 디렉터리(additional directory)** 로 등록
  - OS 수준에서 Bash를 제한하려면 → **샌드박싱** 활성화

---

## 내장 보호 장치 (Built-in protections) ②

- **프롬프트 피로 완화 (Prompt fatigue mitigation)**
  - 자주 쓰는 안전한 명령을 **사용자별 / 코드베이스별 / 조직별**로 허용 목록(allowlist)에 등록
- **Accept Edits 모드**
  - 작업 디렉터리 내 경로에 대해 파일 편집과 고정된 파일시스템 명령을 자동 승인

```bash
# Accept Edits 모드에서 자동 승인되는 명령 예
mkdir  touch  rm  mv  cp  sed
```

  - 그 외 읽기 전용이 아닌 Bash 명령, 범위 밖 경로는 여전히 질문

<div class="callout warning">
<div class="callout-title">사용자 책임 (User responsibility)</div>
제안된 코드와 명령을 승인하기 전에 안전한지 검토할 책임은 사용자에게 있습니다.
</div>

---

## 프롬프트 인젝션 방어 — 핵심 보호

> **프롬프트 인젝션**: 공격자가 악의적인 텍스트를 삽입해 AI 어시스턴트의 지시를 덮어쓰거나 조작하려는 기법

- **권한 시스템**: Manual 모드에서 민감한 작업은 명시적 승인 필요
- **네트워크 명령 승인**: Manual 모드에서 `curl`, `wget` 등은 기본적으로 질문
  - 1회 승인하거나 허용 규칙 추가 / 아예 막으려면 `permissions.deny` 에 추가

```json
{
  "permissions": {
    "allow": ["Bash(curl *)"],
    "deny":  ["Bash(wget *)"]
  }
}
```

- deny 규칙은 **작성된 명령 텍스트** 기준으로 매칭됨
  → 명령 텍스트와 무관한 네트워크 통제가 필요하면 **샌드박스 네트워크 격리** 사용

---

## 프롬프트 인젝션 방어 — 개인정보 보호 장치

데이터 보호를 위한 안전 장치

- 민감한 정보에 대한 **보존 기간 제한** (Privacy Center 참고)
- 사용자 세션 데이터에 대한 **접근 제한**
- **학습 데이터 사용 여부에 대한 사용자 통제**
  - 소비자 사용자는 언제든 개인정보 설정(claude.ai/settings/privacy) 변경 가능

| 사용자 유형 | 적용 약관 |
| - | - |
| Team, Enterprise, API | 상업용 서비스 약관 (Commercial Terms) |
| Free, Pro, Max, Ultra | 소비자 약관 (Consumer Terms) |

+ 공통: 개인정보 처리방침 (Privacy Policy)

---

## 추가 보호 장치 (Additional safeguards) ①

- **네트워크 요청 승인**
  - Manual 모드에서 네트워크 요청을 하는 대부분의 도구는 기본적으로 승인 필요
- **웹 페이지 요약**
  - 대부분의 WebFetch 요청은 **별도의 모델 호출**이 페이지를 읽음
  - Claude는 원본 페이지가 아닌 그 호출의 *답변*을 받음
  → 웹 페이지에 숨겨진 악성 지시가 Claude에게 그대로 전달될 위험을 줄임

---

## 추가 보호 장치 (Additional safeguards) ②

**신뢰 검증 (Trust verification)**
- 대화형 세션에서 신뢰하지 않은 폴더로 시작하면 **워크스페이스 신뢰 대화상자** 표시
- 프로젝트의 `.mcp.json` 서버는 별도의 승인 프롬프트 존재
- `-p` 세션은 두 프롬프트 모두 **표시하지 않음**
- **홈 디렉터리**에서 바로 시작하면
  - 신뢰 수락이 현재 세션에만 유지되고 디스크에 저장되지 않음
  - 매 실행마다 다시 표시 (영구화 설정 없음)
  - → 프로젝트 하위 디렉터리에서 시작하면 디렉터리별로 저장됨

---

## 추가 보호 장치 (Additional safeguards) ③

- **분석할 수 없는 명령에 대한 질문**
  - Manual 모드에서 완전히 분석할 수 없는 Bash 명령은 실행 전 질문
  - `Bash(git *)` 처럼 명령 일부에 대한 허용 규칙으로는 이 프롬프트를 건너뛸 수 없음
  - 단, *auto-allow 모드*의 **샌드박스 명령**은 질문 없이 실행 가능
- **Fail-closed 매칭**
  - Manual 모드에서 규칙에 매칭되지 않는 명령은 기본적으로 승인 필요

---

## 추가 보호 장치 (Additional safeguards) ④

**안전한 자격 증명 저장 (Secure credential storage)**

API 키와 토큰은 OS별로 다음 위치에 저장됨

| OS | API 키·토큰 저장 위치 |
| - | - |
| macOS | 키체인(Keychain) — 사용 가능한 경우 |
| Linux | 권한 `0600` 파일 |
| Windows | 사용자 프로필 디렉터리의 접근 제어를 상속하는 파일 |

---

## Windows WebDAV 보안 위험

<div class="callout warning">
<div class="callout-title">Windows WebDAV 보안 위험</div>
Windows에서 WebDAV를 활성화하거나 WebDAV 하위 디렉터리를 포함할 수 있는 <code>\\*</code> 같은 경로에 접근을 허용하지 마세요. Microsoft는 보안 위험으로 WebDAV를 폐기(deprecated)했으며, 활성화 시 Claude Code가 원격 호스트로 네트워크 요청을 보내 <b>권한 시스템을 우회</b>할 수 있습니다.
</div>

- WebDAV 기능(WebClient 서비스)은 **활성화하지 않기**
- `\\*` 형태의 네트워크 경로를 Claude Code가 접근하지 않도록 하기
- 이 경로로 발생하는 네트워크 요청은 권한 프롬프트를 거치지 않을 수 있음

---

## 신뢰할 수 없는 콘텐츠 다루기

**모범 사례**
1. 승인 전에 제안된 명령을 검토
2. 신뢰할 수 없는 콘텐츠를 Claude에 직접 파이프(pipe)하지 않기
3. 중요한 파일에 대한 변경 사항을 검증
4. 스크립트 실행·도구 호출은 **가상 머신(VM)** 에서 — 특히 외부 웹 서비스와 상호작용할 때
5. 의심스러운 동작은 `/feedback` 으로 신고

> 이러한 보호 장치가 위험을 크게 줄이지만, **어떤 시스템도 모든 공격에 완전히 면역일 수는 없음**

---

## MCP 보안 · IDE 보안

**MCP (Model Context Protocol) 보안**
- 프로젝트 범위 서버는 `.mcp.json` 에 정의 → 소스 관리에 포함 가능
- 다른 범위의 서버, claude.ai 커넥터, 플러그인이 추가하는 서버도 있음
  → `.mcp.json` 만 검토해서는 세션이 로드할 **모든 서버를 알 수 없음**
- 조직 차원 제한 → **Managed MCP 구성**
- 직접 작성한 MCP 서버나 **신뢰하는 제공자**의 서버 사용 권장
- Anthropic은 Directory 등재 전 커넥터를 기준에 따라 검토하지만,
  **MCP 서버를 보안 감사하거나 관리하지는 않음**

**IDE 보안**
- IDE에서 실행 시 → *내장 IDE MCP 서버(built-in IDE MCP server)* 문서 참고

---

## 클라우드 실행 보안 (Cloud execution security) ①

- 기본적으로 셸 명령·파일 편집은 **격리된 Anthropic 관리 VM**에서 실행
- **셀프 호스팅 환경**으로 라우팅된 세션은 자체 인프라에서 실행
  → 격리·네트워크 송신·git 자격 증명은 **배포 측 책임**

**Anthropic 호스팅 환경의 통제 장치**

| 항목 | 내용 |
| - | - |
| 네트워크 접근 통제 | VM 네트워크는 기본 제한, 비활성화 또는 특정 도메인만 허용하도록 구성 가능 |
| 자격 증명 보호 | GitHub 자격 증명은 서버에 **암호화 저장**, VM에 들어가지 않음. VM은 세션 한정 단기 자격 증명만 보유 |

---

## 클라우드 실행 보안 (Cloud execution security) ②

| 항목 | 내용 |
| - | - |
| GitHub 프록시 | GitHub 트래픽은 Anthropic 프록시를 거치며, 프록시가 서버 측에서 자격 증명을 첨부 |
| 푸시 제한 | 프록시가 브랜치 삭제 및 브랜치 외(태그 등) 푸시를 거부. 저장소의 브랜치 보호 규칙 적용 (연결된 접근 권한이 우회 가능하면 막지 못함) |
| 감사 로깅 | 모든 작업을 컴플라이언스·감사 목적으로 기록 |
| 자동 정리 | 비활성 상태가 일정 시간 지나면 VM 회수 |
| 삭제 | 언제든 세션 삭제 가능 |

---

## Remote Control 세션

클라우드 세션과 **동작 방식이 다름**

- 웹 인터페이스가 **로컬 머신**에서 실행 중인 Claude Code 프로세스에 연결
- 모든 코드 실행·파일 접근은 **로컬에 유지**
- 세션 트래픽은 TLS로 Anthropic API를 경유
- 연결 중에는 기기 간 대화 동기화를 위해 **세션 기록(transcript)이 Anthropic 서버에 저장**
- 클라우드 VM이나 샌드박싱은 **사용하지 않음**
- 여러 개의 **단기·좁은 범위 자격 증명** 사용
  - 각각 특정 목적에 한정, 개별적으로 만료
  - 하나가 탈취되어도 **피해 범위(blast radius)를 제한**

---

## 보안 모범 사례 (Security best practices)

<div class="cols">
<div>

**민감한 코드 작업 시**
- 승인 전 모든 변경 사항 검토
- 민감한 저장소엔 **프로젝트별 권한 설정** 사용
- 추가 격리: Claude Code 프로세스 전체를 **샌드박스 런타임** 또는 **dev container** 안에서 실행
- `/permissions` 로 권한 설정 정기 감사

</div>
<div>

**팀 보안**
- **관리형 설정(managed settings)** 으로 조직 표준 강제
- 승인된 권한 구성을 **버전 관리로 공유**
- 팀원 보안 교육
- **OpenTelemetry 메트릭**으로 사용량 모니터링
- `ConfigChange` 훅으로 세션 중 설정 변경 감사·차단

</div>
</div>

---

## 취약점 보고 · 관련 자료

<div class="cols-4060">
<div>

**취약점 발견 시**
1. 공개적으로 공개하지 않기
2. **HackerOne 프로그램**으로 보고
3. 상세한 재현 절차 포함
4. 공개 전 조치할 시간 제공

</div>
<div>

**관련 자료**
- **Security guidance 플러그인**: 세션 중 Claude가 자신의 코드 변경 취약점을 검토·수정
- `/security-review`: 현재 브랜치 변경 사항에 대한 온디맨드 보안 검사
- **Sandbox environments**: 위협 모델에 맞는 격리 방식 비교
- **Sandboxing / Permissions / Monitoring usage / Dev containers**
- **Anthropic Trust Center**: 인증·컴플라이언스
- **CISO's guide to agentic AI**

</div>
</div>

---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _header: '' -->

# Part 2
## 데이터 사용 (Data usage)

Anthropic의 Claude 데이터 사용 정책

---

## 데이터 학습 정책 (Data training policy)

| 구분 | 정책 |
| - | - |
| **소비자**<br>(Free, Pro, Max, Ultra) | 데이터를 향후 모델 개선에 사용할지 **사용자가 선택**. 설정이 켜져 있으면 해당 계정 데이터(Claude Code 사용 포함)로 새 모델을 학습 |
| **상업용**<br>(Team, Enterprise, API, 3rd-party 플랫폼, Claude Gov) | 기존 정책 유지 — 상업 약관하에 Claude Code로 전송된 **코드·프롬프트로 생성 모델을 학습하지 않음**. 단, 고객이 모델 개선용 데이터 제공을 선택한 경우 예외 |

**개발 파트너 프로그램 (Development Partner Program)**
- 명시적으로 옵트인하면 제공된 자료를 모델 학습에 사용할 수 있음
- **조직 관리자**가 조직 단위로 옵트인 가능
- Anthropic **1st-party API에서만** 제공 (Amazon Bedrock, Google Cloud Agent Platform 제외)

---

## 피드백과 세션 품질 설문

**`/feedback` 명령**
- 보낸 피드백은 제품·서비스 개선에 사용될 수 있음
- `/feedback`, `/bug`, `/share` (동일 경로) 로 공유된 기록은 **5년 보존**

**세션 품질 설문 — "How is Claude doing this session?"**
- 응답(“Dismiss” 포함) 시 **평점만 기록**
- 대화 기록·입력·출력 등 세션 데이터는 수집·저장하지 않음
- 👍/👎 피드백이나 `/feedback` 과 달리 **단순 만족도 지표**

이후 별도의 선택적 2단계 질문이 나올 수 있음:
> "Can Anthropic look at your session transcript to help us improve Claude Code?"

---

## 세션 기록 공유 후속 질문 ①

| 선택 | 동작 |
| - | - |
| **Yes** | 대화 기록, 서브에이전트 기록, 원시 세션 로그 파일을 업로드. 알려진 API 키·토큰 패턴은 **마스킹**, 소스 코드·파일 내용 등은 **그대로** 업로드. 최대 **6개월** 보존 |
| **No** | 아무것도 보내지 않고 거절 |
| **Don't ask again** | 거절하고 이후 세션에서 이 질문을 표시하지 않음 |

<div class="callout tip">
<div class="callout-title">서드파티 제공자 · 게이트웨이</div>
Bedrock / Agent Platform / Foundry / Claude apps gateway 세션에서 Yes를 누르면 업로드 대신 <code>~/.claude/feedback-bundles/</code> 에 로컬 저장되며, 직접 전달하기 전까지 외부로 나가지 않습니다.
</div>

---

## 세션 기록 공유 후속 질문 ②

- **Yes를 선택하지 않으면 아무것도 업로드되지 않음**
- ZDR 조직, 제품 피드백이 정책상 비활성화된 조직, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 설정 시 → 이 질문이 **나타나지 않음**
- 설문 응답과 제출된 기록은 학습 설정에 영향을 주지 않으며 **AI 모델 학습에 사용 불가**

---

## 설문 끄기 · 빈도 조절

```bash
# 설문 비활성화
export CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY=1

# 아래 중 하나라도 설정되어 있어도 설문 비활성화
export DISABLE_TELEMETRY=1
export DO_NOT_TRACK=1
export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1

# 비필수 트래픽은 막되, 자체 OpenTelemetry 수집기로 평점만 받고 싶을 때
export CLAUDE_CODE_ENABLE_FEEDBACK_SURVEY_FOR_OTEL=1
```

- OTEL 옵트인 시 평점은 **설정된 수집기로만** 기록되고, 기록 공유 후속 질문 등 Anthropic행 트래픽은 계속 비활성화
- 끄는 대신 **빈도 조절**: 설정 파일의 `feedbackSurveyRate` 를 `0` ~ `1` 사이 확률로 지정

---

## 데이터 보존 (Data retention)

계정 유형과 설정에 따라 Claude Code 데이터 보존 기간이 달라짐

| 사용자 유형 | 조건 | 보존 기간 |
| - | - | - |
| 소비자 (Free, Pro, Max, Ultra) | 모델 개선 데이터 사용 **허용** | **5년** (모델 개발·안전성 개선) |
| 소비자 | 모델 개선 데이터 사용 **거부** | **30일** |
| 상업용 (Team, Enterprise, API) | 표준 | **30일** |
| 상업용 | **ZDR** (제로 데이터 보존) | 서버 측 미보존 |

- 소비자 개인정보 설정은 언제든 변경 가능 (claude.ai/settings/data-privacy-controls)
- ZDR은 **표준 Enterprise 플랜에 포함되지 않음** → 자격 확인 후 계정팀이 **조직 단위로 활성화**

---

## 로컬 캐싱 (Local caching)

- 세션 재개를 위해 기록을 `~/.claude/projects/` 에 **평문(plaintext)** 으로 기본 **30일** 저장
- 기간은 `cleanupPeriodDays` 로 조정

```json
{ "cleanupPeriodDays": 7 }
```

- Claude Desktop 또는 Cowork에서 시작·최근 재개한 세션은 기본적으로 이 제한에서 **제외**

<div class="callout warning">
<div class="callout-title">주의</div>
로컬 기록은 암호화되지 않은 평문입니다. 민감한 코드를 다룬다면 보존 기간을 줄이세요.
</div>

---

## 세션 삭제 (Delete sessions)

**클라우드 세션**
- 언제든 개별 삭제 가능 → 세션의 이벤트 데이터 **영구 삭제**

**내 컴퓨터에서 실행한 세션의 Anthropic 사본**
- claude.ai 계정으로 실행한 세션은 Anthropic에 사본 삭제를 요청할 수 있음
  1. claude.ai **Settings** 에서 **Delete sessions stored by Anthropic** 검색
  2. **Delete** 선택
- Remote Control 세션도 claude.ai/code 에서 함께 삭제될 수 있음
- 남아 있거나 보관(archived)된 세션은 클라우드 세션과 같은 방식으로 삭제

자세한 보존 정책은 **Privacy Center** (privacy.anthropic.com) 참고

---

## 데이터 접근 (Data access)

- 1st-party 사용자는 **로컬** / **원격(클라우드)** Claude Code 각각에 대해 어떤 데이터가 기록되는지 확인 가능
- **Remote Control** 세션은 모든 실행이 내 머신에서 이뤄지므로 **로컬 데이터 흐름**을 따름
  - 단, 연결 중에는 기기 간 동기화를 위해 세션 기록이 Anthropic 서버에도 저장
- 원격 Claude Code는 **세션을 시작한 저장소에만** 접근
  - 연결만 해두고 세션을 시작하지 않은 저장소에는 접근하지 않음

---

## 로컬 Claude Code — 데이터 흐름

- Claude Code는 **로컬에서 실행**되며, LLM과 상호작용하기 위해 네트워크로 데이터를 전송
- 전송 데이터: 모든 사용자 프롬프트와 모델 출력
  → **TLS 1.2+** 로 전송 중 암호화
- 대부분의 VPN, LLM 프록시와 호환
- 외부 연결 구조
  - 설치 / 업데이트 → 배포 서버
  - 사용자 요청 → Anthropic Console 인증, public-api (**필수**)
  - 메트릭·오류 보고 → Anthropic 및 서드파티 (**선택**)
  - `/feedback` → Google Cloud Storage, 선택적으로 GitHub 이슈
- API 보안 통제·로깅 절차는 **Anthropic Trust Center** 의 컴플라이언스 문서 참고

---

## 로컬 Claude Code — 저장 시 암호화

**저장 시 암호화 (Encryption at rest)** 는 모델 제공자에 따라 다름

| 제공자 | 저장 시 암호화 |
| - | - |
| Anthropic API | 인프라 수준 디스크 암호화 (AES-256). ZDR 활성화 시 서버 측 미보존 |
| Amazon Bedrock | AWS 관리형 키 AES-256. AWS KMS로 고객 관리형 키 사용 가능 |
| Google Cloud Agent Platform | Google 관리형 키. CMEK 사용 가능 |
| Microsoft Foundry | 배포의 호스팅 옵션에 따름 (Hosted on Anthropic → AES-256) |

---

## 클라우드 실행 — 데이터 흐름

Anthropic 호스팅 클라우드 세션 기준
(셀프 호스팅 환경은 사용자가 통제하는 인프라에서 실행)

| 항목 | 내용 |
| - | - |
| 코드·데이터 저장 | 저장소를 세션의 격리 VM에 **클론**. 나중에 돌아올 수 있도록 세션 기록을 저장하며, 계정 유형의 보존·사용 정책을 따름 |
| 자격 증명 | GitHub 자격 증명은 서버에 암호화 저장, **VM에 들어가지 않음**. 프록시가 서버 측에서 첨부 |
| 네트워크 트래픽 | VM의 외부 트래픽은 로깅·악용 방지를 위한 **보안 프록시** 경유 |
| 세션 데이터 | 프롬프트·코드 변경·출력은 **로컬 사용과 동일한 정책** 적용 |

---

## 텔레메트리 서비스 (Telemetry services)

운영 텔레메트리 2종 — 개별로 끄거나 `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 로 한 번에 끔

| 종류 / 끄기 | 내용 |
| - | - |
| **메트릭**<br>`DISABLE_TELEMETRY=1` | 지연 시간·안정성·사용 패턴. Anthropic 및 서드파티 로깅 인프라로 TLS 전송. **코드·프롬프트·파일 경로는 절대 포함 안 됨** |
| **오류 보고**<br>`DISABLE_ERROR_REPORTING=1` | Claude Code 내부 오류 메시지·스택 트레이스를 서드파티 오류 추적 서비스로 전송. 비밀정보·경로·이메일 등 개인정보 패턴은 **전송 전 마스킹** |

- 오류 보고는 다음을 **모두** 만족할 때만 켜짐
  - Pro / Max / Ultra 구독 로그인 · v2.1.198 이상 · Claude API 직접 연결 · ZDR/HIPAA 계약 없음
- `DISABLE_TELEMETRY` / `..._NONESSENTIAL_TRAFFIC` 는 **기능 플래그 평가도 끔** → Remote Control 사용 불가 가능

---

## `/feedback` 리포트의 데이터

- `/feedback` 실행 시 **코드를 포함한 대화 기록 사본**이 Anthropic으로 전송 (`/bug`, `/share` 동일)
- 제출 전 포함할 기록 범위 선택
  - 현재 세션만 (기본값)
  - 현재 세션 + 같은 프로젝트의 최근 24시간 / 7일 세션
- TLS로 전송, **Google Cloud Storage** 에 저장 (기본 저장 시 암호화)
- 선택적으로 공개 저장소에 **GitHub 이슈** 생성
- 끄기: `DISABLE_FEEDBACK_COMMAND=1`

<div class="callout tip">
<div class="callout-title">서드파티 제공자 사용 시</div>
Bedrock / Agent Platform 사용 또는 Anthropic 자격 증명이 없으면, 리포트를 Anthropic에 보내지 않고 <code>~/.claude/feedback-bundles/</code> 에 로컬 저장합니다(키·토큰 패턴 마스킹). 직접 파일을 보내기 전까지 외부로 나가지 않습니다.
</div>

---

## API 제공자별 기본 동작 ①

| 서비스 | Claude API | 서드파티 제공자 ※ |
| - | - | - |
| **메트릭** | 기본 **ON** | 기본 **OFF** |
| **오류 보고** | Pro/Max/Ultra + v2.1.198+ 이면 ON | 기본 **OFF** |
| **`/feedback` 리포트** | 기본 **ON** | 기본 **OFF** |
| **세션 품질 설문** | 기본 **ON** | 기본 **ON** |
| **WebFetch 도메인 검사** | 기본 **ON** | 기본 **ON** |

※ Google Cloud Agent Platform · Amazon Bedrock · Microsoft Foundry · Claude Platform on AWS
  (각각 `CLAUDE_CODE_USE_VERTEX` / `_BEDROCK` / `_FOUNDRY` / `_ANTHROPIC_AWS` = 1 로 사용)

---

## API 제공자별 기본 동작 ②

**끄는 방법**

```bash
DISABLE_TELEMETRY=1                       # 메트릭
DISABLE_ERROR_REPORTING=1                 # 오류 보고
DISABLE_FEEDBACK_COMMAND=1                # /feedback 리포트
CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY=1     # 세션 품질 설문
# WebFetch 검사 → settings 에 "skipWebFetchPreflight": true
```

- `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 는 WebFetch 검사와 공식 마켓플레이스 자동 설치에는 **영향 없음** (마켓플레이스는 `CLAUDE_CODE_DISABLE_OFFICIAL_MARKETPLACE_AUTOINSTALL`)
- **Claude apps gateway** 로그인 세션: 사용 분석·오류 보고·설문 평점이 비활성화 (재활성화 불가)
- `CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST` 설정 시 서드파티에서도 메트릭 기본 ON
- 모든 환경 변수는 `settings.json` 에 포함 가능

---

## WebFetch 도메인 안전성 검사

- URL을 가져오기 전, 요청한 **호스트명만** `api.anthropic.com` 으로 보내 Anthropic 차단 목록과 대조
  - 전체 URL·경로·페이지 내용은 보내지 않음
- 통과한 호스트명은 **5분간 캐시**, 차단·실패한 호스트명은 다음 요청 때 재검사
- 모델 제공자와 무관하게 실행, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 영향 없음
- 네트워크에서 `api.anthropic.com` 이 차단되면 WebFetch 실패
  → 도메인 허용 또는 아래 설정

```json
{
  "skipWebFetchPreflight": true,
  "permissions": { "allow": ["WebFetch(domain:docs.example.com)"] }
}
```

- 검사를 끄면 차단 목록 확인 없이 모든 URL 접근 → **WebFetch 권한 규칙**으로 도메인 제한 병행 권장

---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _header: '' -->

# Part 3
## 제로 데이터 보존 (ZDR)

Zero Data Retention for Claude Code on Claude for Enterprise

---

## ZDR 개요

- **Claude for Enterprise**의 자격 요건을 갖춘 계정에 제공
- ZDR 활성화 시 Claude Code 세션의 프롬프트와 모델 응답은 **실시간 처리**되고, 응답 반환 후 **Anthropic이 저장하지 않음**
  - 단, 법률 준수나 악용 방지에 필요한 경우 예외

<div class="callout warning">
<div class="callout-title">NOTE</div>
ZDR은 표준 Claude for Enterprise 플랜에 포함되지 않으며 관리자 설정에서 켤 수 없습니다. Anthropic의 별도 활성화가 필요하므로 영업팀 또는 계정팀에 자격을 문의하세요.
</div>

- **HIPAA**를 활성화한 Enterprise 조직은 통합 HIPAA 구성을 적용하면 ZDR 없이도 로컬 세션(CLI, Desktop Code 탭)을 **BAA** 범위로 포함 가능
  - HIPAA 구성이 없는 조직은 Claude Code의 BAA 적용에 여전히 ZDR 필요

---

## ZDR과 함께 제공되는 관리 기능

ZDR on Claude for Enterprise 는 **제로 데이터 보존**으로 Claude Code를 쓰면서
다음 관리 기능도 함께 사용할 수 있게 해 줌

- 사용자별 비용 통제
- 분석(Analytics) 대시보드
- 서버 관리형 설정 (Server-managed settings)
- 감사 로그 (Audit logs)

<div class="callout info">
<div class="callout-title">INFO</div>
종량제(pay-as-you-go) API 키로 ZDR을 쓰고 있다면 ZDR을 유지한 채 Claude for Enterprise로 옮겨 이 기능들을 쓸 수 있습니다.
</div>

---

## ZDR 적용 범위 (ZDR scope)
- ZDR은 **Anthropic 직접 플랫폼**에만 적용
  - Bedrock / Agent Platform / Foundry 는 각 플랫폼의 보존 정책을 따름
- **Claude for Enterprise의 Claude Code 추론(inference)** 을 대상으로 함

<div class="callout warning">
<div class="callout-title">WARNING</div>
ZDR은 <b>조직 단위</b>로 활성화됩니다. 같은 계정 아래 새 조직을 만들어도 자동 적용되지 않으므로, 새 조직마다 계정팀에 별도 활성화를 요청해야 합니다.
</div>

---

## ZDR 조직으로 트래픽 라우팅

- ZDR은 **ZDR이 활성화된 조직으로 인증한 요청**에만 적용
- 개인 계정 또는 다른 조직의 API 키로 로그인한 세션은 **적용 대상 아님**
- 개발자의 claude.ai 로그인이 ZDR 조직에 속하도록 강제하려면 관리형 설정 배포

```json
{
  "forceLoginMethod": "claudeai",
  "forceLoginOrgUUID": "<ZDR-조직-UUID>"
}
```

- Claude Console 로그인에 이 키가 어떻게 적용되는지는 *Restrict login to your organization* 문서 참고

---

## ZDR이 적용되는 것 (What ZDR covers)

- Claude for Enterprise에서 Claude Code를 통해 이뤄지는 **모델 추론 호출**
- 터미널에서 Claude Code를 사용할 때 보내는 프롬프트와 Claude가 생성한 응답 → Anthropic이 보존하지 않음
- ZDR 조직에서 사용 가능한 **모든 모델**에 적용 (일부 모델은 기본적으로 데이터 보존 필요 → 뒤에서 설명)

---

## ZDR이 적용되지 않는 것 ①

ZDR 조직이라도 아래는 별도 명시가 없는 한 **표준 데이터 보존 정책**을 따름

| 기능 | 내용 |
| - | - |
| claude.ai 채팅 | Enterprise 웹 인터페이스의 채팅 대화는 미적용 |
| Cowork | Cowork 세션은 미적용 |
| Artifacts | 채팅·Cowork의 아티팩트(Claude Docs, Sheets 포함)는 미적용, 조직이 보존 기간을 정하지 않으면 삭제 전까지 보관. ZDR Claude Code에서는 사용 불가 |
| Claude in Chrome | 브라우저 확장 미적용. ZDR Claude Code에선 사용 불가, Claude Code 밖에서는 조직이 허용하면 사용 가능 |

---

## ZDR이 적용되지 않는 것 ②

| 기능 | 내용 |
| - | - |
| Claude Code Analytics | 프롬프트·응답은 저장하지 않지만 계정 이메일·사용 통계 등 생산성 메타데이터 수집. ZDR 조직은 기여도 지표 없이 사용량 지표만 표시 |
| 사용자·좌석 관리 | 계정 이메일, 좌석 할당 등 관리 데이터는 표준 정책으로 보존 |
| 서드파티 통합 | 서드파티 도구·MCP 서버·외부 통합이 처리한 데이터는 미적용 → 각 서비스 정책 별도 검토 |

---

## ZDR에서 비활성화되는 기능

프롬프트·응답 저장이 필요한 기능은 **백엔드 수준에서 자동 비활성화**

| 기능 | 이유 |
| - | - |
| 클라우드 세션 (Desktop 앱에서 시작한 것 포함) | 대화 기록 등 세션 데이터를 서버에 저장해야 함 |
| Chat · Cowork 통합 경험 | 클라우드 세션 필요 |
| Claude Tag | 채널 메모리와 세션 기록 보존 |
| Claude Code의 Artifacts (Docs, Sheets 포함) | Anthropic 인프라에 콘텐츠 저장 필요 |
| 피드백 제출 (`/feedback`, `/bug`, `/share`) | 대화 데이터를 Anthropic에 전송 |
| Remote Control | 기기 간 동기화를 위해 세션 기록을 서버에 저장 |

- 클라이언트 표시와 무관하게 **백엔드에서 차단** → 사용 시 조직 정책상 허용되지 않는다는 오류 반환
- 향후 프롬프트·응답 저장이 필요한 기능도 비활성화될 수 있음

---

## ZDR에서의 모델 가용성

- **Claude Fable 5.2 / 5.1 / 5** 는 기본적으로 데이터 보존이 필요한 **Covered Models**
  - 사용 가능 여부는 Claude Code가 아닌 *Covered Models 정책*이 결정
  - 사용 불가 시 `/model` 선택기에서 숨겨지거나 비활성 표시, 서버가 요청 거부
- **Claude Opus 5.6** (대부분 플랜의 기본 모델)도 Covered Model
  - Anthropic이 내부 사용 자격을 확인하고 약관에 동의한 경우에만 ZDR로 사용 가능
- 그 외 모델은 ZDR에서 계속 사용 가능
- 자격 확인 → Anthropic 계정팀 또는 *Model-specific data retention requirements* 문서

---

## ZDR에서 사용 가능한 모델로 전환

아래 메시지가 보이면 ZDR에서 사용 가능한 모델로 전환:

```bash
# "In order to access this model, your organization or workspace
#  must have data retention enabled."
/model claude-opus-5-5
```

- 메시지가 계속되면 모델을 *설정한 위치*에서 변경
  (설정 파일, 환경 변수, 관리형 설정 등)
- 조직 전체의 Opus 버전을 정하려면 → *Control the model users run on* 문서 참고

---

## 정책 위반 시 보존 · ZDR 신청

**정책 위반에 대한 데이터 보존**
- ZDR이 켜져 있어도 **법률상 요구**되거나 **사용 정책(Usage Policy) 위반** 대응을 위해 데이터를 보존할 수 있음
- 정책 위반으로 플래그된 세션은 관련 입력·출력을 **최대 2년** 보존 가능

**ZDR 신청 방법**
1. 영업팀(contact sales) 또는 Anthropic 계정팀에 문의
2. 계정팀이 내부적으로 요청 제출
3. Anthropic이 자격 확인 후 조직에 ZDR 활성화 — **모든 활성화 작업은 감사 로그에 기록**

- 종량제(pay-as-you-go) API 키로 ZDR을 쓰는 중이라면, ZDR을 유지하면서 **Claude for Enterprise로 전환**해 관리 기능 사용 가능

---

## 요약

<div class="cols">
<div>

**보안**
- 권한 모드(Auto / Manual)가 1차 방어선
- 샌드박스·작업 디렉터리 경계·fail-closed 매칭
- 프롬프트 인젝션: 승인 + 격리 + 검토
- MCP 서버는 신뢰할 수 있는 것만
- 최종 검토 책임은 **사용자**

</div>
<div>

**데이터**
- 상업용: 학습에 사용 안 함, 30일 보존
- 소비자: 선택에 따라 5년 / 30일
- 로컬 기록은 `~/.claude/projects/` 에 평문 30일
- 텔레메트리는 환경 변수로 개별 제어

**ZDR**
- Enterprise 조직 단위 별도 활성화
- 저장이 필요한 기능은 자동 비활성화
- 정책 위반 시 최대 2년 보존 예외

</div>
</div>
