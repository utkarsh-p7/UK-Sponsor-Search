from dataclasses import FrozenInstanceError

import psycopg
import pytest

from uk_sponsor_search.postgres_sponsor_repository import PostgresSponsorRepository
from uk_sponsor_search.sponsor import Sponsor
from uk_sponsor_search.sponsor_repository import SponsorRecord, SponsorRepository

ACME: Sponsor = Sponsor(
    name="Acme Ltd",
    town="London",
    county="",
    rating="Worker (A rating)",
    route="Skilled Worker",
)


def test_add_returns_the_saved_sponsor_with_an_id(
    migrated_connection: psycopg.Connection,
) -> None:
    repository: SponsorRepository = PostgresSponsorRepository(migrated_connection)

    record: SponsorRecord = repository.add(ACME)

    assert record.id > 0
    assert record == SponsorRecord(
        id=record.id,
        name="Acme Ltd",
        town="London",
        county="",
        rating="Worker (A rating)",
        route="Skilled Worker",
    )


def test_saved_record_cannot_be_changed(migrated_connection: psycopg.Connection) -> None:
    repository: SponsorRepository = PostgresSponsorRepository(migrated_connection)
    record: SponsorRecord = repository.add(ACME)

    with pytest.raises(FrozenInstanceError):
        record.name = "Changed Ltd"  # type: ignore[misc]


def test_add_many_saves_every_sponsor_and_returns_the_count(
    migrated_connection: psycopg.Connection,
) -> None:
    repository: SponsorRepository = PostgresSponsorRepository(migrated_connection)
    names: list[str] = ["Acme Ltd", "Beta Ltd", "Gamma Ltd"]
    sponsors = (ACME.model_copy(update={"name": name}) for name in names)  # a generator

    saved: int = repository.add_many(sponsors)

    rows: list[tuple[str]] = migrated_connection.execute(
        "SELECT name FROM sponsors ORDER BY id"
    ).fetchall()
    assert saved == 3
    assert rows == [("Acme Ltd",), ("Beta Ltd",), ("Gamma Ltd",)]
