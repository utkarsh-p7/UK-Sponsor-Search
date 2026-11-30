from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints


class Sponsor(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: Annotated[str, StringConstraints(min_length=1)]
    town: str
    county: str
    rating: str
    route: str
