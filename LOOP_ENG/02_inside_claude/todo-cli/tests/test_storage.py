from todo_cli import storage


def test_load_missing_file_returns_empty(tmp_path):
    assert storage.load(tmp_path / "todos.json") == []


def test_save_then_load_roundtrip(tmp_path):
    path = tmp_path / "todos.json"
    todos = [{"id": 1, "title": "우유 사기", "status": "doing"}]
    storage.save(todos, path)
    assert storage.load(path) == todos
    assert "우유 사기" in path.read_text(encoding="utf-8")
