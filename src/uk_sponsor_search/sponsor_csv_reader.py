import csv
from collections.abc import Iterable, Iterator

from pydantic import ValidationError

from uk_sponsor_search.sponsor import Sponsor


class SponsorCsvReader:
    def __init__(self, lines: Iterable[str]) -> None:
        self._lines: Iterable[str] = lines
        self.reasons: list[str] = []

    @property
    def rejected(self) -> int:
        return len(self.reasons)

    def __iter__(self) -> Iterator[Sponsor]:
        rows: csv.DictReader[str] = csv.DictReader(self._lines)
        for row in rows:
            try:
                sponsor: Sponsor = Sponsor(
                    name=row["Organisation Name"],
                    town=row["Town/City"],
                    county=row["County"],
                    rating=row["Type & Rating"],
                    route=row["Route"],
                )
            except ValidationError as error:
                problems: str = "; ".join(
                    f"{problem['loc'][0]}: {problem['msg']}" for problem in error.errors()
                )
                self.reasons.append(f"line {rows.line_num}: {problems}")
                continue
            yield sponsor
