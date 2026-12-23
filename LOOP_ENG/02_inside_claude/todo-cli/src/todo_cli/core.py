"""순수 목록 로직: 파일 입출력이나 print 없이 리스트만 다룬다."""

TODO, DOING, DONE = "todo", "doing", "done"


class TodoError(Exception):
    """잘못된 id나 허용되지 않는 상태 변경."""


def find(todos: list[dict], todo_id: int) -> dict:
    for item in todos:
        if item["id"] == todo_id:
            return item
    raise TodoError(f"no todo #{todo_id}")


def add(todos: list[dict], title: str) -> tuple[list[dict], dict]:
    title = title.strip()
    if not title:
        raise ValueError("title must not be empty")
    next_id = max((t["id"] for t in todos), default=0) + 1
    item = {"id": next_id, "title": title, "status": TODO}
    return [*todos, item], item


def _transition(todos: list[dict], todo_id: int, src: str, dst: str) -> tuple[list[dict], dict]:
    current = find(todos, todo_id)
    if current["status"] != src:
        raise TodoError(
            f"todo #{todo_id} is '{current['status']}', must be '{src}' to become '{dst}'"
        )
    updated = {**current, "status": dst}
    return [updated if t["id"] == todo_id else t for t in todos], updated


def start(todos: list[dict], todo_id: int) -> tuple[list[dict], dict]:
    return _transition(todos, todo_id, TODO, DOING)


def done(todos: list[dict], todo_id: int) -> tuple[list[dict], dict]:
    return _transition(todos, todo_id, DOING, DONE)
