from app.modules.monthly_report.schemas import MonthlyReportHealthResponse


def get_monthly_report_health() -> MonthlyReportHealthResponse:
    return MonthlyReportHealthResponse(module="monthly_report", status="ready")
