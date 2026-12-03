import pytest
from pydantic import ValidationError

from uk_sponsor_search.settings import Settings

EXAMPLE_URL: str = "postgresql://app:example-password@localhost:5432/sponsors"


def test_settings_read_database_url_from_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", EXAMPLE_URL)

    settings: Settings = Settings()

    assert settings.database_url.get_secret_value() == EXAMPLE_URL


def test_settings_hide_database_url_when_printed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", EXAMPLE_URL)

    settings: Settings = Settings()

    assert "example-password" not in repr(settings)
    assert "example-password" not in str(settings.database_url)


def test_settings_fail_when_database_url_is_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DATABASE_URL", raising=False)

    with pytest.raises(ValidationError):
        Settings(_env_file=None)
