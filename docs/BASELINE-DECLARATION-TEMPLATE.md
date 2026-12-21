# Baseline Declaration Template

**Source:** [Cluster or workstream name] governance and evidence audit
**Date:** YYYY-MM-DD
**Status:** Reference baseline — read-only declaration, no file modifications
**Cluster:** [e.g., Hyper-Entities, Foresight-Cosmos, Nova Covenant Kernel]

---

## Purpose

This declaration establishes the YYYY-MM-DD state of the [cluster] reference
documentation as the governance baseline for all subsequent work on this topic.
It records what was verified, what remains open, and the rule that locked
architectural decisions are not to be reopened to resolve implementation gaps.

## Scope

The audit covers internal consistency and reconciliation of the [cluster]
reference documents in this repository. It does not constitute independent
re-verification of any upstream source dataset, methodology, or non-curated
source files. Completeness relative to broader upstream materials remains an
open upstream question.

## Verified Conclusions

### 1. Architectural integrity
[State whether the observed operational structure is the sole authority, and
whether methodology-described elements remain labeled as contingent. Confirm no
silent promotion of methodology into data fields.]

### 2. Zone separation
[State which zones own definitional authority, evidence/provenance, and
operational constraints. Confirm no unauthorized transfer of authority.]

### 3. Evidence discipline
[State whether remaining gaps are acknowledged openly rather than concealed by
premature implementation. Confirm documents refuse to impute missing values or
treat methodology as observation.]

## Locked Decisions (YYYY-MM-DD)

- [Decision 1 — e.g., observed schema is the operational surface.]
- [Decision 2 — e.g., methodology-described framework is not present in observed data.]
- [Decision 3 — e.g., conversion agenda demoted pending evidence.]
- [Add or remove bullets as the cluster requires.]

## Tracked Open Items

These are retained as explicitly tracked work. They must not be resolved by
reopening locked decisions:

1. [Open item — severity: critical/high/medium/low. Gates: X.]
2. [Open item — severity.]
3. [Open item — severity.]

## Disposition

Documentation reconciliation [accepted / accepted with qualifications] as
complete. Outstanding items retained as tracked work. This declaration and the
reconciled reference set constitute the YYYY-MM-DD reference baseline for the
[cluster] cluster.

---

## Usage Notes

- Fill every bracketed placeholder; delete sections that do not apply.
- Keep the three-conclusion structure unless the audit surface genuinely differs.
- Severity ratings for open items: critical (blocks operational use), high
  (gates a named dependency), medium (reproducibility or precision), low
  (hygiene or future work).
- Place the finished declaration at `docs/` root alongside other governance
  artifacts, not inside `docs/references/`.
- Do not modify canonical definitions or reference documents until findings are
  reviewed — this template produces read-only declarations only.
