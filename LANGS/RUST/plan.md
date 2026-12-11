# Rust 프로그래밍 학습 자료 개발 계획

> - 이 문서는 **계획서**입니다. 실제 강의 노트와 코드는 이 계획에 따라 별도로 작성합니다.
> - **강의 노트** 는 **marp 슬라이드** 로 작성한다.
  > - `dark-plus-codes.css` 스타일 파일 적용

---

## 1. 개요

| 항목 | 내용 |
|---|---|
| 과정명 | Rust 프로그래밍 기초부터 실전까지 |
| 대상 | 대학생 (S/W 전공 + 비전공). 다른 언어(Python 등)로 기초 프로그래밍 경험이 있음 |
| 선수 지식 | 변수, 조건문, 반복문, 함수 정도의 기본 프로그래밍 개념 |
| 총 분량 | 14개 모듈, 모듈당 2~3시간 (총 약 30~40시간) |
| 최종 목표 | Rust의 소유권 모델을 이해하고, CLI 도구와 간단한 Web API를 직접 만들 수 있다 |

### 학습 목표

1. Rust 개발 환경을 설치하고 Cargo로 프로젝트를 생성·빌드·테스트할 수 있다.
2. 소유권(ownership), 빌림(borrowing), lifetime 개념을 설명하고 컴파일 에러를 스스로 해결할 수 있다.
3. struct, enum, trait, generic을 사용해 타입 중심으로 프로그램을 설계할 수 있다.
4. `Result` / `Option` 기반의 에러 처리를 할 수 있다.
5. 외부 crate를 활용해 CLI 도구와 Web API를 구현할 수 있다.

---

## 2. 전체 폴더 구조

```
rust_course/
├── README.md                     # 과정 소개, 진행 방법, 모듈 목록
├── 00_setup/                     # 실행 환경 설정
├── 01_hello_cargo/               # 실행 방법과 Cargo
├── 02_basic_syntax/              # 변수, 타입, 함수, 제어문
├── 03_ownership/                 # 소유권
├── 04_borrowing_slices/          # 참조, 빌림, 슬라이스
├── 05_struct_method/             # 구조체와 메서드
├── 06_enum_pattern/              # 열거형과 패턴 매칭
├── 07_collections/               # Vec, String, HashMap
├── 08_error_handling/            # 에러 처리
├── 09_module_crate/              # 모듈, 패키지, crate
├── 10_generic_trait/             # 제네릭과 트레이트
├── 11_lifetime/                  # 라이프타임
├── 12_closure_iterator/          # 클로저와 이터레이터
├── 13_smart_pointer_concurrency/ # 스마트 포인터와 동시성
└── 14_final_project/             # 종합 실습 프로젝트
```

### 모듈 폴더의 공통 구조

```
NN_topic_name/
├── README.md                # 모듈 개요: 학습 목표, 소요 시간, 진행 순서
├── lecture_note.md          # 강의 노트 (개념 설명 + 예제 코드 + 퀴즈)
├── examples/                # 강의 중 시연하는 예제 (cargo 프로젝트)
│   └── src/bin/ex01_xxx.rs  # 예제별로 bin 파일 분리 → cargo run --bin ex01_xxx
└── practice/
    ├── README.md            # 실습 문제 설명 (문제, 요구사항, 힌트, 채점 기준)
    ├── template/            # 교육생 배포용 (cargo 프로젝트)
    │   ├── Cargo.toml
    │   ├── src/lib.rs       # 함수 시그니처 + todo!() 로 비워 둔 본문
    │   └── tests/           # 정답 검증용 테스트 (교육생에게도 제공)
    └── solution/            # 모범 예시 (강사용, 실습 후 공개)
        ├── Cargo.toml
        ├── src/lib.rs       # 완성된 코드 + 설명 주석
        └── tests/           # template 과 동일한 테스트
```

### 실습 자료 작성 원칙

