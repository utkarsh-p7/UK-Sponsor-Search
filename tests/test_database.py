import psycopg

from uk_sponsor_search.settings import Settings


def test_database_answers_a_simple_query() -> None:
    settings: Settings = Settings()

    with psycopg.connect(settings.database_url.get_secret_value()) as connection:
        row: tuple[int] | None = connection.execute("SELECT 1").fetchone()

    assert row == (1,)
