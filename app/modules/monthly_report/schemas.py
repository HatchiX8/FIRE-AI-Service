from pydantic import BaseModel, ConfigDict, Field, model_validator


class MonthlyReportHealthResponse(BaseModel):
    module: str
    status: str


class MonthlyReportSummary(BaseModel):
    total_trades: int = Field(alias="totalTrades")
    realized_profit: float = Field(alias="realizedProfit")
    average_return_percent: float = Field(alias="averageReturnPercent")
    profit_trade_rate: float = Field(alias="profitTradeRate")
    successful_trade_rate: float = Field(alias="successfulTradeRate")
    break_even_trades: int = Field(alias="breakEvenTrades")
    loss_trades: int = Field(alias="lossTrades")
    max_profit_percent: float = Field(alias="maxProfitPercent")
    max_loss_percent: float = Field(alias="maxLossPercent")

    model_config = ConfigDict(populate_by_name=True)


class MonthlyReportTrade(BaseModel):
    stock_name: str = Field(alias="stockName", max_length=30)
    profit_percent: float = Field(alias="profitPercent")
    note: str = Field(max_length=300)

    model_config = ConfigDict(populate_by_name=True)


class MonthlyReportRequest(BaseModel):
    user_id: int = Field(alias="userId")
    period: str = Field(pattern=r"^\d{4}-\d{2}$")
    summary: MonthlyReportSummary
    trades: list[MonthlyReportTrade] = Field(max_length=100)

    model_config = ConfigDict(populate_by_name=True)

    @model_validator(mode="after")
    def validate_total_trades(self) -> "MonthlyReportRequest":
        if self.summary.total_trades != len(self.trades):
            raise ValueError("totalTrades must equal trades length")
        return self


class MonthlyReportResponse(BaseModel):
    content: str