- **template**: 함수 시그니처, 타입 정의, 주석으로 된 요구사항만 두고 본문은 `todo!()`로 둔다. `cargo build`는 통과하고 `cargo test`는 실패하는 상태로 배포한다.
- **tests**: `cargo test`로 교육생이 스스로 결과를 확인한다. template과 solution의 테스트는 동일하다.
- **solution**: 관용적인(idiomatic) Rust 코드로 작성하고, 왜 그렇게 작성했는지 주석으로 설명한다. 대안 풀이가 의미 있으면 `alt_` 접두사 함수로 함께 둔다.
- **난이도 표시**: 실습 문제마다 ★(기본) / ★★(응용) / ★★★(도전)을 표시한다.
- **컴파일 에러 실습**: 일부 모듈은 일부러 컴파일되지 않는 코드를 주고 고치게 하는 `fix_me` 문제를 포함한다.

---

## 3. 모듈별 세부 계획

### 00_setup — 실행 환경 설정 (1.5시간)

**학습 목표**: OS별로 Rust 툴체인과 편집기 환경을 설치하고 동작을 확인한다.

**강의 노트 목차**
1. Rust 소개: 특징(성능, 메모리 안전성, 동시성), 사용 사례
2. rustup 설치 (Windows / macOS / Linux)
   - Windows: MSVC Build Tools 필요 여부
3. 툴체인 구성 요소: `rustc`, `cargo`, `rustup`, `rustfmt`, `clippy`
4. 편집기 설정: VS Code + rust-analyzer, 디버거(CodeLLDB)
5. 버전 확인과 업데이트: `rustc --version`, `rustup update`
6. 문서 보기: `rustup doc`, docs.rs
7. 문제 해결(FAQ): PATH 문제, 프록시·방화벽 환경, 회사/학교 PC 권한 문제

**실습**
| 번호 | 내용 | 난이도 | 산출물 |
|---|---|---|---|
| P00-1 | 설치 확인 체크리스트 수행 후 버전 정보 캡처 | ★ | 체크리스트 |
| P00-2 | VS Code에서 rust-analyzer 동작 확인 (자동완성, 타입 힌트) | ★ | 스크린샷 |

- template: `setup_checklist.md` (빈 체크리스트)
- solution: 정상 설치 시 출력 예시

---

### 01_hello_cargo — 실행 방법과 Cargo (2시간)

**학습 목표**: rustc와 Cargo로 프로그램을 빌드·실행·테스트하고 프로젝트 구조를 이해한다.

**강의 노트 목차**
1. `rustc`로 단일 파일 컴파일하기
2. `cargo new` / `cargo init`, 프로젝트 구조(`Cargo.toml`, `src/main.rs`)
3. `cargo build`, `cargo run`, `cargo check`, `--release`
4. `cargo test` 맛보기, `cargo fmt`, `cargo clippy`
5. 외부 crate 추가: `cargo add`, crates.io, `Cargo.lock`
6. `println!` 매크로와 포맷 문자열 (`{}`, `{:?}`, `{:#?}`)
7. 컴파일 에러 메시지 읽는 법

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P01-1 | 자기소개를 출력하는 프로그램 | ★ |
| P01-2 | `rand` crate를 추가해 주사위 굴리기 | ★ |
| P01-3 | clippy 경고가 있는 코드를 받아 경고 없이 수정 | ★★ |

---

### 02_basic_syntax — 기본 문법 (3시간)

**학습 목표**: 변수, 기본 타입, 함수, 제어문을 사용해 간단한 프로그램을 작성한다.

**강의 노트 목차**
1. 변수와 불변성: `let`, `mut`, `const`, shadowing
2. 스칼라 타입: 정수(오버플로 동작), 실수, bool, char
3. 복합 타입: tuple, array
4. 타입 추론과 명시적 타입 지정, `as` 변환
5. 함수: 매개변수, 반환값, 문장(statement)과 식(expression)
6. 제어문: `if` 식, `loop`(값 반환, label), `while`, `for` + range
7. 주석과 문서 주석(`///`)
8. 표준 입력 받기 (`std::io::stdin`)

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P02-1 | 섭씨↔화씨 변환 함수 | ★ |
| P02-2 | n번째 피보나치 수 (반복 / 재귀) | ★ |
| P02-3 | FizzBuzz | ★ |
| P02-4 | 숫자 맞추기 게임 (입력, 반복, 비교) | ★★ |
| P02-5 | 소수 판별 및 범위 내 소수 목록 | ★★ |

