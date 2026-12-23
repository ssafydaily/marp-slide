# todo-cli

할 일을 현재 폴더의 `todos.json`에 저장하는 간단한 todo CLI입니다.

## 설치

[uv](https://docs.astral.sh/uv/)가 필요합니다.

```sh
uv sync
```

## 사용법

```sh
uv run todo-cli add <제목>     # 할 일 추가
uv run todo-cli list           # 목록 보기
uv run todo-cli start <id>     # 작업 시작 (미완료 → 작업중)
uv run todo-cli done <id>      # 완료 처리 (작업중 → 완료)
```

할 일은 명령을 실행한 폴더의 `todos.json`에 저장됩니다. 다른 폴더에서 실행하면 다른 목록이 쓰입니다.

### 예시

```sh
$ uv run todo-cli add 우유 사기
[ ] 1 우유 사기
$ uv run todo-cli add 보고서 쓰기
[ ] 2 보고서 쓰기
$ uv run todo-cli start 2
[=] 2 보고서 쓰기
$ uv run todo-cli list
[ ] 1 우유 사기
[=] 2 보고서 쓰기
```

제목이 여러 단어여도 따옴표 없이 쓸 수 있습니다.

### 상태 표시

| 표시 | 상태 |
|------|------|
| `[ ]` | 미완료 (todo) |
| `[=]` | 작업중 (doing) |
| `[0]` | 완료 (done) |

### 상태 변경 규칙

상태는 `미완료 → 작업중 → 완료` 순서로만 바뀝니다.

- `start`는 미완료 항목에만 쓸 수 있습니다.
- `done`은 작업중 항목에만 쓸 수 있습니다. 미완료 항목을 바로 완료할 수는 없습니다.

규칙에 맞지 않는 명령이나 없는 id를 주면 오류 메시지를 출력하고 종료 코드 1로 끝납니다.

```sh
$ uv run todo-cli done 1
error: todo #1 is 'todo', must be 'doing' to become 'done'
```

## 개발

```sh
uv run pytest
```

- `src/todo_cli/core.py`: 목록 로직 (파일 입출력 없음)
- `src/todo_cli/storage.py`: `todos.json` 읽기/쓰기
- `src/todo_cli/cli.py`: 명령 파싱과 출력
- `tests/`: pytest 테스트
