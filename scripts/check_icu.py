"""Check US English cardinals against the Windows ICU spellout formatter."""

from __future__ import annotations

import ctypes as c
import random

from wordsnum import num_to_words, parse


def main() -> None:
    icu = c.CDLL("icu.dll")
    icu.unum_open.argtypes = [c.c_int, c.c_void_p, c.c_int, c.c_char_p, c.c_void_p, c.c_void_p]
    icu.unum_open.restype = c.c_void_p
    icu.unum_formatInt64.argtypes = [
        c.c_void_p,
        c.c_int64,
        c.c_void_p,
        c.c_int,
        c.c_void_p,
        c.c_void_p,
    ]
    icu.unum_close.argtypes = [c.c_void_p]
    status = c.c_int32()
    formatter = icu.unum_open(5, None, 0, b"en_US", None, c.byref(status))
    if status.value > 0 or not formatter:
        raise RuntimeError(f"ICU spellout not available: {status.value}")
    rng = random.Random(20261210)
    cases = sorted({*range(-100, 1001), *(rng.randrange(10**12) for _ in range(512))})
    try:
        for value in cases:
            status.value = 0
            buf = c.create_unicode_buffer(512)
            length = icu.unum_formatInt64(formatter, value, buf, len(buf), None, c.byref(status))
            assert status.value <= 0 and 0 < length < len(buf)
            phrase = buf.value.replace("\u00ad", "").replace("\u200b", "")
            assert num_to_words(value) == phrase, (value, phrase, num_to_words(value))
            assert parse(phrase).value == value, (phrase, value)
    finally:
        icu.unum_close(formatter)
    print(f"{len(cases)} US cardinal spellings and parses match ICU")


if __name__ == "__main__":
    main()
