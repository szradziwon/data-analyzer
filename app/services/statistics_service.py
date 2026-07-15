from math import isfinite
from typing import Optional

import numpy as np
import pandas as pd

from app.schemas.statistics import ColumnStatistics


class NoNumericColumnsError(Exception):
    """Plik nie zawiera kolumn numerycznych."""


def serialize_number(value: object) -> Optional[float]:
    if pd.isna(value):
        return None

    number = float(value)

    if not isfinite(number):
        return None

    return number


def calculate_column_statistics(
    series: pd.Series,
) -> ColumnStatistics:
    cleaned_series = (
        series
        .replace([np.inf, -np.inf], np.nan)
        .dropna()
    )

    sample_size = int(cleaned_series.count())

    if sample_size == 0:
        return ColumnStatistics(
            mean=None,
            standard_deviation=None,
            sample_size=0,
            median=None,
            mode=[],
        )

    modes = [
        float(value)
        for value in cleaned_series.mode(
            dropna=True
        ).tolist()
        if isfinite(float(value))
    ]

    return ColumnStatistics(
        mean=serialize_number(
            cleaned_series.mean()
        ),
        standard_deviation=(
            serialize_number(
                cleaned_series.std(ddof=1)
            )
            if sample_size > 1
            else None
        ),
        sample_size=sample_size,
        median=serialize_number(
            cleaned_series.median()
        ),
        mode=modes,
    )


def calculate_dataframe_statistics(
    dataframe: pd.DataFrame,
) -> dict[str, ColumnStatistics]:
    numeric_dataframe = dataframe.select_dtypes(
        include=[np.number]
    )

    if numeric_dataframe.empty:
        raise NoNumericColumnsError(
            "No numeric data found"
        )

    result: dict[str, ColumnStatistics] = {}

    for column_name in numeric_dataframe.columns:
        result[str(column_name)] = (
            calculate_column_statistics(
                numeric_dataframe[column_name]
            )
        )

    return result