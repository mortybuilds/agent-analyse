from __future__ import annotations

from collections import OrderedDict
from dataclasses import dataclass

from .data_loader import PriceBar


@dataclass(frozen=True)
class MarketSnapshot:
    latest_close: float
    monthly_m5: float
    monthly_m20: float
    momentum_20d: float
    max_drawdown_60d: float
    regime: str


def moving_average(values: list[float], window: int) -> float:
    if window <= 0:
        raise ValueError("window 必须大于 0")
    if len(values) < window:
        raise ValueError(f"至少需要 {window} 个数据点")
    return sum(values[-window:]) / window


def momentum(values: list[float], window: int) -> float:
    if len(values) <= window:
        raise ValueError(f"至少需要 {window + 1} 个数据点")
    previous = values[-window - 1]
    if previous == 0:
        raise ValueError("历史价格不能为 0")
    return (values[-1] / previous) - 1


def max_drawdown(values: list[float]) -> float:
    if not values:
        raise ValueError("values 不能为空")
    peak = values[0]
    worst = 0.0
    for value in values:
        peak = max(peak, value)
        if peak:
            worst = min(worst, value / peak - 1)
    return worst


def monthly_closes(bars: list[PriceBar]) -> list[float]:
    months: OrderedDict[str, float] = OrderedDict()
    for bar in bars:
        month_key = bar.trade_date.strftime("%Y-%m")
        months[month_key] = bar.close
    return list(months.values())


def build_market_snapshot(bars: list[PriceBar]) -> MarketSnapshot:
    closes = [bar.close for bar in bars]
    month_closes = monthly_closes(bars)
    m5 = moving_average(month_closes, 5)
    m20 = moving_average(month_closes, 20)
    mom_20d = momentum(closes, 20)
    drawdown_60d = max_drawdown(closes[-60:])
    regime = "偏进攻" if m5 >= m20 and mom_20d >= 0 else "偏防守"
    return MarketSnapshot(
        latest_close=closes[-1],
        monthly_m5=m5,
        monthly_m20=m20,
        momentum_20d=mom_20d,
        max_drawdown_60d=drawdown_60d,
        regime=regime,
    )
