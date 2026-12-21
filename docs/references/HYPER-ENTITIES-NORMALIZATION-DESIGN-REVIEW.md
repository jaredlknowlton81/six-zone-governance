# Hyper-Entities Normalization Design Review

**Date:** 2026-12-21  
**Status:** Architectural input for v0.1 → v1.0 promotion  
**Scope:** Mathematical defensibility, conceptual coherence, statistical meaning, constitutional safety of the axis normalization system  
**Related:** `HYPER-ENTITIES-AXIS-NORMALIZATION-SPEC.md` (v0.1)

---

## Governing Principle

> Normalization may change the representation of evidence, but it must never silently change the definition of risk, the qualification standard, or the conditions under which escalation occurs.

This principle defines the hard boundary between Zone 1 (Constitutional Kernel), Zone 4 (Evidence Provenance), and Zone 6 (Trigger Registry).

---

## 1. Normalization Validity

**Question:** Does converting four different scoring systems into nine canonical axes actually make their scores comparable?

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
2. **Scale equivalence** — Do its 0–3 severity anchors mean approximately the same thing?
3. **Evidence equivalence** — Does the source schema require comparable evidence?

A mapping that fails any test is marked **provisional**. Provisional mappings may be used for research but cannot drive operational T1–T8 triggers without explicit review.

### Score Metadata Requirement

Every canonical score must carry, alongside its numerical value:

- Comparability status: `accepted` | `provisional` | `unmapped`
- Confidence / equivalence notes
- Source schema + axis provenance (already required in v0.1)

---

## 2. Axis Integrity

**Question:** Are democratic access and decentralization genuinely different dimensions?

**Decision:** Keep Axis 4 and Axis 5 independent.

They describe orthogonal properties:

| Axis | Measures |
|------|----------|
| Axis 4 — Democratic access | Who gets to participate in decisions? |
| Axis 5 — Decentralization | Where is operational control located? |

### Four Configurations

1. **Democratic + decentralized** — Broad participation + distributed ownership
2. **Democratic + centralized** — Participation without control
3. **Undemocratic + decentralized** — Distributed but exclusionary
4. **Undemocratic + centralized** — Concentrated control

Merging the axes would erase these distinctions.

### Severity Direction Consistency

Both axes must use the same risk polarity:

- **0** = broad, meaningful participation / distributed control (low risk)
- **3** = exclusionary participation / concentrated control or hard dependency (high risk)

This makes the aggregate 0–27 score directionally interpretable: higher is always higher concentration-of-power / exclusion risk.

---

## 3. Threshold Validity

**Question:** Does 18/27 still mean something after normalization?

18/27 = 66.67% is mathematically clean, but a mathematically identical threshold does not automatically represent an identical level of risk once conversion methodology is introduced.

### Decision

- Retain **18** as the provisional qualification threshold.
- Do **not** switch to a pure percentile threshold (population composition would then control classification).
- Subject the threshold to empirical validation before promotion to v1.0.

### Required Validation Tests

1. **Historical replay** — Compare normalized classifications against the original 19 Tier One entities.
2. **Sensitivity analysis** — Test thresholds of 15, 18, 20, and 22.
3. **False-positive / false-negative analysis** — Examine which entities change classification and why.

### Additional Safeguard

Do not allow a high aggregate score to conceal a critical-axis deficiency. Certain catastrophic-risk dimensions (especially Governance Lag and Irreversibility) should be eligible for independent escalation triggers regardless of aggregate score.

---

## 4. Zone Integrity

**Question:** Can the evidence layer change the meaning of the constitutional kernel without formally amending it?

This is the highest-stakes architectural issue.

### Danger Pattern

1. Zone 1 defines Axis 2.
2. Zone 4 changes a source-axis mapping.
3. Normalized Axis 2 scores rise systematically.
4. Zone 6 triggers more frequently.
5. The practical meaning of the constitutional threshold has changed without a kernel amendment.

This is a constitutional change disguised as an evidence update.

### Required Version Controls

| Component | Change Authority |
|-----------|------------------|
| Canonical axes and definitions | Zone 1 amendment |
| Conversion tables and source mappings | Zone 4 evidence review |
| Trigger thresholds and escalation rules | Zone 6 governance approval, subject to Zone 1 constraints |

### Every Conversion-Table Change Must Produce

- A new immutable version
- A reproducible before/after scoring comparison
- A list of affected entities
- An explanation of changed trigger outcomes
- Explicit approval before operational deployment

**Zone 4 can propose changes to measurement. It cannot independently redefine what constitutes qualification.**

---

## 5. Priority Changes for v0.1 → v1.0

| Priority | Change |
|----------|--------|
| Critical | Introduce mapping confidence and comparability status |
| Critical | Establish immutable versioning and amendment controls |
| High | Preserve Axis 4 and Axis 5 independently (with consistent severity direction) |
| High | Validate the 18-point threshold through historical replay + sensitivity analysis |
| High | Test the higher-score-wins aggregation rule for systematic upward bias |

### Aggregation Rule Reconsideration

The current “higher-score-wins” rule is conservative in one sense but can inflate aggregate scores. Preferred approach:

- Preserve both observations
- Apply a documented aggregation rule
- Flag disagreement for review when the difference exceeds a defined delta

---

## 6. Implications for Next Artifacts

- Update `HYPER-ENTITIES-AXIS-NORMALIZATION-SPEC.md` to v0.2 incorporating the above decisions.
- Add equivalence-test fields and comparability status to conversion table schema.
- Define the Zone 1 amendment process for the canonical axis set.
- Add independent catastrophic-axis triggers to the T1–T8 registry design.
- Run the three threshold validation tests once curated.json is locally available.

---

*This review establishes the conditions under which the normalization system can be considered mathematically defensible, conceptually coherent, statistically meaningful, and constitutionally safe.*
