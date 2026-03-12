# Pack: Trading Systems

## Purpose

The Trading pack extends ProjectOS for systems that execute, simulate, or analyze financial trades. It enforces the discipline required when code directly controls capital, where a single undetected bug, stale data feed, or misconfigured parameter can cause immediate and irreversible financial loss.

## What This Pack Adds

- **Backtest truth enforcement** — Rules requiring that all backtested strategies carry explicit truth records documenting data quality, lookahead bias checks, survivorship bias handling, and out-of-sample validation status.
- **Stale data detection** — Mandatory staleness checks on market data feeds, reference data, and pricing sources with configurable thresholds and automatic halt triggers.
- **Risk caps and position limits** — Framework for declaring and enforcing maximum exposure, drawdown limits, position sizing rules, and concentration thresholds at the system level.
- **Kill switches** — Requirements for manual and automatic kill switches that can halt all trading activity immediately, with documented activation criteria and recovery procedures.
- **Live/sim separation** — Strict environmental separation rules ensuring simulated and live execution environments cannot cross-contaminate, with mandatory labeling and gating.
- **Execution approval gates** — Configurable approval workflows for order submission, including size thresholds, new-instrument checks, and off-hours trading controls.
- **Attribution and PnL truth** — Standards for tracking trade attribution, PnL calculation accuracy, and reconciliation against external sources.

## Risk Emphasis

| Risk Area | Concern |
|---|---|
| Backtest integrity | Strategies that appear profitable in backtest due to data errors, lookahead bias, or overfitting but fail in live markets. |
| Stale data | Decisions made on outdated prices, reference data, or signals, leading to mispriced orders or missed risk events. |
| Uncontrolled exposure | Position sizes or aggregate exposure exceeding intended limits due to missing or bypassed risk checks. |
| Sim/live confusion | Simulated orders accidentally routed to live markets, or live risk assessed using simulated parameters. |
| Runaway execution | Automated systems entering feedback loops or cascading order sequences without human intervention capability. |
| PnL misattribution | Incorrect profit/loss calculations masking real performance, leading to false confidence in strategies. |

## Layers and Docs Most Affected

- **Truth layer** — Backtest truth records, data freshness assertions, PnL reconciliation status, strategy performance truth.
- **Control layer** — Kill switches, approval gates, risk limit enforcement, circuit breakers.
- **Operations layer** — Data feed monitoring, environment separation, deployment procedures for trading systems.
- **Security layer** — API key management for exchanges/brokers, order signing, environment isolation.
- **Architecture layer** — Data pipeline design, execution engine boundaries, risk engine integration.

## Extending the Core

This pack does not fork or replace any core ProjectOS structure. It extends the singular core by:

1. Adding trading-specific truth record templates for backtest results, data freshness, strategy status, and PnL reconciliation.
2. Introducing risk-cap and kill-switch primitives that integrate with the core control layer.
3. Providing environment-separation rules that extend the core architecture layer's boundary definitions.
4. Defining domain-specific failure modes for trading systems (flash crashes, fat-finger errors, feed outages) that integrate with the standard failure mode vocabulary.
5. Contributing observability hooks for order flow, fill rates, slippage, latency, and exposure metrics.

All extensions are additive. Removing this pack returns the project to the base ProjectOS operating model with no structural damage.
