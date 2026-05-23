# A 股 ETF 防守型轮动 Agent Demo

这是一个用于展示 AI Agent 工作流能力的轻量项目。它读取 ETF 日线样例数据，通过多 Agent 协作完成市场状态判断、风险检查和中文交易计划生成。项目不连接真实交易接口，仅用于策略研究、Agent 流程验证和申请材料证明。

## 解决的核心痛点

个人做 ETF 复盘时，常见问题是指标散落在不同脚本里、风险规则依赖人工判断、交易计划难以复盘。本项目把这些步骤拆成可审计的 Agent 流水线：每个 Agent 只负责一个明确职责，并把中间结论结构化输出。

## 核心逻辑流

1. `MarketAnalystAgent` 读取行情并计算月线 M5/M20、20 日动量、60 日最大回撤，判断市场处于偏进攻还是偏防守状态。
2. `RiskGuardAgent` 接收市场判断，检查回撤和趋势冲突，给出建议仓位与风险原因。
3. `PlanWriterAgent` 汇总前两个 Agent 的结论，生成中文交易计划和后续观察条件。
4. `orchestrator` 负责串联完整链路，CLI 输出每一步的摘要、置信度和结构化数据。

## 快速运行

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -e .[dev]
.venv/Scripts/python -m pytest
.venv/Scripts/python -m etf_agent.cli --data examples/sample_etf_prices.csv
```

如果不创建虚拟环境，也可以在已有 Python 环境中运行：

```bash
python -m pip install -e .[dev]
python -m pytest
python -m etf_agent.cli --data examples/sample_etf_prices.csv
```

## 示例输出

```text
读取行情: 644 行
Agent 工作流:
- MarketAnalystAgent: 月线多头且短期动量为正，当前状态判断为偏进攻。
- RiskGuardAgent: 未触发主要风控阈值，可保持中高仓位跟踪。
- PlanWriterAgent: 今日计划：分批观察买入...
最终交易计划:
今日计划：分批观察买入。市场状态为偏进攻...
```

## 申请材料建议

- 第 04 题：复制 `docs/application_text.md` 中的内容，再按你的真实情况微调。
- 第 05 题：上传终端运行截图，截图里最好包含 `pytest` 通过结果和 `etf_agent.cli` 输出。
- 如果你把项目推到 GitHub，可以额外提交 GitHub 仓库链接。

## 免责声明

本项目只是 Agent 工作流演示，不构成投资建议，也不会自动下单。
