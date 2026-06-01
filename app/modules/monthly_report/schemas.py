from pydantic import BaseModel


class MonthlyReportHealthResponse(BaseModel):
    module: str
    status: str
