"""Find every spelled-out number inside free text."""

from __future__ import annotations

from collections.abc import Sequence

from ._errors import WordsNumError
from ._forms import parse_tokens
from ._result import ParsedNumber
from ._tokens import Token, gap_ok, scan

# Keep the cost per starting token bounded, even for long decimals.
_MAX_TOKENS = 160


def find_numbers(text: str) -> list[ParsedNumber]:
    """Return every number written in ``text``, in order, as ``ParsedNumber`` objects.

    Number words, digit groups (``"3"``, ``"2,500"``, ``"1.5"``, ``"21st"``) and their
    mixtures (``"3 million"``) are recognised, case-insensitively, when they are
    separated only by whitespace, hyphens or commas. Each match is the longest valid
    reading within a 160-token window starting at its first word. Therefore,
    ``"one, two, three"`` gives three numbers while ``"one thousand, two hundred"`` gives
    one. ``start`` and ``end`` are offsets into ``text``.

    Everyday words that are also numbers are reported too: ``"no one"`` yields 1 and
    ``"just a second"`` yields the ordinal 2. Filter on ``kind`` or context if needed.

    >>> [match.number for match in find_numbers("I paid twenty-one pounds for 3 pies")]
    [21, 3]
    """
    found: list[ParsedNumber] = []
    for run in _runs(text, scan(text)):
        found.extend(_matches(text, run))
    return found


def _runs(text: str, tokens: Sequence[Token]) -> list[list[Token]]:
    """Group known tokens that are separated only by lenient separators."""
    runs: list[list[Token]] = []
    current: list[Token] = []
    for token in tokens:
        if not token.known:
            if current:
                runs.append(current)
            current = []
            continue
        if current and not gap_ok(text, current[-1], token):
            runs.append(current)
            current = []
        current.append(token)
    if current:
        runs.append(current)
    return runs


def _matches(text: str, run: Sequence[Token]) -> list[ParsedNumber]:
    found: list[ParsedNumber] = []
    start = 0
    while start < len(run):
        end = min(len(run), start + _MAX_TOKENS)
        while end > start:
            try:
                value, kind = parse_tokens(run[start:end])
            except WordsNumError:
                end -= 1
                continue
            first, last = run[start], run[end - 1]
            found.append(
                ParsedNumber(value, kind, text[first.start : last.end], first.start, last.end)
            )
            break
        start = max(end, start + 1)
    return found
