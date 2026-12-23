"""CLI 입출력: 인자 파싱, 출력, 에러 처리."""

import argparse
import sys

from todo_cli import core, storage

MARKS = {core.TODO: "[ ]", core.DOING: "[=]", core.DONE: "[0]"}


def format_item(item: dict) -> str:
    return f"{MARKS[item['status']]} {item['id']} {item['title']}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo-cli", description="todos.json에 저장하는 todo CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    p_add = sub.add_parser("add", help="할 일 추가")
    p_add.add_argument("title", nargs="+", help="제목 (여러 단어면 공백으로 이어 붙임)")
    sub.add_parser("list", help="목록 보기")
    for name, desc in (("start", "todo → doing"), ("done", "doing → done")):
        p = sub.add_parser(name, help=desc)
        p.add_argument("id", type=int)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    todos = storage.load()
    try:
        if args.command == "list":
            if not todos:
                print("(no todos)")
            for item in todos:
                print(format_item(item))
            return 0
        if args.command == "add":
            todos, item = core.add(todos, " ".join(args.title))
        elif args.command == "start":
            todos, item = core.start(todos, args.id)
        else:
            todos, item = core.done(todos, args.id)
    except (core.TodoError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    storage.save(todos)
    print(format_item(item))
    return 0
