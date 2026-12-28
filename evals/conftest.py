"""Pytest hooks for the evals."""

import pytest

from evals.scoring import score, summary_lines


def pytest_terminal_summary(terminalreporter: pytest.TerminalReporter) -> None:
    """After all jobs have run, print the score table in pytest's summary section."""
    from evals.test_tailor import RESULTS  # imported here, after pytest has loaded the module

    terminalreporter.section("eval scores")
    for line in summary_lines({name: score(r.suggestions) for name, r in RESULTS.items()}):
        terminalreporter.write_line(line)
