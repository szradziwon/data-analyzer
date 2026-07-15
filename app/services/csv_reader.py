from typing import BinaryIO, Optional

import pandas as pd
from pandas.errors import EmptyDataError, ParserError


class CsvReadError(Exception):
    """Error raised when reading CSV fails."""


class EmptyCsvError(CsvReadError):
    """Error raised when reading empty CSV file."""

class InvalidCsvError(CsvReadError):
    """Error raised when reading invalid CSV file."""

def read_csv_file(
    file: BinaryIO,
    separator: Optional[str] = None,
    decimal: str = ".",
) -> pd.DataFrame:
    read_options: dict[str, object] = {
        "decimal": decimal,
    }

    if separator is None:
        read_options["sep"] = None
        read_options["engine"] = "python"
    else:
        read_options["sep"] = separator

    try:
        return pd.read_csv(
            file,
            **read_options,
        )

    except EmptyDataError as error:
        raise EmptyCsvError(
            "CSV file is empty"
        ) from error

    except (ParserError, UnicodeError) as error:
        raise InvalidCsvError(
            "Server cannot parse CSV file"
        ) from error

    except Exception as error:
        raise InvalidCsvError(
            f"Cannot read CSV file: {error}"
        ) from error