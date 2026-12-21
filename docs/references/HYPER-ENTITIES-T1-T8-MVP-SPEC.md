# Hyper-Entities T1–T8 Minimum Viable Trigger Specification

**Date:** 2026-12-21  
**Status:** Draft v0.1 — MVP for observed fields only  
**Depends on:** `HYPER-ENTITIES-ARCHITECTURAL-DECISIONS.md` (locked)  
**Related:** `HYPER-ENTITIES-AXIS-NORMALIZATION-SPEC.md` (v0.3), `HYPER-ENTITIES-SIX-ZONE-CROSSWALK.md`

---

## Purpose

Define the lightest viable event-and-escalation architecture that can operate on the fields actually present in curated.json. This is not a second scoring system. It detects changes, preserves provenance, flags threshold crossings on available data, and routes unresolved high-consequence questions to human review.

Unknown Stage 2 dimensions remain visible as unknowns. They never become silent zeros or automatic triggers.

---

## Available Observables (Current Extraction)

| Observable | Type | Notes |
|------------|------|-------|
| d/acc total | Numeric aggregate | Sum of Democratic + Decentralized + Defensive + Differential components (if components retained) |
| d/acc components | Numeric (if present) | Democratic, Decentralized, Defensive, Differential |
| transformative | Integer 0–5 | |
| composite | Numeric | d/acc total + transformative |
| Tier classification | Categorical | Tier One / Tier Two |
| Thematic cluster | Categorical | One of 12 groups |
| Evidence quotes | Text + location | From Stage 5 extraction |
| Schema / extraction version | Identifier | Pinned commit + any future version tags |

**Not available:** Governance Lag, Irreversibility, Misuse Asymmetry, Power Concentration, Path Dependency, Narrative Lock-In, Externality Magnitude, nine-axis Stage 1 scores.

---

## Trigger Tiers (MVP)

Tiers are ordered by consequence and review urgency. Each trigger must declare the exact field(s), the threshold or change condition, required evidence, and the review authority.

### T1 — Classification Change

**Fires when:** An entity’s Tier classification changes (Tier Two → Tier One or reverse) between extraction versions.

**Required evidence:** Before/after classification, composite scores, extraction version identifiers.

**Review:** Automatic log + human acknowledgment within the normal tracker cadence.

### T2 — Composite Threshold Crossing

**Fires when:** Composite score crosses a declared operational threshold (provisional defaults below).

**Provisional thresholds (subject to validation):**
- Rising through 18 (enter elevated watch)
- Rising through 20 (priority review)
- Falling through 15 (demotion candidate)

**Required evidence:** Prior and current composite, component breakdown if available, extraction version.

**Review:** Human review of the score change and any accompanying narrative shift.

### T3 — Transformative Step-Change

**Fires when:** Transformative score increases by ≥2 points, or reaches 5, between versions.

**Required evidence:** Prior and current transformative values, supporting quotes if present.

**Review:** Human assessment of whether the increase reflects genuine scope expansion or scoring drift.

### T4 — d/acc Component Asymmetry (if components available)

**Fires when:** One d/acc component is ≥2 points higher than the others, or Democratic is high while Defensive is low (or similar declared patterns).

**Required evidence:** Full component vector, historical component values if any.

**Review:** Values-bias / capture-risk review. If components are not available, this tier is dormant.

### T5 — Missing Critical Evidence

**Fires when:** A Tier One entity has no (or only low-confidence) evidence quotes for a dimension that would be material to its risk profile, or when a recovered Stage 2 dimension is marked `absent` after an attempted recovery.

**Required evidence:** Evidence inventory status, recovery attempt log.

**Review:** Evidence-gap prioritization. Does not invent scores.

### T6 — Schema or Provenance Break

**Fires when:** A comparison is requested across incompatible schema versions, or provenance metadata is incomplete for a score being used in an escalation.

**Required evidence:** Schema version identifiers, missing provenance fields.

**Review:** Blocks the comparison or escalation until provenance is restored or the incompatibility is explicitly accepted.

### T7 — Recovered High-Consequence Dimension

**Fires when:** A Stage 2 dimension is successfully recovered (quote-supported) and its value meets a declared high-consequence threshold (e.g., Governance Lag or Irreversibility at high severity).

**Required evidence:** Full recovery package (quote, location, rationale, confidence, reviewer, version).

**Review:** Immediate human review. The recovery itself does not auto-execute mitigation; it creates a decision point.

### T8 — Unresolved High-Consequence Question

**Fires when:** A human reviewer or automated rule marks a question as high-consequence and unresolved after the normal review window (e.g., “Does this entity’s trajectory require a right-to-leave or slowdown mechanism?”).

**Required evidence:** Question statement, prior review notes, related scores and evidence status.

**Review:** Escalates to the highest available human authority defined for the system. Explicitly outside automated resolution.

---

## Non-Triggers (Explicit)

- Absence of a Stage 2 dimension is **not** a trigger for action; it is a trigger for evidence recovery or explicit acknowledgment of unknown (T5).
- Aggregate d/acc high scores alone do not fire catastrophic tiers.
- Cluster membership alone does not fire any tier.
- Methodology-described scores that are not present in the data do not fire any tier.

---

## Provenance and Versioning Requirements

Every trigger event must record:

- Entity identifier
- Trigger tier and exact condition that fired
- Field values (before/after where applicable)
- Extraction / schema version(s)
- Evidence references
- Timestamp
- Review status and reviewer (when human review occurs)

Historical observed records are immutable. New assessments (including recovered Stage 2 values) are new versioned objects.

---

## Review Authority (MVP)

| Tier | Initial handling | Escalation path |
|------|------------------|-----------------|
| T1–T3 | Tracker log + scheduled human review | Manual raise to T8 if unresolved and high-consequence |
| T4 | Values / capture review | Same |
| T5 | Evidence prioritization queue | Same |
| T6 | Blocks until resolved | Same |
| T7 | Immediate human review | T8 if decision deferred |
| T8 | Highest available human authority | Explicit decision or deferred with recorded rationale |

---

## Open Parameters (Require Explicit Setting Before Operational Use)

1. Exact numeric thresholds for T2 (currently provisional).
2. Whether d/acc components are present in the retained data (gates T4).
3. Review window length for T8.
4. Mapping of “highest available human authority” in the current operating context.
5. Storage format for trigger event log and versioned assessments.

---

## Relationship to Broader T1–T8 Registry

This MVP is the **observed-fields instance** of the Zone 6 trigger registry. When Stage 2 dimensions or nine-axis scores become available under the architectural rules (versioned, evidence-bounded, non-rewriting), new trigger definitions may be added as additional tiers or as enrichments to T7. They do not retroactively alter historical trigger history.

---

*MVP Spec v0.1. Grounded exclusively in fields present after the 2026-12-21 local extraction. Enrichment paths are defined but dormant until evidence and scores exist.*
