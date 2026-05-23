from etf_agent.cli import main


def test_cli_prints_agent_workflow(capsys, monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["etf-agent", "--data", "examples/sample_etf_prices.csv"],
    )

    main()
    output = capsys.readouterr().out

    assert "MarketAnalystAgent" in output
    assert "RiskGuardAgent" in output
    assert "PlanWriterAgent" in output
    assert "最终交易计划" in output
