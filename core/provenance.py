from datetime import date
from typing import Literal
from pydantic import BaseModel, Field

class Provenance(BaseModel):
    name: str = Field(min_length=1)
    source: str = Field(min_length=1)
    licence: str = Field(min_length=1)
    collected_on: date
    data_tier: Literal["synthetic", "aggregate", "approved", "consented_survey"]
