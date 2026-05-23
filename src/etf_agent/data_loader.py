from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class PriceBar:
    trade_date: date
    close: float
    high: float
    low: float


def load_price_bars(path: str | Path) -> list[PriceBar]:
    """Load daily ETF bars from a UTF-8 CSV file."""
    csv_path = Path(path)
    rows: list[PriceBar] = []
    with csv_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        required = {"date", "close", "high", "low"}
        missing = required.difference(reader.fieldnames or [])
        if missing:
            raise ValueError(f"CSV 缺少字段: {', '.join(sorted(missing))}")

        for row in reader:
            rows.append(
                PriceBar(
                    trade_date=date.fromisoformat(row["date"]),
                    close=float(row["close"]),
                    high=float(row["high"]),
                    low=float(row["low"]),
                )
            )

    if len(rows) < 420:
        raise ValueError("至少需要约 20 个月的日线数据才能运行 Agent 工作流")
    return sorted(rows, key=lambda item: item.trade_date)
