import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers.statistics import router as statistics_router


def create_application() -> FastAPI:
    application = FastAPI(
        title="CSV Data Analyzer",
        version="1.0.0",
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(
        statistics_router
    )

    return application


app = create_application()


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "CSV Data Analyzer is running"
    }


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )