from pathlib import Path

from etf_agent.orchestrator import run_workflow


DATA_PATH = Path(__file__).resolve().parents[1] / "examples" / "sample_etf_prices.csv"


def test_workflow_returns_three_agent_messages():
    result = run_workflow(DATA_PATH)

    agent_names = [message["agent"] for message in result["agents"]]
    assert agent_names == ["MarketAnalystAgent", "RiskGuardAgent", "PlanWriterAgent"]
    assert "今日计划" in result["final_plan"]


def test_workflow_exposes_auditable_agent_data():
    result = run_workflow(DATA_PATH)
    market_data = result["agents"][0]["data"]
    risk_data = result["agents"][1]["data"]

    assert "monthly_m5" in market_data
    assert "monthly_m20" in market_data
    assert "suggested_position_ratio" in risk_data
