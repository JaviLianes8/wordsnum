"""Exercise an in-place upgrade from the official 0.2.0 wheel."""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import venv
from pathlib import Path

from compare_release import HASH

PROBE = """from fractions import Fraction
from importlib.metadata import version
import json, sys, wordsnum as w
assert w.__version__ == version('wordsnum') == sys.argv[1]
assert w.parse('three quarters').value == Fraction(3, 4)
assert w.num_to_words(1005, british=True) == 'one thousand and five'
print(json.dumps(w.__all__))
"""


def run(root: Path, *args: Path | str) -> str:
    return subprocess.check_output(
        [str(arg) for arg in args], cwd=root, text=True, timeout=180
    ).strip()


def main() -> None:
    candidate = Path(sys.argv[1]).resolve(strict=True)
    root = Path(sys.argv[2]).resolve()
    root.mkdir(exist_ok=False, parents=True)
    venv.EnvBuilder(with_pip=True).create(root / "venv")
    bin_dir = root / "venv" / ("Scripts" if os.name == "nt" else "bin")
    python = bin_dir / ("python.exe" if os.name == "nt" else "python")
    script = bin_dir / ("wordsnum.exe" if os.name == "nt" else "wordsnum")
    run(
        root,
        python,
        "-m",
        "pip",
        "--isolated",
        "download",
        "--no-cache-dir",
        "--index-url",
        "https://pypi.org/simple",
        "--no-deps",
        "--only-binary=:all:",
        "--dest",
        root,
        "wordsnum==0.2.0",
    )
    [old] = root.glob("wordsnum-0.2.0-*.whl")
    assert hashlib.sha256(old.read_bytes()).hexdigest() == HASH
    run(root, python, "-m", "pip", "install", "--no-index", "--no-deps", old)
    exports = json.loads(run(root, python, "-IBc", PROBE, "0.2.0"))
    assert run(root, script, "parse", "three", "quarters", "--exact") == "3/4"
    print(
        run(root, python, "-m", "pip", "install", "--no-index", "--no-deps", "--upgrade", candidate)
    )
    assert json.loads(run(root, python, "-IBc", PROBE, "1.0.0")) == exports
    assert run(root, script, "--version") == "wordsnum 1.0.0"
    assert run(root, script, "parse", "three", "quarters", "--exact") == "3/4"
    print(run(root, python, "-m", "pip", "check"))


if __name__ == "__main__":
    main()
