import pytest

from todo_cli import core
from todo_cli.core import TodoError


def make(*statuses):
    return [{"id": i, "title": f"t{i}", "status": s} for i, s in enumerate(statuses, 1)]


def test_add_assigns_increasing_ids():
    todos, a = core.add([], "first")
    todos, b = core.add(todos, "second")
    assert (a["id"], b["id"]) == (1, 2)
    assert a["status"] == "todo"
    assert len(todos) == 2


def test_add_uses_max_id_plus_one():
    todos = [{"id": 5, "title": "x", "status": "done"}]
    _, item = core.add(todos, "y")
    assert item["id"] == 6


@pytest.mark.parametrize("title", ["", "   "])
def test_add_rejects_empty_title(title):
    with pytest.raises(ValueError):
        core.add([], title)


def test_start_moves_todo_to_doing():
    todos, item = core.start(make("todo"), 1)
    assert item["status"] == "doing"
    assert todos[0]["status"] == "doing"


@pytest.mark.parametrize("status", ["doing", "done"])
def test_start_rejects_non_todo(status):
    with pytest.raises(TodoError):
        core.start(make(status), 1)


def test_unknown_id_raises():
    with pytest.raises(TodoError, match="#9"):
        core.start(make("todo"), 9)
    with pytest.raises(TodoError):
        core.done(make("doing"), 9)


def test_done_moves_doing_to_done():
    todos, item = core.done(make("doing"), 1)
    assert item["status"] == "done"
    assert todos[0]["status"] == "done"


@pytest.mark.parametrize("status", ["todo", "done"])
def test_done_requires_doing(status):
    with pytest.raises(TodoError):
        core.done(make(status), 1)


def test_operations_do_not_mutate_input():
    original = make("todo", "doing")
    snapshot = [dict(t) for t in original]
    core.add(original, "new")
    core.start(original, 1)
    core.done(original, 2)
    assert original == snapshot
