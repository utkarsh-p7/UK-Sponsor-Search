from pathlib import Path

import psycopg


def apply_migrations(connection: psycopg.Connection, folder: Path) -> None:
    connection.execute(
        "CREATE TABLE IF NOT EXISTS schema_migrations (filename text PRIMARY KEY)"
    )
    for sql_file in sorted(folder.glob("*.sql")):
        already_applied = connection.execute(
            "SELECT 1 FROM schema_migrations WHERE filename = %s", (sql_file.name,)
        ).fetchone()
        if already_applied is None:
            connection.execute(sql_file.read_bytes())
            connection.execute(
                "INSERT INTO schema_migrations (filename) VALUES (%s)", (sql_file.name,)
            )
