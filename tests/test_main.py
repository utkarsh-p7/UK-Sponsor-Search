import re
import subprocess
import sys
from pathlib import Path

FIXTURE: Path = Path(__file__).parent / "fixtures" / "sponsors.csv"


def test_main_prints_summary() -> None:
    result: subprocess.CompletedProcess[str] = subprocess.run(
        [sys.executable, "-m", "uk_sponsor_search", str(FIXTURE)],
        check=False,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert re.fullmatch(
        r"8 rows loaded, 2 rejected, \d+\.\d{2} seconds", result.stdout.strip()
    )
