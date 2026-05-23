from datetime import date, timedelta

import pytest

from etf_agent.data_loader import PriceBar
from etf_agent.indicators import build_market_snapshot, max_drawdown, momentum, moving_average, monthly_closes


def test_moving_average_uses_latest_window():
    assert moving_average([1, 2, 3, 4, 5, 6], 3) == pytest.approx(5.0)


def test_momentum_calculates_relative_change():
    assert momentum([10, 11, 12, 13], 2) == pytest.approx(13 / 11 - 1)


def test_max_drawdown_returns_worst_drop():
    assert max_drawdown([1.0, 1.2, 1.1, 0.9, 1.3]) == pytest.approx(-0.25)


def test_build_market_snapshot_detects_regime():
    bars = []
    start = date(2023, 1, 1)
    price = 1.0
    for index in range(650):
        day = start + timedelta(days=index)
        price *= 1.001
        bars.append(PriceBar(day, price, price * 1.01, price * 0.99))

    snapshot = build_market_snapshot(bars)

    assert len(monthly_closes(bars)) >= 20
    assert snapshot.regime == "偏进攻"
    assert snapshot.monthly_m5 > snapshot.monthly_m20
