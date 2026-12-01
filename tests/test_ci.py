"""GitHub-Actions-Dateien, die im Repo liegen muessen."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_ci_retries_jobs_that_never_got_a_runner():
    text = (ROOT / ".github" / "workflows" / "retry-not-acquired.yml").read_text(
        encoding="utf-8"
    )
    assert "not acquired by Runner" in text
    assert "gh run rerun" in text
    assert "--failed" in text
    assert "Tests" in text and "macOS" in text
    assert "run_attempt < 3" in text
