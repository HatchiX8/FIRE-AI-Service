from fastapi import APIRouter, Depends, Header, HTTPException, status

from app.config import settings
from app.modules.monthly_report.schemas import (
    MonthlyReportHealthResponse,
    MonthlyReportRequest,
    MonthlyReportResponse,
)
from app.modules.monthly_report.service import (
    create_monthly_report_analysis,
    get_monthly_report_health,
)


router = APIRouter(tags=["monthly_reports"])


def verify_monthly_report_api_key(
    x_api_key: str | None = Header(default=None, alias="X-API-KEY"),
) -> None:
    if x_api_key != settings.monthly_report_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
        )


@router.get("/monthly-reports/health", response_model=MonthlyReportHealthResponse)
def monthly_report_health() -> MonthlyReportHealthResponse:
    return get_monthly_report_health()


@router.post("/monthly-report", response_model=MonthlyReportResponse)
def create_monthly_report(
    request: MonthlyReportRequest,
    _: None = Depends(verify_monthly_report_api_key),
) -> MonthlyReportResponse:
    return create_monthly_report_analysis(request)
