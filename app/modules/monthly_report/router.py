from fastapi import APIRouter

from app.modules.monthly_report.schemas import MonthlyReportHealthResponse
from app.modules.monthly_report.service import get_monthly_report_health


router = APIRouter(prefix="/monthly-reports", tags=["monthly_reports"])


@router.get("/health", response_model=MonthlyReportHealthResponse)
def monthly_report_health() -> MonthlyReportHealthResponse:
    return get_monthly_report_health()
