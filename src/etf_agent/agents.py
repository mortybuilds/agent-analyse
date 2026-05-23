from __future__ import annotations

from dataclasses import dataclass

from .data_loader import PriceBar
from .indicators import MarketSnapshot, build_market_snapshot


@dataclass(frozen=True)
class AgentMessage:
    agent: str
    summary: str
    confidence: float
    data: dict[str, float | str | bool]


class MarketAnalystAgent:
    name = "MarketAnalystAgent"

    def run(self, bars: list[PriceBar]) -> AgentMessage:
        snapshot = build_market_snapshot(bars)
        trend_text = "月线多头且短期动量为正" if snapshot.regime == "偏进攻" else "月线或短期动量转弱"
        return AgentMessage(
            agent=self.name,
            summary=f"{trend_text}，当前状态判断为{snapshot.regime}。",
            confidence=0.78 if snapshot.regime == "偏进攻" else 0.72,
            data={
                "latest_close": round(snapshot.latest_close, 4),
                "monthly_m5": round(snapshot.monthly_m5, 4),
                "monthly_m20": round(snapshot.monthly_m20, 4),
                "momentum_20d": round(snapshot.momentum_20d, 4),
                "max_drawdown_60d": round(snapshot.max_drawdown_60d, 4),
                "regime": snapshot.regime,
            },
        )


class RiskGuardAgent:
    name = "RiskGuardAgent"

    def run(self, market_message: AgentMessage) -> AgentMessage:
        drawdown = float(market_message.data["max_drawdown_60d"])
        regime = str(market_message.data["regime"])
        risk_alert = drawdown <= -0.08 or regime == "偏防守"
        position_ratio = 0.35 if risk_alert else 0.75
        summary = "触发防守规则，建议降低仓位并等待确认信号。" if risk_alert else "未触发主要风控阈值，可保持中高仓位跟踪。"
        return AgentMessage(
            agent=self.name,
            summary=summary,
            confidence=0.82,
            data={
                "risk_alert": risk_alert,
                "suggested_position_ratio": position_ratio,
                "risk_reason": "60日回撤或趋势状态触发" if risk_alert else "趋势与回撤均在可接受范围",
            },
        )


class PlanWriterAgent:
    name = "PlanWriterAgent"

    def run(self, market_message: AgentMessage, risk_message: AgentMessage) -> AgentMessage:
        regime = str(market_message.data["regime"])
        position_ratio = float(risk_message.data["suggested_position_ratio"])
        action = "分批观察买入" if regime == "偏进攻" and position_ratio >= 0.7 else "轻仓观察"
        plan = (
            f"今日计划：{action}。市场状态为{regime}，建议仓位约{position_ratio:.0%}；"
            f"若后续月线 M5 继续高于 M20 且 20 日动量维持为正，可逐步提高仓位；"
            f"若回撤扩大或趋势转弱，则优先保留现金并复盘信号。"
        )
        return AgentMessage(
            agent=self.name,
            summary=plan,
            confidence=0.8,
            data={"action": action, "plan": plan},
        )


def run_agents(bars: list[PriceBar]) -> list[AgentMessage]:
    market = MarketAnalystAgent().run(bars)
    risk = RiskGuardAgent().run(market)
    plan = PlanWriterAgent().run(market, risk)
    return [market, risk, plan]
