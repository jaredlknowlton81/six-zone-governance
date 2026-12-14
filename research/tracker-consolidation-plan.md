# Tracker Consolidation Plan
**Date:** December 14, 2026
**Status:** Steps 1-5 scaffolded. Combined gather prompt ready to paste. Blocked on Automations rate limit reset.
**Target automation:** governance-stack-weekly (Mondays 09:00 America/Los_Angeles)
**Replaces:** Edge City, Agent Village spec, Andor exit-first, Terrenity, stress-test watchlist (five separate Monday runs)

## Steps

1. **Inventory** — Five Monday automations identified across Edge City/Agent Village, six-zone spec, Andor exit-first, Terrenity, stress-test watchlist. Each produces independent delta reports with overlapping source domains.
2. **Shared gather design** — One pass, five feed groups, cross-layer tagging. Eliminates duplicate fetches of edgecity.live, the six-zone repo, and research domains.
3. **Layer-tagging rules** — Every stress-test item tagged with layer (kernel, sovereignty, movement log, remediation). Cross-layer hits from feeds 1-4 surface naturally. Quiet layers noted as quiet; absence is data.
4. **Delta filing convention** — Append-only delta files under research/deltas/ with date stamps. Baselines locked; never rewritten.
5. **Synthesis section** — Standing Andor test: combine sociocratic consent, nonviolent communication, multi-agent dialogue protocol into one testable claim about T1 exit-obstruction without Dispossessed failure mode. Scored supported/contradicted/inconclusive per week.
6. **Verification** — Run combined prompt for two consecutive Mondays. Confirm all four delta composers produce valid output from the single gather log.
7. **Decommission** — Disable or delete the five individual Monday automations only after step 6 passes.

## Open Items

- Automations service 404s on this repo from current session; rate limit reset pending before automation creation.
- Per-tracker fallback queries defined in the combined gather prompt for partial gather failures.
- Stress-test watchlist's automation-prompt-pending.md is superseded for the gather phase; its delta-report format is preserved in the baseline.

## File Map

- research/governance-stack-gather-prompt.md — combined weekly prompt (paste target)
- research/stress-test-watchlist/baseline-dec-2026.md — locked baseline, eight queries
- research/stress-test-watchlist/automation-prompt-pending.md — superseded notice
- research/deltas/ — four append-only delta files, one per consumer tracker
