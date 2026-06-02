import os

from dotenv import load_dotenv
from pydantic import BaseModel, Field


load_dotenv()


class Settings(BaseModel):
    app_name: str = Field(default="FIRE AI Service")
    host: str = Field(default="127.0.0.1")
    port: int = Field(default=8000)
    monthly_report_api_key: str = Field(default="xxxxx")


settings = Settings(
    app_name=os.getenv("APP_NAME", "FIRE AI Service"),
    host=os.getenv("APP_HOST", "127.0.0.1"),
    port=int(os.getenv("APP_PORT", "8000")),
    monthly_report_api_key=os.getenv("MONTHLY_REPORT_API_KEY", "xxxxx"),
)
