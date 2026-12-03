from collections.abc import Iterable
from dataclasses import dataclass
from typing import Protocol

from uk_sponsor_search.sponsor import Sponsor


@dataclass(frozen=True)
class SponsorRecord:
    id: int
    name: str
    town: str
    county: str
    rating: str
    route: str


class SponsorRepository(Protocol):
    def add(self, sponsor: Sponsor) -> SponsorRecord: ...

    def add_many(self, sponsors: Iterable[Sponsor]) -> int: ...
