from fastapi import FastAPI

from app.config import settings
from app.modules.monthly_report import router as monthly_report_router


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name)
    app.include_router(monthly_report_router, prefix="/api")

    @app.get("/health", tags=["health"])
    def health_check() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