---

### 03_ownership — 소유권 (3시간)

**학습 목표**: 소유권 규칙과 move / copy / clone의 차이를 설명하고, 관련 컴파일 에러를 해결한다.

**강의 노트 목차**
1. 메모리 관리 방식 비교: GC(Python, Java) vs 수동(C) vs 소유권(Rust)
2. stack과 heap
3. 소유권 3원칙
4. `String` vs 문자열 리터럴(`&str`)
5. move, `Copy` 트레이트, `clone()`
6. 함수 호출과 소유권 이동, 반환을 통한 소유권 돌려받기
7. `drop`과 scope
8. 그림으로 보는 소유권 (메모리 다이어그램)

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P03-1 | `fix_me`: move 이후 사용 에러 5개 고치기 | ★ |
| P03-2 | 코드의 각 줄에서 값의 소유자가 누구인지 주석으로 적기 | ★★ |
| P03-3 | 소유권을 받아 가공해 돌려주는 문자열 처리 함수 | ★★ |

---

### 04_borrowing_slices — 참조, 빌림, 슬라이스 (2.5시간)

**학습 목표**: 불변/가변 참조 규칙을 이해하고 슬라이스로 데이터 일부를 다룬다.

**강의 노트 목차**
1. 참조(`&`)와 빌림
2. 가변 참조(`&mut`)와 규칙: 가변 참조 하나 또는 불변 참조 여러 개
3. data race를 컴파일 시점에 막는 원리
4. dangling reference가 생기지 않는 이유
5. 문자열 슬라이스, 배열 슬라이스
6. 함수 매개변수로 `&str`, `&[T]` 받기

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P04-1 | 문장에서 첫 단어 반환 (`&str` → `&str`) | ★ |
| P04-2 | 배열 슬라이스의 합계, 최댓값, 평균 | ★ |
| P04-3 | `&mut`로 벡터 원소를 제자리에서 수정 | ★★ |
| P04-4 | `fix_me`: 빌림 규칙 위반 코드 수정 | ★★ |

---

### 05_struct_method — 구조체와 메서드 (2.5시간)

**학습 목표**: struct로 데이터를 모델링하고 `impl` 블록으로 메서드를 정의한다.

**강의 노트 목차**
1. struct 정의와 인스턴스 생성, 필드 초기화 축약, update 문법
2. tuple struct, unit struct
3. `#[derive(Debug, Clone, PartialEq)]`
4. `impl` 블록: 메서드(`&self`, `&mut self`, `self`), 연관 함수(`new`)
5. Python 클래스와 비교

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P05-1 | `Rectangle`: 넓이, 둘레, 포함 여부 | ★ |
| P05-2 | `BankAccount`: 입금, 출금(잔액 부족 처리), 이체 | ★★ |
| P05-3 | `Student` 목록에서 성적 통계 구하기 | ★★ |

---

### 06_enum_pattern — 열거형과 패턴 매칭 (2.5시간)

**학습 목표**: enum으로 상태를 표현하고 `match`로 모든 경우를 처리한다.

**강의 노트 목차**
1. enum 정의, 데이터를 담는 variant
2. `Option<T>`와 null이 없는 이유
3. `match`: 완전성 검사, guard, binding(`@`)
4. `if let`, `let else`, `while let`
5. 구조 분해(destructuring): tuple, struct, 중첩 패턴
6. enum에 `impl` 추가하기

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P06-1 | 신호등 상태 전이 (`next()` 메서드) | ★ |
| P06-2 | 도형 enum(원, 사각형, 삼각형)의 넓이 계산 | ★ |
| P06-3 | 간단한 계산기: `Token` enum과 사칙연산 | ★★ |
| P06-4 | 자판기 상태 머신 | ★★★ |

