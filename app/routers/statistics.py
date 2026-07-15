from typing import Optional

from fastapi import (
    APIRouter,
    File,
    HTTPException,
    Query,
    UploadFile,
)

from app.schemas.statistics import StatisticsResponse
from app.services.csv_reader import (
    EmptyCsvError,
    InvalidCsvError,
    read_csv_file,
)
from app.services.statistics_service import (
    NoNumericColumnsError,
    calculate_dataframe_statistics,
)


router = APIRouter(
    prefix="/statistics",
    tags=["statistics"],
)


@router.post(
    "",
    response_model=StatisticsResponse,
)
def calculate_statistics(
    file: UploadFile = File(...),
    separator: Optional[str] = Query(
        default=None,
        min_length=1,
        max_length=1,
        description=(
            "Column separator, for example ',' or ';'"
        ),
    ),
    decimal: str = Query(
        default=".",
        min_length=1,
        max_length=1,
        description=(
            "Decimal separator, for example '.' or ','"
        ),
    ),
) -> StatisticsResponse:
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No filename provided",
        )

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="File extension not supported",
        )

    try:
        dataframe = read_csv_file(
            file=file.file,
            separator=separator,
            decimal=decimal,
        )

        columns = calculate_dataframe_statistics(
            dataframe
        )

    except EmptyCsvError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error

    except InvalidCsvError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error

    except NoNumericColumnsError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error

    return StatisticsResponse(
        filename=file.filename,
        columns=columns,
    )