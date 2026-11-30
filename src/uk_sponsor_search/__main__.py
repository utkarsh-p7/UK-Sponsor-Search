import sys
from pathlib import Path
from time import perf_counter

from uk_sponsor_search.sponsor_csv_reader import SponsorCsvReader


def main(path: Path) -> None:
    start: float = perf_counter()
    with path.open(encoding="utf-8", newline="") as file:
        reader: SponsorCsvReader = SponsorCsvReader(file)
        loaded: int = sum(1 for _ in reader)
    seconds: float = perf_counter() - start

    print(f"{loaded} rows loaded, {reader.rejected} rejected, {seconds:.2f} seconds")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