---

### 07_collections — 컬렉션 (2.5시간)

**학습 목표**: `Vec`, `String`, `HashMap`을 상황에 맞게 사용한다.

**강의 노트 목차**
1. `Vec<T>`: 생성, 추가, 접근(`[]` vs `get`), 순회, 정렬
2. `String`: UTF-8, 인덱싱이 안 되는 이유, `chars()`, `bytes()`, 한글 처리
3. `HashMap<K, V>`: 삽입, 조회, `entry` API
4. `HashSet`, `VecDeque`, `BTreeMap` 간단 소개
5. 컬렉션과 소유권

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P07-1 | 정수 목록의 평균, 중앙값, 최빈값 | ★ |
| P07-2 | 문장의 단어 빈도수 세기 | ★★ |
| P07-3 | 한글 문자열 뒤집기, 글자 수 세기 | ★★ |
| P07-4 | 부서별 직원 관리 (추가, 부서별 정렬 출력) | ★★★ |

---

### 08_error_handling — 에러 처리 (2.5시간)

**학습 목표**: 복구 가능한 에러와 불가능한 에러를 구분하고 `Result`로 에러를 전파한다.

**강의 노트 목차**
1. `panic!`과 복구 불가능한 에러
2. `Result<T, E>`, `match`로 처리하기
3. `unwrap`, `expect`, `unwrap_or`, `map`, `and_then`
4. `?` 연산자로 에러 전파
5. 사용자 정의 에러 타입, `From` 트레이트로 변환
6. `thiserror`, `anyhow` crate 소개
7. Python 예외 처리(try/except)와 비교

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P08-1 | 문자열을 정수로 파싱하고 에러 처리 | ★ |
| P08-2 | 설정 파일(key=value) 읽기와 파싱 | ★★ |
| P08-3 | 사용자 정의 에러 enum으로 회원가입 입력 검증 | ★★ |
| P08-4 | `unwrap()` 투성이 코드를 `?` 기반으로 리팩터링 | ★★ |

---

### 09_module_crate — 모듈, 패키지, crate (2시간)

**학습 목표**: 코드를 모듈로 나누고 공개 범위를 관리하며, 라이브러리 crate를 만든다.

**강의 노트 목차**
1. package, crate(binary / library), module의 관계
2. `mod`, `pub`, `use`, `self` / `super` / `crate` 경로
3. 파일 단위 모듈 분리 (`mod.rs` vs `module_name.rs`)
4. `pub(crate)`과 캡슐화
5. workspace로 여러 crate 관리
6. 문서화: `cargo doc`, doc test

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P09-1 | 한 파일짜리 코드를 여러 모듈 파일로 분리 | ★★ |
| P09-2 | 라이브러리 crate + 이를 쓰는 binary crate (workspace) | ★★ |
| P09-3 | 공개 API에 doc comment와 doc test 작성 | ★★ |

---

### 10_generic_trait — 제네릭과 트레이트 (3시간)

**학습 목표**: generic과 trait로 중복을 줄이고 공통 동작을 추상화한다.

**강의 노트 목차**
1. 제네릭 함수, 제네릭 struct / enum
2. trait 정의와 구현, 기본 구현
3. trait bound: `T: Trait`, `impl Trait`, `where` 절
4. 표준 trait: `Display`, `Debug`, `Clone`, `PartialOrd`, `Default`, `From`/`Into`
5. 연산자 오버로딩 (`Add` 등)
6. trait object(`dyn Trait`)와 정적/동적 디스패치
7. Python의 duck typing, Java interface와 비교

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P10-1 | 제네릭 `largest<T>` 함수 | ★ |
| P10-2 | `Shape` trait와 여러 도형 구현, `Vec<Box<dyn Shape>>` 처리 | ★★ |
| P10-3 | `Vector2D`에 `Display`, `Add` 구현 | ★★ |
| P10-4 | 제네릭 `Stack<T>` 구현 | ★★★ |

