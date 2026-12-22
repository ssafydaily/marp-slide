"""무작위 명언을 출력한다. --list 옵션을 주면 전체 목록을 출력한다."""

import argparse
import json
import random
import sys
from pathlib import Path

QUOTES_PATH = Path(__file__).resolve().parent / "quotes.json"


def prepare_stdout():
    """출력 인코딩 때문에 프로그램이 중단되지 않게 한다."""
    try:
        "명언".encode(sys.stdout.encoding)
    except UnicodeEncodeError:
        # 한글을 표현할 수 없는 인코딩(cp1252 등)이면 UTF-8로 바꾼다.
        sys.stdout.reconfigure(encoding="utf-8")
    else:
        # cp949처럼 한글이 되는 인코딩은 유지하고, 표현할 수 없는 문자만 ?로 바꾼다.
        sys.stdout.reconfigure(errors="replace")


def load_quotes():
    # utf-8-sig는 BOM이 있는 파일과 없는 파일을 모두 읽는다.
    try:
        quotes = json.loads(QUOTES_PATH.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        sys.exit(f"오류: 명언 파일을 찾을 수 없습니다: {QUOTES_PATH}")
    except (OSError, ValueError) as error:
        sys.exit(f"오류: 명언 파일을 읽을 수 없습니다: {error}")
    if not quotes:
        sys.exit("오류: 명언 목록이 비어 있습니다.")
    return quotes


def format_quote(quote):
    return f'"{quote["text"]}" - {quote["author"]}'


def main():
    prepare_stdout()
    parser = argparse.ArgumentParser(description="무작위 명언을 출력합니다.")
    parser.add_argument("--list", action="store_true", help="전체 명언 목록을 출력합니다.")
    args = parser.parse_args()

    quotes = load_quotes()
    if args.list:
        for number, quote in enumerate(quotes, start=1):
            print(f"{number}. {format_quote(quote)}")
    else:
        print(format_quote(random.choice(quotes)))


if __name__ == "__main__":
    main()
