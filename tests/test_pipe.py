"""Output errors at the pipe boundary."""

from __future__ import annotations

import io
import os
import subprocess
import sys
from pathlib import Path

import pytest

from wordsnum._cli import main


class ClosedWriter(io.StringIO):
    def write(self, text: str, /) -> int:
        raise BrokenPipeError


def test_immediate_write_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("sys.stdout", ClosedWriter())
    assert main(["say", "2"]) == 1


@pytest.mark.skipif(os.name == "nt", reason="a POSIX pipe with no readers produces EPIPE")
@pytest.mark.parametrize(
    "args", [("parse", "one"), ("find", "--text", "one"), ("say", "2"), ("--help",)]
)
@pytest.mark.parametrize("unbuffered", [False, True])
def test_closed_pipe_flush_or_write_has_no_traceback(
    args: tuple[str, ...], unbuffered: bool
) -> None:
    read, write = os.pipe()
    os.close(read)
    root = Path(__file__).resolve().parents[1]
    command = [sys.executable, "-B"]
    if unbuffered:
        command.append("-u")
    try:
        result = subprocess.run(
            [*command, "-m", "wordsnum._cli", *args],
            stdout=write,
            stderr=subprocess.PIPE,
            env={**os.environ, "PYTHONPATH": str(root / "src")},
            check=False,
            timeout=30,
        )
    finally:
        os.close(write)
    assert (result.returncode, result.stderr) == (1, b"")
