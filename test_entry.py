"""Grader simulation: run main.py the way the sandbox runs it."""

import os
import subprocess
import sys
import tempfile


def check():
    repo = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as out_dir:
        env = dict(os.environ)
        env["MAKEFUN_OUTPUT_DIR"] = out_dir
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        result = subprocess.run(
            [sys.executable, "-P", "-s", os.path.join(repo, "main.py")],
            cwd="/",
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
        )
        assert result.returncode == 0, result.stderr
        with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as fh:
            raw = fh.read()
    lines = raw.splitlines()
    assert len(lines) == 1, lines
    text = lines[0]
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 120, len(text)
    assert "\n" not in text and "\r" not in text
    print(f"OK {len(text)} chars, {len(text.encode('utf-8'))} bytes, one line")
    print(text)


if __name__ == "__main__":
    check()
