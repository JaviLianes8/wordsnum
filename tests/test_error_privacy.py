"""Diagnostics identify the position without copying source text into logs."""

from __future__ import annotations

import pytest

from wordsnum import UnknownWordError, parse


@pytest.mark.parametrize("word", ["privateword", "privateword" * 1000, "!" * 8192])
def test_unknown_text_stays_out_of_messages(word: str) -> None:
    with pytest.raises(UnknownWordError) as caught:
        parse(word)
    error = caught.value
    assert word not in str(error)
    assert len(str(error)) < 100
    assert (error.word, error.start, error.end) == (word, 0, len(word))
