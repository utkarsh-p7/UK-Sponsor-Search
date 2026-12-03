from collections.abc import Iterable

import psycopg
from psycopg.rows import class_row

from uk_sponsor_search.sponsor import Sponsor
from uk_sponsor_search.sponsor_repository import SponsorRecord


class PostgresSponsorRepository:
    def __init__(self, connection: psycopg.Connection) -> None:
        self._connection = connection

    def add(self, sponsor: Sponsor) -> SponsorRecord:
        with self._connection.cursor(row_factory=class_row(SponsorRecord)) as cursor:
            cursor.execute(
                "INSERT INTO sponsors (name, town, county, rating, route)"
                " VALUES (%s, %s, %s, %s, %s)"
                " RETURNING id, name, town, county, rating, route",
                (sponsor.name, sponsor.town, sponsor.county, sponsor.rating, sponsor.route),
            )
            record: SponsorRecord | None = cursor.fetchone()
        if record is None:
            raise RuntimeError("INSERT returned no row")
        return record

    def add_many(self, sponsors: Iterable[Sponsor]) -> int:
        count: int = 0
        with (
            self._connection.cursor() as cursor,
            cursor.copy("COPY sponsors (name, town, county, rating, route) FROM STDIN") as copy,
        ):
            for sponsor in sponsors:
                copy.write_row(
                    (sponsor.name, sponsor.town, sponsor.county, sponsor.rating, sponsor.route)
                )
                count += 1
        return count