---

### 11_lifetime — 라이프타임 (2시간)

**학습 목표**: lifetime 표기가 필요한 이유를 이해하고 간단한 lifetime annotation을 작성한다.

**강의 노트 목차**
1. lifetime이 해결하는 문제 (dangling reference 재검토)
2. borrow checker가 판단하는 방식
3. 함수 시그니처의 lifetime annotation (`'a`)
4. struct가 참조를 가질 때
5. lifetime 생략 규칙 3가지
6. `'static`
7. "lifetime이 어려울 때" 실용 팁: 소유 타입으로 바꾸기, clone

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P11-1 | `longest(a, b)` 함수에 lifetime 추가 | ★ |
| P11-2 | 텍스트 일부를 참조하는 `Highlight<'a>` struct | ★★ |
| P11-3 | `fix_me`: lifetime 관련 컴파일 에러 수정 | ★★★ |

---

### 12_closure_iterator — 클로저와 이터레이터 (2.5시간)

**학습 목표**: 클로저와 이터레이터 adapter로 데이터를 함수형 스타일로 처리한다.

**강의 노트 목차**
1. 클로저 문법과 환경 캡처
2. `Fn`, `FnMut`, `FnOnce`, `move` 클로저
3. `Iterator` trait와 `next()`
4. adapter: `map`, `filter`, `enumerate`, `zip`, `take`, `skip`, `flat_map`
5. consumer: `collect`, `sum`, `fold`, `find`, `any`, `all`, `count`
6. `iter()` / `iter_mut()` / `into_iter()` 차이
7. 사용자 정의 Iterator 구현
8. 반복문 vs 이터레이터 성능 (zero-cost abstraction)

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P12-1 | for 문으로 작성된 코드를 이터레이터 체인으로 변환 | ★ |
| P12-2 | 학생 성적 데이터 필터링·집계 | ★★ |
| P12-3 | 피보나치 수열 Iterator 구현 | ★★ |
| P12-4 | 클로저를 받는 이벤트 핸들러 등록기 | ★★★ |

---

### 13_smart_pointer_concurrency — 스마트 포인터와 동시성 (3시간)

**학습 목표**: `Box`, `Rc`, `RefCell`, `Arc`, `Mutex`를 이해하고 안전한 멀티스레드 코드를 작성한다.

**강의 노트 목차**
1. `Box<T>`: heap 할당, 재귀 타입
2. `Rc<T>`: 참조 카운팅, 공유 소유권
3. `RefCell<T>`와 내부 가변성
4. `Weak<T>`와 순환 참조
5. 스레드 생성: `thread::spawn`, `join`, `move`
6. 메시지 전달: `mpsc` 채널
7. 공유 상태: `Arc<Mutex<T>>`
8. `Send`, `Sync` trait
9. async/await 간단 소개 (Tokio) — 14번 프로젝트 준비

**실습**
| 번호 | 내용 | 난이도 |
|---|---|---|
| P13-1 | `Box`로 연결 리스트 구현 | ★★ |
| P13-2 | 여러 스레드로 구간 합계 병렬 계산 | ★★ |
| P13-3 | 채널을 이용한 생산자-소비자 | ★★ |
| P13-4 | `Arc<Mutex<>>`로 공유 카운터와 은행 계좌 동시 접근 | ★★★ |

---

### 14_final_project — 종합 실습 프로젝트 (6시간)

**학습 목표**: 앞에서 배운 내용을 종합해 실제로 쓸 수 있는 프로그램을 만든다.

교육생은 아래 두 프로젝트 중 하나를 선택하거나 순서대로 진행합니다.

**프로젝트 A: CLI 할 일 관리 도구 (`todo-cli`)**
- 기능: 할 일 추가 / 목록 / 완료 / 삭제, JSON 파일 저장
- 사용 crate: `clap`(명령줄 인자), `serde` / `serde_json`, `anyhow`
- 적용 개념: struct/enum, 에러 처리, 모듈 분리, 파일 I/O, 테스트

