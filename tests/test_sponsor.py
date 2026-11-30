import pytest
from pydantic import ValidationError

from uk_sponsor_search.sponsor import Sponsor


def test_good_row_passes() -> None:
    sponsor: Sponsor = Sponsor(
        name="Example Ltd",
        town="Manchester",
        county="Greater Manchester",
        rating="Worker (A rating)",
        route="Skilled Worker",
    )

    assert sponsor.name == "Example Ltd"
    assert sponsor.town == "Manchester"
    assert sponsor.county == "Greater Manchester"
    assert sponsor.rating == "Worker (A rating)"
    assert sponsor.route == "Skilled Worker"


def test_row_with_blank_name_is_rejected_with_a_reason() -> None:
    with pytest.raises(ValidationError) as caught:
        Sponsor(
            name="   ",
            town="Manchester",
            county="Greater Manchester",
            rating="Worker (A rating)",
            route="Skilled Worker",
        )

    reason = caught.value.errors()[0]
    assert reason["loc"] == ("name",)
    assert reason["msg"] == "String should have at least 1 character"


def test_spaces_around_every_field_are_trimmed() -> None:
    sponsor: Sponsor = Sponsor(
        name=" Example Ltd ",
        town=" London ",
        county=" Kent ",
        rating=" Worker (A rating) ",
        route=" Charity Worker ",
    )

    assert sponsor.name == "Example Ltd"
    assert sponsor.town == "London"
    assert sponsor.county == "Kent"
    assert sponsor.rating == "Worker (A rating)"
    assert sponsor.route == "Charity Worker"
