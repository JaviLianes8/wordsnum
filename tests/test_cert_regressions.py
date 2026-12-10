"""Regression cases for longest matching and limited integer conversion."""

from __future__ import annotations

import os
import random
import subprocess
import sys
from pathlib import Path

from wordsnum import WordsNumError, find_numbers, parse


def test_longest_prefix_is_not_skipped_after_parser_error() -> None:
    text = "ninths an thousand sixty one hundredth and"
    assert [m.text for m in find_numbers(text)] == ["an thousand sixty one", "hundredth"]


def test_finder_agrees_with_a_seeded_full_prefix_scan() -> None:
    rng = random.Random(20261210)
    words = [
        "an",
        "thousand",
        "sixty",
        "one",
        "hundredth",
        "ninths",
        "and",
        "twenty-one",
        "second",
        "minus",
        "point",
        "one",
        "half",
        "three",
        "eighty",
        "21st",
        "two",
        "thirds",
        "million",
    ]
    for _ in range(600):
        tokens = rng.choices(words, k=rng.randrange(1, 21))
        text = " ".join(tokens)
        expected = []
        start = 0
        while start < len(tokens):
            for end in range(len(tokens), start, -1):
                phrase = " ".join(tokens[start:end])
                try:
                    value = parse(phrase)
                except WordsNumError:
                    continue
                expected.append((phrase, value.value, value.kind))
                start = end - 1
                break
            start += 1
        assert [(m.text, m.value, m.kind) for m in find_numbers(text)] == expected, text


def test_numeric_tokens_under_minimum_integer_conversion_limit() -> None:
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [
            sys.executable,
            "-B",
            "-c",
            """
import sys
from decimal import Decimal
from fractions import Fraction
from wordsnum import parse, find_numbers, words_to_decimal
assert sys.get_int_max_str_digits() == 640
for length in (640, 641, 1000):
    text = '1' * length
    value = (10**length - 1) // 9
    assert parse(text).value == value
    assert find_numbers('prefix ' + text)[0].value == value
text = '1' * 998 + 'th'
assert parse(text).kind == 'ordinal'
dec = '1' * 641 + '.5'
assert words_to_decimal(dec) == Decimal(dec)
assert parse(dec).value == Fraction(2 * ((10**641 - 1) // 9) + 1, 2)
""",
        ],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
        env={**os.environ, "PYTHONPATH": str(root / "src"), "PYTHONINTMAXSTRDIGITS": "640"},
    )
    assert result.returncode == 0, result.stderr


def test_guide_kind_and_decimal_example() -> None:
    guide = (Path(__file__).resolve().parents[1] / "GUIDE.md").read_text(encoding="utf-8")
    [block] = guide.split("```python\n")[1:]
    exec(block.split("```", 1)[0], {})
