# Hyper-Entities Normalization Design Review

**Date:** 2026-12-21  
**Status:** Architectural input — still binding  
**Scope:** Mathematical defensibility, conceptual coherence, statistical meaning, constitutional safety of any axis normalization system  
**Related:** `HYPER-ENTITIES-AXIS-NORMALIZATION-SPEC.md` (now v0.3)

---

## Post-Extraction Note (2026-12-21)

Local extraction of `curated.json` showed that the scored dataset uses a **unified** schema (d/acc + transformative + composite). The four incompatible Stage-1 schemas and the nine-axis Stage 2 scores assumed in the original review are methodology-described but not present as structured fields.

**Consequence:** The immediate engineering problem is missing fields, not scale incompatibility. The four-schema conversion agenda is demoted.

**What remains fully in force from this review:**

- The governing principle (normalization must never silently change the definition of risk or qualification).
- Equivalence tests and comparability status for any future mapping work.
- Independent treatment of Democratic access vs Decentralization.
- Consistent severity polarity.
- Immutable versioning and Zone 1 / Zone 4 / Zone 6 change-authority separation.
- Independent catastrophic-axis escalation rights (Governance Lag, Irreversibility).
- Rejection of pure percentile thresholds.
- Requirement for historical replay / sensitivity / FP-FN analysis before any threshold is treated as definitive.

These constraints apply to whatever scoring surface is ultimately adopted (native composite today, enriched axes later).

---

## Governing Principle

> Normalization may change the representation of evidence, but it must never silently change the definition of risk, the qualification standard, or the conditions under which escalation occurs.

This principle defines the hard boundary between Zone 1 (Constitutional Kernel), Zone 4 (Evidence Provenance), and Zone 6 (Trigger Registry).

---

## 1. Normalization Validity

**Question:** Does converting different scoring systems into a canonical set actually make their scores comparable?

Ordinal preservation is necessary but not sufficient. Semantic overlap alone does not guarantee measurement equivalence.

### Risks

| Risk | Consequence |
|------|-------------|
| Semantic mismatch | Different phenomena receive the same canonical label |
| Scale mismatch | A 2 in one schema represents something different from a 2 in another |
| Coverage mismatch | One schema measures an axis more comprehensively than another |

### Required Equivalence Tests

Every source-to-canonical mapping must pass three tests before it can be marked **accepted**:

1. **Construct equivalence** — Does the source axis measure the same underlying phenomenon?
2. **Scale equivalence** — Do its severity anchors mean approximately the same thing?
3. **Evidence equivalence** — Does the source schema require comparable evidence?

A mapping that fails any test is marked **provisional**. Provisional mappings may be used for research but cannot drive operational T1–T8 triggers without explicit review.

### Score Metadata Requirement

Every canonical score must carry, alongside its numerical value:

- Comparability status: `accepted` | `provisional` | `unmapped`
- Confidence / equivalence notes
- Source schema + axis provenance

---

## 2. Axis Integrity

**Question:** Are democratic access and decentralization genuinely different dimensions?

**Decision:** Keep them independent.

They describe orthogonal properties:

| Axis | Measures |
|------|----------|
| Democratic access | Who gets to participate in decisions? |
| Decentralization | Where is operational control located? |

### Four Configurations

1. Democratic + decentralized — Broad participation + distributed ownership
2. Democratic + centralized — Participation without control
3. Undemocratic + decentralized — Distributed but exclusionary
4. Undemocratic + centralized — Concentrated control

### Severity Direction Consistency

Both axes (and any future axes) must use the same risk polarity:

- **0** = broad / distributed / low risk
- **High** = exclusionary / concentrated / high risk

---

## 3. Threshold Validity

**Question:** Does a fixed numeric threshold still mean something after any transformation of scores?

A mathematically identical threshold does not automatically represent an identical level of risk once conversion or enrichment methodology is introduced.

### Decision

- Retain fixed thresholds provisionally.
- Do **not** switch to pure percentile thresholds (population composition would then control classification).
- Subject any operational threshold to empirical validation (historical replay, sensitivity, FP/FN analysis).

### Additional Safeguard

Do not allow a high aggregate score to conceal a critical-axis deficiency. Certain catastrophic-risk dimensions (especially Governance Lag and Irreversibility) should be eligible for independent escalation triggers regardless of aggregate score.

---

## 4. Zone Integrity

**Question:** Can the evidence layer change the meaning of the constitutional kernel without formally amending it?

This remains the highest-stakes architectural issue.

### Required Version Controls

| Component | Change Authority |
|-----------|------------------|
| Canonical axes and definitions | Zone 1 amendment |
| Conversion tables and source mappings | Zone 4 evidence review |
| Trigger thresholds and escalation rules | Zone 6 governance approval, subject to Zone 1 constraints |

### Every Measurement Change Must Produce

- A new immutable version
- A reproducible before/after scoring comparison
- A list of affected entities
- An explanation of changed trigger outcomes
- Explicit approval before operational deployment

**Zone 4 can propose changes to measurement. It cannot independently redefine what constitutes qualification.**

---

## 5. Standing Requirements (Regardless of Schema)

| Priority | Requirement |
|----------|-------------|
| Critical | Mapping confidence / comparability status on any derived score |
| Critical | Immutable versioning and amendment controls |
| High | Preserve Democratic vs Decentralization as independent dimensions |
| High | Validate any threshold through historical replay + sensitivity analysis |
| High | Test aggregation rules for systematic bias |
| High | Independent escalation rights for catastrophic axes |

---

*This review remains the constitutional standard for any scoring or normalization work on hyper-entities. The shift from multi-schema conversion to unified-schema + missing-fields does not relax these constraints.*
