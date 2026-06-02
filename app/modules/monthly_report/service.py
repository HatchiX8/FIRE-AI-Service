from app.modules.monthly_report.schemas import (
    MonthlyReportHealthResponse,
    MonthlyReportRequest,
    MonthlyReportResponse,
)

TRADING_RULES = (
    "1. 強攻股跌破大量K低點停損\n"
    "2. 防守股跌破5MA或10MA出場\n"
    "3. 不追求高勝率，追求風報比\n"
    "4. 容許小虧，避免大虧"
)


def get_monthly_report_health() -> MonthlyReportHealthResponse:
    return MonthlyReportHealthResponse(module="monthly_report", status="ready")


def create_monthly_report_analysis(
    request: MonthlyReportRequest,
) -> MonthlyReportResponse:
    summary = request.summary
    trade_lines = [
        f"- {trade.stock_name}: {trade.profit_percent}%（{trade.note}）"
        for trade in request.trades
    ]
    trade_text = "\n".join(trade_lines) if trade_lines else "- 本期未提供交易明細"

    content = (
        f"{request.period} 績效分析\n\n"
        "交易原則：\n"
        f"{TRADING_RULES}\n\n"
        "績效摘要：\n"
        f"- 總交易筆數：{summary.total_trades}\n"
        f"- 已實現損益：{summary.realized_profit}\n"
        f"- 平均回報率：{summary.average_return_percent}%\n"
        f"- 獲利交易率：{summary.profit_trade_rate}%\n"
        f"- 成功交易率：{summary.successful_trade_rate}%\n"
        f"- 損益平衡交易次數：{summary.break_even_trades}\n"
        f"- 虧損交易次數：{summary.loss_trades}\n"
        f"- 最大獲利百分比：{summary.max_profit_percent}%\n"
        f"- 最大虧損百分比：{summary.max_loss_percent}%\n\n"
        "交易明細：\n"
        f"{trade_text}\n\n"
        "初步分析：\n"
        "目前尚未串接 LLM，因此本回應先依照 Node.js 傳入的績效資料與交易原則產生固定格式文字。"
        "後續導入 LLM 後，可將此資料作為 prompt input，產出更完整的績效分析。"
    )

    return MonthlyReportResponse(content=content)
