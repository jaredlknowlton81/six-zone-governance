# Baseline Snapshot Series — Convention

**Source:** Governance decision, 2026-12-21
**Status:** Active convention for all baseline declarations in this repository

---

## Purpose

Baseline declarations are point-in-time governance records. They are never edited in place. When the audited material changes — new source versions, new decisions, resolved open items, or scope expansion — a new dated snapshot is created rather than mutating the old one. This preserves the audit trail and lets any future reviewer reconstruct exactly what was verified on any given date.

## Naming

`{CLUSTER}-BASELINE-DECLARATION-YYYY-MM-DD.md`

Examples already in repo:
- `HYPER-ENTITIES-BASELINE-DECLARATION-2026-12-21.md`
- `FORESIGHT-COSMOS-BASELINE-DECLARATION-2026-12-21.md`
- `ZONE-7-8-BASELINE-DECLARATION-2026-12-21.md`
- `NOVA-BASELINE-DECLARATION-2026-12-21.md`
- `LIOS-BASELINE-DECLARATION-2026-12-21.md`
- `ELYSIAN-CLEAR-VSA-BASELINE-DECLARATION-2026-12-21.md`

Date is the audit/declaration date in ISO format. Cluster name is uppercase with hyphens, matching the reference material it covers.

## Rules

1. **Immutable snapshots.** A declared baseline file is never modified after its commit. Corrections or updates produce a new file with a new date.
2. **One snapshot per cluster per date.** If two audits of the same cluster happen on the same day, append a letter suffix: `-2026-12-21-a.md`, `-2026-12-21-b.md`.
3. **Template compliance.** Every snapshot follows `BASELINE-DECLARATION-TEMPLATE.md` — purpose, scope, three verified conclusions, locked decisions, tracked open items with severity, disposition line.
4. **Index maintenance.** This file's Snapshot Index below is updated with each new snapshot. The index is the only mutable file in the series convention.
5. **Latest pointer.** The most recent snapshot per cluster is the operative baseline. Older snapshots remain as historical record, not active authority.
6. **Expiration handling.** If a snapshot carries a built-in expiration (e.g., tied to an upcoming RFP or source refresh), the index notes it and the regeneration date is tracked as an open item in that snapshot's tracked list.

## Snapshot Index

| Cluster | Latest Snapshot | Date | Prior Snapshots | Notes |
|---------|----------------|------|-----------------|-------|
| Hyper-Entities | HYPER-ENTITIES-BASELINE-DECLARATION-2026-12-21.md | 2026-12-21 | — | Read-only audit; 5 locked decisions; 7 open items |
| Foresight-Cosmos | FORESIGHT-COSMOS-BASELINE-DECLARATION-2026-12-21.md | 2026-12-21 | — | Classification integrity framing; expires with Jan 2027 Foresight RFP |
| Zone 7/8 | ZONE-7-8-BASELINE-DECLARATION-2026-12-21.md | 2026-12-21 | — | Kernel-property decision locked; research/proposal status preserved; 10 open items |
| Nova | NOVA-BASELINE-DECLARATION-2026-12-21.md | 2026-12-21 | — | All extensions remain proposals; Problem 4 unverified |
| LIOS | LIOS-BASELINE-DECLARATION-2026-12-21.md | 2026-12-21 | — | Candidate implementation only; six-zone remains compliance target |
| Elysian / CLEAR-VSA | ELYSIAN-CLEAR-VSA-BASELINE-DECLARATION-2026-12-21.md | 2026-12-21 | — | Fracture Test pending independent review; CLEAR-VSA classified but unrestructured |

## Operational Maturity Gates

Baseline snapshots measure documentation. The T1 Exit Drill Protocol measures behavior. Both are required for a cluster to count as mature:

- **Documentation gate:** a dated baseline snapshot exists and is current per the index above.
- **Behavioral gate:** `T1-EXIT-DRILL-PROTOCOL.md` has been executed at least once with a clean pass — independent checker confirms termination, audit trail complete, zero false-success states.

This mirrors the Hyper-Entities transfer pattern of maturity-by-demonstration (Experiments A–D as gates): a declared principle that has never been exercised is not yet a demonstrated capability. The drill is the exercise.

Current status: drill protocol committed 2026-12-24 (commit 302ae57). First execution pending — scheduled as the first build milestone for the Sovereign Homestead Compute Node.

## Open Items for the Series Itself

- [x] Decide regeneration trigger for Foresight-Cosmos snapshot — **resolved 2026-12-21:** event-driven, not fixed cadence. Trigger is publication of the January 2027 Foresight RFP (or any material upstream portfolio change). On trigger, generate a new dated snapshot; do not edit the Dec 21 baseline in place. The Dec 21 snapshot's tracked open item on regeneration is satisfied by this rule.
- [x] Decide whether Zone 7/8, Nova, LIOS, Elysian/CLEAR-VSA clusters warrant baselines under this convention — affirmative; all complete as of 2026-12-21.
- [x] Residual clusters (ARC, Baron-Fig, XNODE) assessed 2026-12-21: insufficient volume/depth for independent baselines. ARC folds under Elysian/CLEAR-VSA; Baron-Fig is operational journal tooling; XNODE is simulator integration scaffold. Revisit only if any grows into a multi-document research body.
- [x] Evaluate machine-readable index — **resolved 2026-12-21:** add `docs/baseline-snapshot-index.yaml` as a supplement, not a replacement. Markdown table remains canonical for human review; YAML mirrors it for automation consumption (daily-brief and tracker Automations can parse it without scraping markdown). Schema: cluster, latest_snapshot, date, notes. Updated in the same commit as any index change.
- [ ] Run first T1 Exit Drill execution and record result as the behavioral maturity gate for the Sovereign Node cluster.
