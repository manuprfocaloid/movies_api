"""Data validation & serialization (same rules as reference)."""

from datetime import datetime

from pydantic import BaseModel, Field, validator  # type: ignore


class Movie(BaseModel):
    ID: int = Field(None, ge=1)
    MOVIENAME: str = Field(..., min_length=1, max_length=150)
    GENRE: str = Field(..., min_length=3, max_length=50)
    YEAROFRELEASE: int = Field(..., ge=1800)
    BUDGET: float = Field(..., gt=0)
    REVENUE: float = Field(..., gt=0)
    DIRECTORNAME: str = Field(..., min_length=1, max_length=150)
    DURATION: float = Field(..., gt=0)
    RATING: str = Field(..., min_length=1, max_length=15)
    PRIMARYLANGUAGE: str = Field(..., min_length=1, max_length=15)
    POSTER: str = Field(..., min_length=1, max_length=15)

    @validator("YEAROFRELEASE")
    def validate_year_of_release(cls, value):
        current_year = datetime.now().year
        if value > current_year:
            raise ValueError(f"YEAROFRELEASE cannot be greater than {current_year}.")
        return value
