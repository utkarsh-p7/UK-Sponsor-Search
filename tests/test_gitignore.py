import subprocess
from pathlib import Path

import pytest

PROJECT_ROOT: Path = Path(__file__).parent.parent


@pytest.mark.parametrize(
    "path",
    [".venv", ".env", ".pytest_cache", ".ruff_cache", "src/__pycache__", "data"],
)
def test_git_ignores(path: str) -> None:
    result: subprocess.CompletedProcess[str] = subprocess.run(
        ["git", "check-ignore", path],
        check=False,
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, f"git does not ignore {path}"
