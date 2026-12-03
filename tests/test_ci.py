from pathlib import Path

import pytest

PROJECT_ROOT: Path = Path(__file__).parent.parent


@pytest.mark.parametrize("command", ["uv run ruff check .", "uv run mypy", "uv run pytest"])
def test_ci_runs(command: str) -> None:
    workflow: str = (PROJECT_ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")

    assert f"run: {command}" in workflow


@pytest.mark.parametrize(
    "line",
    [
        "image: postgres:18",
        "DATABASE_URL: postgresql://sponsors@127.0.0.1:5432/sponsors",
    ],
)
def test_ci_has_a_database(line: str) -> None:
    workflow: str = (PROJECT_ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")

    assert line in workflow
