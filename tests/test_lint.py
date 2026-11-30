import subprocess
import sys
from pathlib import Path

PROJECT_ROOT: Path = Path(__file__).parent.parent


def test_code_passes_ruff() -> None:
    result: subprocess.CompletedProcess[str] = subprocess.run(
        [sys.executable, "-m", "ruff", "check", "."],
        check=False,
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stdout + result.stderr
