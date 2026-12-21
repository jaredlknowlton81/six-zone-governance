# Hyper-Entities Architectural Decisions

**Date:** 2026-12-21  
**Status:** Locked  
**Context:** Post local-extraction reconciliation of methodology vs observed schema  
**Related:** `HYPER-ENTITIES-AXIS-NORMALIZATION-SPEC.md` (v0.3), `HYPER-ENTITIES-SIX-ZONE-CROSSWALK.md`, `HYPER-ENTITIES-T1-T8-MVP-SPEC.md`

---

## Governing Constraint

**Enrichment must never silently rewrite history.**

A recovered Stage 2 score, a future nine-axis score, or a revised rubric creates a new versioned assessment. It does not overwrite the original observed record or make historical comparisons appear more certain than they were at the time of recording.

---

## Decision 1 — Operational Zone 1 Scoring Surface

**Decision:** Adopt the native observed composite (d/acc total + transformative) as the current operational Zone 1 scoring surface.

**Qualifications:**
- Do not rename or reinterpret the composite as the nine-axis Stage 1 score.
- Preserve the nine-axis model as a **contingent enrichment schema**, activated only when its underlying evidence and scoring fields become available.
- Stage 1 18/27 threshold and Tier One curation remain permanently separate mechanisms.

**Rationale:** The architecture must not depend on data that does not exist in the current extraction.

---

## Decision 2 — Stage 2 Recovery Workstream

**Decision:** Defer Stage 2 dimension recovery as a separate, evidence-bounded workstream.

**Rules:**
- Recover a value only where an existing evidence quote **directly** supports a specific Stage 2 dimension.
- No quote → no score.
- Do not infer Governance Lag, Irreversibility, or any other Stage 2 dimension from an entity’s general description or cluster membership.

**Every recovered value must carry:**
- Source quote and location
- Dimension and scoring rationale
- Confidence / evidence-strength designation
- Reviewer and version identifier
- Explicit status: `recovered` | `absent` | `not assessed`

---

## Decision 3 — Values-Bias Audit Framing

**Decision:** Formalize the Democratic-axis concentration as a legitimate audit question. Do not prejudge the result.

**Requirements before conclusions:**
- Establish whether component-level d/acc scores (Democratic, Decentralized, Defensive, Differential) are available, or only aggregate totals.
- If only aggregates are retained, the audit cannot reliably isolate Democratic-axis concentration.

**The audit must distinguish:**
1. Selection effects in Tier One curation
2. Scoring effects within the d/acc rubric
3. Actual thematic concentration in the candidate pool

---

## Decision 4 — T1–T8 Direction

**Decision:** Build the lightest viable T1–T8 system around observed fields as an **event-and-escalation architecture**, not a second scoring system.

**Version 1 must be able to:**
- Detect changes in existing scores and classifications
- Preserve source and scoring provenance
- Flag threshold crossings using explicitly defined, available fields
- Escalate missing or newly recovered evidence for review
- Prevent comparisons across incompatible schema versions
- Route unresolved high-consequence questions for human review

**Unknown Stage 2 dimensions** must remain visible as unknowns. They are never silently converted into triggers or neutral values.

---

## Suggested Execution Sequence

1. Lock the operational scoring contract (this document).
2. Specify the T1–T8 minimum viable trigger contract.
3. Run bounded Stage 2 evidence recovery (quote-supported only).
4. Run the values-bias audit (component-level data permitting).

---

## Resulting Architecture Shape

- **Operational core** grounded in available evidence (native composite + observed d/acc).
- **Enrichment layer** that can grow (nine-axis, Stage 2 dimensions) under strict versioning and evidence rules.
- **Escalation layer** that does not manufacture certainty.

The next concrete artifact is the T1–T8 Minimum Viable Trigger Specification.
