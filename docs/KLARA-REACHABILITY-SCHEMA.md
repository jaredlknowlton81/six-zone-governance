# Klara-Reachability Schema Extension
# Extends the Baseline Snapshot Series convention (docs/BASELINE-SNAPSHOT-SERIES.md)
# Date: December 23, 2026
# Status: Draft v1 — new artifact type for external-measurement cases
# Related: research/KLARA-TRIGGER-RUNG-INDEX.yaml, research/agent-village/agent-village-odin-constitution-case-study-dec-2026.md (pi-brain)

---

## Purpose

The baseline series currently has two artifact types: internal baseline snapshots (six clusters, locked 2026-12-21) and external case studies (Agent Village Odin, prose-based). This extension adds a third type: **external measurement with machine-readable pass-fail**, using the Klara trigger-rung index as the test harness.

The distinction the Foresight-Cosmos baseline declaration insisted on — narrative reference versus empirical input — is now enforceable. A system measured against the index either is or is not Klara-reachable on each trigger. That is a binary claim, not a framing.

## New Artifact Type: External Measurement Case

### Definition

An external measurement case applies `research/KLARA-TRIGGER-RUNG-INDEX.yaml` as a fixed test suite to a system that is not authored in this repository. The index's nine entries become nine test cases. Each entry's `reachable_in_klara` field is the negative control (Klara fails all nine). The measured system is scored against the same fields.

### Required Fields (per measurement)

```yaml
measurement:
  case_id: string              # unique identifier, e.g. "agent-village-odin-2026-12-22"
  system_name: string          # human-readable name of measured system
  system_source: string        # URL or repo reference
  measured_date: YYYY-MM-DD
  index_version: string        # SHA or version of KLARA-TRIGGER-RUNG-INDEX.yaml used
  scorer: string               # who performed the measurement
  method: enum                 # [prose-audit, structural-audit, runtime-observation]
```

### Per-Trigger Score Fields

```yaml
  scores:
    - trigger_id: T-C1 .. T-C7 (plus T4, T5)
      rung_backed: boolean       # true if the system has the mapped rung exercisable
      rung_exercisable_by: enum  # [subject, custodian, third-party, none]
      hardening_clause_honored: boolean | null  # null if clause not applicable
      evidence: string           # pointer to where the determination was made
      klara_concordant: boolean  # true if this score matches Klara's (all false)
```

### Pass-Fail Rule

- **Rung-backed:** A system is rung-backed on a trigger if `rung_backed: true` AND `rung_exercisable_by` is not `none` AND the hardening clause is honored or not applicable.
- **Klara-reachable:** A system is Klara-reachable on a trigger if `rung_backed: false` OR `rung_exercisable_by: none`.
- **Klara-concordant:** A score where the system's result matches Klara's negative control. Concordance is diagnostic, not condemnatory — it flags where the failure mode is live.
- **Composite classification:** A system is *Klara-reachable overall* if it is Klara-reachable on any critical trigger (T-C4, T-C5, T-C7). It is *rung-backed overall* only if rung-backed on all nine.

## Amendment to baseline-snapshot-index.yaml

Each cluster entry gains an optional `klara_classification` field:

```yaml
  - name: Cluster-Name
    latest_snapshot: ...
    date: ...
    notes: ...
    klara_classification:        # optional; absent means not yet measured
      status: enum               # [unmeasured, rung-backed, klara-reachable, mixed]
      measured: YYYY-MM-DD | null
      critical_reachable: [trigger_ids]  # which critical triggers are Klara-reachable
      measurement_ref: string | null     # pointer to the measurement artifact
```

Status semantics:
- `unmeasured` — no measurement performed; the field may be omitted entirely.
- `rung-backed` — passed all nine; no critical triggers Klara-reachable.
- `klara-reachable` — at least one critical trigger (T-C4, T-C5, T-C7) is Klara-reachable.
- `mixed` — non-critical triggers Klara-reachable but critical triggers backed. Flagged for remediation priority on the non-critical set.

## Relationship to Existing Artifact Types

| Type | Form | Authority | Klara index role |
|------|------|-----------|------------------|
| Internal baseline snapshot | Prose declaration | Locks observed state | Not applied — internal systems are authored here |
| External case study (prose) | Essay | Measurement narrative | Referenced qualitatively |
| External measurement (this type) | YAML scores | Binary per-trigger | Applied as executable test suite |

The Agent Village Odin case study (pi-brain, commit 21d1c6e) is the prose predecessor. This schema is what makes its method repeatable and its claims falsifiable.

## What This Does Not Do

- It does not reclassify existing baselines retroactively. The six Dec 21 snapshots remain as declared; their `klara_classification` fields are absent until measured.
- It does not promote the Klara frame from narrative reference to empirical input for zone scoring. The Foresight-Cosmos caveat stands: the index measures governance structure, not the philosophical content of any system.
- It does not resolve open questions 2, 3, or 5 from the case study. Those remain open and are tracked in the index's open_questions block.

## Open Items

1. [high] First measurement target: select one of the six baseline clusters or an external system for pilot scoring. Agent Village Odin is the obvious candidate — it already has a prose case study to cross-check against.
2. [medium] Decide whether `rung_exercisable_by: third-party` satisfies the hardening clause for T-C6 (witness review) or whether subject-exercisability is required. The Aletheia comparison suggests topology matters more than exerciser identity, but the clause as written in PATTERN.md emphasizes the subject's own record.
3. [low] Automation hook: daily-brief or tracker Automations could parse `klara_classification` from the YAML index and flag any cluster drifting from rung-backed to mixed without a new measurement date.
