"""Compare behavior with the published 0.2.0 wheel without importing the checkout twice."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

HASH = "408028d109d8ce40229c96ba4713fb948d711ba10b4f1a081aa9385eaea5f194"
PROBE = """
import json, sys
sys.path.insert(0, sys.argv[1])
import wordsnum as w
values = [(n, w.num_to_words(n), w.num_to_words(n, british=True)) for n in range(-250, 751)]
forms = ['one half', 'two point five million', 'twenty-first', '7,000', 'one banana', 'one two']
for text in forms + [entry[1] for entry in values]:
    for strict in (False, True):
        try:
            r = w.parse(text, strict=strict)
            values_out.append([text, strict, str(r.value), r.kind, r.start, r.end])
        except w.WordsNumError as e:
            values_out.append([text, strict, type(e).__name__, e.word, e.start, e.end])
print(json.dumps([values, values_out]))
"""


def main() -> None:
    with urllib.request.urlopen("https://pypi.org/pypi/wordsnum/0.2.0/json", timeout=20) as res:
        metadata = json.load(res)
    wheel = next(item for item in metadata["urls"] if item["filename"].endswith(".whl"))
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp, wheel["filename"])
        with urllib.request.urlopen(wheel["url"], timeout=20) as res:
            path.write_bytes(res.read())
        assert hashlib.sha256(path.read_bytes()).hexdigest() == HASH == wheel["digests"]["sha256"]
        args = [sys.executable, "-IB", "-c", "values_out = []\n" + PROBE]
        old = subprocess.check_output([*args, str(path)], cwd=tmp)
        new = subprocess.check_output([*args, str(Path(__file__).resolve().parents[1] / "src")])
        assert old == new
        spellings, parsed = json.loads(new)
        print(f"{len(spellings)} spelling pairs and {len(parsed)} parse outcomes agree with 0.2.0")


if __name__ == "__main__":
    main()
