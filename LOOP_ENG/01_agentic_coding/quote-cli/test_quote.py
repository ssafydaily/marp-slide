"""quote.py와 quotes.json의 동작을 검증한다."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

BASE_DIR = Path(__file__).resolve().parent
QUOTES = json.loads((BASE_DIR / "quotes.json").read_text(encoding="utf-8-sig"))
FORMATTED = [f'"{q["text"]}" - {q["author"]}' for q in QUOTES]


def run_cli(
    *args,
    cwd=BASE_DIR,
    script=BASE_DIR / "quote.py",
    encoding="utf-8",
    output_encoding=None,
):
    # 실행 환경과 무관하게 같은 결과가 나오도록 출력 인코딩을 고정한다.
    return subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        encoding=output_encoding or encoding,
        env={**os.environ, "PYTHONIOENCODING": encoding, "PYTHONUTF8": "0"},
        cwd=cwd,
        timeout=30,
    )


def test_quotes_json_is_valid():
    assert isinstance(QUOTES, list) and QUOTES
    for quote in QUOTES:
        assert set(quote) == {"text", "author"}
        assert all(isinstance(v, str) and v.strip() for v in quote.values())


def test_no_args_prints_one_quote():
    result = run_cli()
    assert result.returncode == 0, result.stderr
    lines = result.stdout.splitlines()
    assert len(lines) == 1
    assert lines[0] in FORMATTED


def test_list_prints_all_quotes_in_order():
    result = run_cli("--list")
    assert result.returncode == 0, result.stderr
    expected = [f"{n}. {line}" for n, line in enumerate(FORMATTED, start=1)]
    assert result.stdout.splitlines() == expected


def test_runs_from_another_directory(tmp_path):
    result = run_cli("--list", cwd=tmp_path)
    assert result.returncode == 0, result.stderr
    assert len(result.stdout.splitlines()) == len(QUOTES)


def test_unknown_option_fails():
    result = run_cli("--unknown")
    assert result.returncode == 2
    assert "--unknown" in result.stderr


@pytest.fixture
def cli_copy(tmp_path):
    """원본 quotes.json을 건드리지 않도록 quote.py를 임시 폴더에 복사한다."""
    return Path(shutil.copy(BASE_DIR / "quote.py", tmp_path))


@pytest.mark.parametrize("args", [(), ("--list",), ("--help",)])
def test_falls_back_to_utf8_when_korean_is_unsupported(args):
    result = run_cli(*args, encoding="cp1252", output_encoding="utf-8")
    assert result.returncode == 0, result.stderr
    if args:
        assert result.stdout == run_cli(*args).stdout
    else:
        assert result.stdout.strip() in FORMATTED


def test_keeps_cp949_output():
    result = run_cli("--list", encoding="cp949")
    assert result.returncode == 0, result.stderr
    assert result.stdout == run_cli("--list").stdout


def test_cp949_replaces_unsupported_character(cli_copy):
    data = json.dumps([{"text": "안녕 😀", "author": "누군가"}])
    cli_copy.with_name("quotes.json").write_text(data, encoding="utf-8")
    result = run_cli(script=cli_copy, encoding="cp949")
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == '"안녕 ?" - 누군가'


def test_reads_quotes_with_bom(cli_copy):
    data = json.dumps(QUOTES, ensure_ascii=False)
    cli_copy.with_name("quotes.json").write_text(data, encoding="utf-8-sig")
    result = run_cli("--list", script=cli_copy)
    assert result.returncode == 0, result.stderr
    assert len(result.stdout.splitlines()) == len(QUOTES)


@pytest.mark.parametrize("args", [(), ("--list",)])
@pytest.mark.parametrize(
    ("content", "message"),
    [
        (None, "찾을 수 없습니다"),
        ("[]", "비어 있습니다"),
        ("[{", "읽을 수 없습니다"),
    ],
    ids=["missing", "empty", "malformed"],
)
def test_bad_quotes_file_shows_error(cli_copy, content, message, args):
    if content is not None:
        cli_copy.with_name("quotes.json").write_text(content, encoding="utf-8")
    result = run_cli(*args, script=cli_copy)
    assert result.returncode == 1
    assert result.stdout == ""
    assert message in result.stderr
    assert "Traceback" not in result.stderr
