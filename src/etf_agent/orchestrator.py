from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from .agents import run_agents
from .data_loader import load_price_bars


def run_workflow(data_path: str | Path) -> dict[str, object]:
    bars = load_price_bars(data_path)
    messages = run_agents(bars)
    return {
        "input_rows": len(bars),
        "agents": [asdict(message) for message in messages],
        "final_plan": messages[-1].summary,
    }
