"""Self-tests for the one-line late excuse entry.

Run: python3 -m pytest test_main.py -v   (or: python3 test_main.py)
Checks the brief's gates: exactly one line, stands alone, deterministic.
"""

import os
import subprocess
import sys
import tempfile

import main

EXPECTED = (
    "My umbrella flipped inside out, caught the wind like a sail, "
    "and dragged me three blocks in the wrong direction."
)


def run_entry():
    result = subprocess.run(
        [sys.executable, "main.py"],
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode == 0, f"exit code {result.returncode}: {result.stderr}"
    assert result.stderr == "", f"unexpected stderr: {result.stderr!r}"
    return result.stdout


def test_output_is_exactly_the_line():
    assert run_entry() == EXPECTED + "\n"


def test_output_is_one_line():
    out = run_entry()
    assert out.count("\n") == 1
    assert out.strip() == EXPECTED


def test_line_is_short_and_stands_alone():
    assert 0 < len(EXPECTED) <= 200
    assert EXPECTED.endswith(".")
    assert "\n" not in EXPECTED


def test_validate_rejects_bad_lines():
    for bad in ["", "two\nlines", "x" * 201, "no full stop"]:
        try:
            main.validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validate() accepted: {bad!r}")


def test_entry_file_written_to_output_dir():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        result = subprocess.run(
            [sys.executable, "main.py"],
            capture_output=True,
            text=True,
            timeout=10,
            env=env,
        )
        assert result.returncode == 0, f"exit code {result.returncode}: {result.stderr}"
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
            assert fh.read() == EXPECTED + "\n"


def test_deterministic_four_runs():
    outputs = [run_entry() for _ in range(4)]
    assert len(set(outputs)) == 1, "outputs differ across runs"
    assert outputs[0] == EXPECTED + "\n"


if __name__ == "__main__":
    test_output_is_exactly_the_line()
    test_output_is_one_line()
    test_line_is_short_and_stands_alone()
    test_validate_rejects_bad_lines()
    test_entry_file_written_to_output_dir()
    test_deterministic_four_runs()
    print("all self-tests passed (6/6)")
