from __future__ import annotations

import argparse
from pathlib import Path

from .orchestrator import run_workflow


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the ETF multi-agent workflow demo.")
    parser.add_argument(
        "--data",
        default="examples/sample_etf_prices.csv",
        help="Path to a UTF-8 CSV file with date, close, high, low columns.",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    result = run_workflow(Path(args.data))
    print(f"读取行情: {result['input_rows']} 行")
    print("Agent 工作流:")
    for message in result["agents"]:
        print(f"- {message['agent']}: {message['summary']}")
        print(f"  confidence={message['confidence']}, data={message['data']}")
    print("最终交易计划:")
    print(result["final_plan"])


if __name__ == "__main__":
    main()
