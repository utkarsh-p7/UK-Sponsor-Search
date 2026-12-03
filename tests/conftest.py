from collections.abc import Iterator
from pathlib import Path

import psycopg
import pytest

from uk_sponsor_search.migrate import apply_migrations
from uk_sponsor_search.settings import Settings

MIGRATIONS_FOLDER: Path = Path(__file__).parent.parent / "migrations"


@pytest.fixture
def connection() -> Iterator[psycopg.Connection]:
    settings: Settings = Settings()
    with psycopg.connect(settings.database_url.get_secret_value()) as conn:
        yield conn
        conn.rollback()  # undo everything the test did, so it leaves no trace


@pytest.fixture
def migrated_connection(connection: psycopg.Connection) -> psycopg.Connection:
    apply_migrations(connection, MIGRATIONS_FOLDER)
    return connection
