from pathlib import Path

import psycopg

from uk_sponsor_search.migrate import apply_migrations

MIGRATIONS_FOLDER: Path = Path(__file__).parent.parent / "migrations"


def test_migrations_create_the_sponsors_table(connection: psycopg.Connection) -> None:
    apply_migrations(connection, MIGRATIONS_FOLDER)

    rows: list[tuple[str]] = connection.execute(
        "SELECT column_name FROM information_schema.columns"
        " WHERE table_name = %s ORDER BY ordinal_position",
        ("sponsors",),
    ).fetchall()

    assert [row[0] for row in rows] == ["id", "name", "town", "county", "rating", "route"]


def test_running_migrations_twice_applies_each_file_once(
    connection: psycopg.Connection,
) -> None:
    apply_migrations(connection, MIGRATIONS_FOLDER)
    apply_migrations(connection, MIGRATIONS_FOLDER)

    rows: list[tuple[str]] = connection.execute(
        "SELECT filename FROM schema_migrations"
    ).fetchall()

    assert rows == [("0001_create_sponsors.sql",)]
