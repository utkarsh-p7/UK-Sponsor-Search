from pathlib import Path

from uk_sponsor_search.sponsor import Sponsor
from uk_sponsor_search.sponsor_csv_reader import SponsorCsvReader

FIXTURE: Path = Path(__file__).parent / "fixtures" / "sponsors.csv"


def test_reader_yields_valid_rows() -> None:
    with FIXTURE.open(encoding="utf-8", newline="") as file:
        sponsors: list[Sponsor] = list(SponsorCsvReader(file))

    assert len(sponsors) == 8
    assert sponsors[0] == Sponsor(
        name="Example Alpha Ltd",
        town="Manchester",
        county="Greater Manchester",
        rating="Worker (A rating)",
        route="Skilled Worker",
    )
    assert sponsors[2].name == "Example Gamma, Sons & Co"


def test_reader_counts_rejected_rows() -> None:
    with FIXTURE.open(encoding="utf-8", newline="") as file:
        reader: SponsorCsvReader = SponsorCsvReader(file)
        list(reader)

    assert reader.rejected == 2


def test_reader_keeps_the_reason_for_each_reject() -> None:
    with FIXTURE.open(encoding="utf-8", newline="") as file:
        reader: SponsorCsvReader = SponsorCsvReader(file)
        list(reader)

    assert reader.reasons == [
        "line 5: name: String should have at least 1 character",
        (
            "line 8: county: Input should be a valid string; "
            "rating: Input should be a valid string; "
            "route: Input should be a valid string"
        ),
    ]