**프로젝트 B: 간단한 REST API 서버 (`todo-api`)**
- 기능: 할 일 CRUD API
- 사용 crate: `axum`, `tokio`, `serde`, `sqlx`(SQLite)
- 적용 개념: async, trait, 에러 처리, 공유 상태(`Arc`)

**폴더 구조**
```
14_final_project/
├── README.md                 # 프로젝트 소개, 요구사항 명세, 평가 기준
├── lecture_note.md           # 설계 방법, 사용 crate 사용법 안내
├── project_a_todo_cli/
│   ├── requirements.md       # 기능 명세 + 단계별 마일스톤
│   ├── template/             # 모듈 구조와 시그니처만 있는 뼈대
│   └── solution/             # 완성된 모범 구현
└── project_b_todo_api/
    ├── requirements.md
    ├── template/
    └── solution/
```

**단계별 마일스톤 (공통)**
1. 데이터 모델(struct / enum) 설계
2. 핵심 로직 구현 + 단위 테스트
3. 저장소(파일 또는 DB) 연동
4. 인터페이스(CLI 또는 HTTP) 연결
5. 에러 처리 정리, `clippy` / `fmt` 통과
6. README 작성과 발표

**평가 기준(안)**
| 항목 | 비중 |
|---|---|
| 요구 기능 구현 | 40% |
| 테스트 통과 및 작성 | 20% |
| 에러 처리 (`unwrap` 남용 여부) | 15% |
| 코드 구조 (모듈 분리, 가독성) | 15% |
| clippy 경고 없음, 문서화 | 10% |

---

## 4. 강의 노트 작성 양식 (공통)

각 `lecture_note.md`는 아래 순서를 따른다.

1. **학습 목표** (3~5개)
2. **왜 필요한가** — 다른 언어(Python, C)와 비교하며 동기 부여
3. **개념 설명** — 소주제별로 설명 → 예제 코드 → 실행 결과
4. **자주 만나는 컴파일 에러** — 에러 메시지 원문과 해결 방법
5. **정리** — 핵심 요약 표
6. **확인 퀴즈** (3~5문항)
7. **더 읽을거리** — The Rust Book 해당 장, Rust by Example 링크

---

## 5. 실습 README 작성 양식 (공통)

```markdown
# P05-2 BankAccount (★★)

## 문제
## 요구사항
## 실행 방법
    cd template
    cargo test
## 힌트 (접어 두기)
## 확인 기준 (통과해야 할 테스트 목록)
```

---

## 6. 작성 일정 (안)

| 단계 | 작업 | 대상 모듈 |
|---|---|---|
| 1단계 | 공통 템플릿, README, 00~02 작성 | 00, 01, 02 |
| 2단계 | 핵심 개념 모듈 작성 | 03, 04, 05, 06 |
| 3단계 | 실용 문법 모듈 작성 | 07, 08, 09 |
| 4단계 | 고급 개념 모듈 작성 | 10, 11, 12, 13 |
| 5단계 | 종합 프로젝트 작성 | 14 |
| 6단계 | 전체 검수: 모든 solution `cargo test` 통과, template 컴파일 확인 | 전체 |

---

## 7. 검수 체크리스트

- [ ] 모든 `solution/`이 `cargo test`, `cargo clippy -- -D warnings`를 통과한다
- [ ] 모든 `template/`이 `cargo build`는 통과하고 `cargo test`는 실패한다 (`fix_me` 문제 제외)
- [ ] template과 solution의 `tests/` 내용이 동일하다
- [ ] Rust edition과 crate 버전을 `Cargo.toml`에 고정했다
- [ ] 강의 노트의 예제 코드가 모두 실제로 실행된다
- [ ] 비전공 교육생 기준으로 용어 설명이 충분하다

---

## 8. 참고 자료

- The Rust Programming Language (공식 책, 한국어 번역본 포함)
- Rust by Example
- Rustlings (연습 문제 모음) — 실습 문제 구성 참고
- 각 crate 문서: docs.rs