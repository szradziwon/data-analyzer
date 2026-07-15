from typing import Optional

from pydantic import BaseModel

class ColumnStatistics(BaseModel):
    mean: Optional[float]
    standard_deviation: Optional[float]
    sample_size: Optional[int]
    median: Optional[float]
    mode: list[float]

class StatisticsResponse(BaseModel):
    filename: str
    columns: dict[str, ColumnStatistics]