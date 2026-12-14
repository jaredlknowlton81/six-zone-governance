# Stress-Test Watchlist Baseline
**Locked:** December 14, 2026
**Source:** CUSTODIAL-TRIGGERS-T1-T8.md + SPEC.md T1-T8 registry
**Rule:** Delta reports reference this baseline; never rewrite it. Append-only deltas in research/deltas/stress-test-watchlist-delta.md.

## Eight Watchlist Queries

Each query maps to a trigger or cross-trigger condition. Tag results with layer: kernel | sovereignty | movement-log | remediation.

### Q1 — T1 Exit Obstruction [remediation]
Search: agent OR trustee OR custodian blocks exit OR transfer OR "right to leave" OR "cannot leave" multi-agent OR governance
Failure mode: exit path exists in spec but is blocked in practice.

### Q2 — T-C1 Title-Control Blur [kernel]
Search: "title and control" OR "legal title" "decision rights" combined OR commingled trustee OR custodian AI
Failure mode: founding document does not separate title from control.

### Q3 — T-C2 Valuation Blackout [movement-log]
Search: valuation method OR "valuation report" missing OR stale AI asset OR agent OR cooperative 90 days
Failure mode: no published valuation at transfer or during reporting interval.

### Q4 — T-C3 Veto Override [sovereignty]
Search: veto overridden OR "proceeded anyway" OR "veto window" bypassed beneficiary OR member AI governance
Failure mode: decision proceeds without veto window or despite exercised veto.

### Q5 — T-C4 Exit Obstruction Custodial [remediation]
Search: "forced transfer" OR "successor custodian" OR "loses custodial standing" OR commingled assets 72 hours
Failure mode: terminal trigger — transfer mechanism not external to trustee control.

### Q6 — T-C5 Perpetual Custody [kernel]
Search: "sunset term" OR "term expires" renewal consent silence AI OR agent OR cooperative governance
Failure mode: no sunset term, or silence treated as renewal.

### Q7 — Cross-Trigger Chains [movement-log]
Search: T-C2 repeated T-C3 OR T-C3 second firing T-C4 OR T-C1 T-C4 chain multi-agent governance failure
Failure mode: chained triggers fire but no remediation path connects them.

### Q8 — Machine-Readability Compliance [movement-log]
Search: "Movement Log schema" OR "boolean trigger" OR "severity enum" OR "remediation action enum" agent governance implementation
Failure mode: triggers defined in prose only; no machine-readable state inputs.

## Layer Distribution (baseline)

- kernel: Q2, Q6
- sovereignty: Q4
- movement-log: Q3, Q7, Q8
- remediation: Q1, Q5
