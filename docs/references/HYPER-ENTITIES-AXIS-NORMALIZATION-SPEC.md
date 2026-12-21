# Hyper-Entities Axis Normalization Spec

**Date:** 2026-12-21  
**Source:** Foresight Institute existential-hope-archive (commit 98d4253), curated.json scoring data  
**Status:** Draft v0.2 — incorporates design review of 2026-12-21  
**Zone role:** Zone 4 (research and evidence) artifact with Zone 1 (definitional kernel) dependency  
**Related:** `HYPER-ENTITIES-NORMALIZATION-DESIGN-REVIEW.md`

---

## Governing Principle

Normalization may change the representation of evidence, but it must never silently change the definition of risk, the qualification standard, or the conditions under which escalation occurs.

---

## 1. The Problem

The Foresight hyper-entities pipeline scores candidates on Stage 2 rubrics, but the rubric is not uniform. Four cluster segments use four different axis sets. Scores are therefore not cross-comparable: a 20/27 in one segment cannot be ranked against a 20/27 in another.

This blocks the six-zone T1–T8 trigger registry, which needs a single comparable scale to fire escalation thresholds consistently.

---

## 2. Canonical Axis Set (Zone 1)

Nine axes, each scored 0–3, max 27. Severity direction is consistent across all axes: **higher = higher risk / greater concentration of power or exclusion**.

| # | Axis | Definition | 0 (low risk) | 3 (high risk) |
|---|------|-----------|--------------|---------------|
| 1 | Governance lag | Time between entity deployment and effective oversight | None / contemporaneous | Multi-year, structural |
| 2 | Misuse asymmetry | Ratio of harm potential to defensive capacity | Symmetric | Attack vastly cheaper than defense |
| 3 | Irreversibility | Cost of rollback or containment after deployment | Fully reversible | Permanent or catastrophic |
| 4 | Democratic access | Who gets to participate in decisions | Broad, meaningful participation | Exclusionary participation |
| 5 | Decentralization | Where operational control is located | Distributed control | Concentrated control / hard dependency |
| 6 | Defensive orientation | Primary function orientation | Protective | Offensive |
| 7 | Differential impact | Benefit concentration vs. harm diffusion | Even | Extreme skew |
| 8 | Transformative scope | Breadth of systems the entity reorganizes | Narrow | Civilizational |
| 9 | Human agency impact | Effect on individual and collective choice | Expands | Compresses |

**Notes on Axis 4 and Axis 5:**

These are independent dimensions. They can vary orthogonally (democratic + centralized; undemocratic + decentralized, etc.). Merging them is prohibited without a Zone 1 amendment.

**Qualification threshold:** 18/27 (two-thirds). Provisional. Subject to empirical validation (see §6). Entities below threshold remain on the Tier Two watch list.

Certain catastrophic-risk axes (especially Governance Lag and Irreversibility) are eligible for independent escalation triggers regardless of aggregate score.

---

## 3. Conversion Rules (Zone 4)

For each non-canonical cluster segment:

1. **Map by semantic overlap.** Each source axis maps to the canonical axis it most closely describes. One-to-one preferred; one-to-many allowed with fractional weights that sum to 1.0.

2. **Equivalence tests required.** Every mapping must be evaluated against three tests before status can be set to `accepted`:
   - **Construct equivalence** — same underlying phenomenon?
   - **Scale equivalence** — 0–3 anchors mean approximately the same thing?
   - **Evidence equivalence** — comparable evidentiary requirements?

   A mapping that fails any test is marked `provisional`. Provisional mappings may not drive operational T1–T8 triggers without explicit review.

3. **Score metadata.** Every canonical score carries:
   - Numerical value (0–3)
   - Comparability status: `accepted` | `provisional` | `unmapped`
   - Source schema name, source axis names, mapping weights, conversion date
   - Equivalence notes / confidence commentary

4. **No rescaling of raw values.** A source score of 2 on a 0–3 axis converts as 2. Do not normalize to percentages before mapping.

5. **Aggregation on multi-mapping.** When two or more source axes map to one canonical axis:
   - Preserve both (or all) observations
   - Apply a documented aggregation rule
   - Flag disagreement for review when the difference exceeds a defined delta
   - The previous “higher-score-wins” rule is retained only as a temporary conservative default pending bias testing

6. **Unmappable axes.** Source axes with no canonical counterpart are recorded in an `unmapped` field. Unmapped axes above severity 2 trigger a manual review flag.

---

## 4. Version Controls and Change Authority

| Component | Change Authority |
|-----------|------------------|
| Canonical axes, definitions, severity direction, qualification threshold | Zone 1 amendment |
| Conversion tables and source mappings | Zone 4 evidence review |
| Trigger thresholds and escalation rules | Zone 6 governance approval, subject to Zone 1 constraints |

### Conversion-Table Change Requirements

Every change to a conversion table must produce:

- A new immutable version identifier
- A reproducible before/after scoring comparison
- A list of affected entities
- An explanation of any changed trigger outcomes
- Explicit approval before the new version becomes operational

Zone 4 can propose changes to measurement. It cannot independently redefine what constitutes qualification.

---

## 5. Zone Mapping

- **Zone 1 (Constitutional Kernel):** The canonical axis set, severity polarity, and qualification threshold are definitional invariants. Changes require formal amendment.
- **Zone 4 (Evidence Provenance):** Conversion tables, sidecar metadata, equivalence-test results, divergence audits, and versioned conversion records live here. Every T1–T8 trigger citation must reference the conversion record that produced its score.
- **Zone 6 (Trigger Registry):** Consumes only normalized scores that carry `accepted` comparability status (or have been explicitly approved). Raw segment scores are never used for escalation. Independent catastrophic-axis triggers are permitted.
- **Zone 5 (Human Agency):** Axis 9 remains the cross-check that a normalization choice did not silently compress or expand the agency dimension.

---

## 6. Threshold Validation Requirements (pre-v1.0)

Before the 18-point threshold is promoted from provisional to definitive:

1. **Historical replay** — Compare normalized classifications against the original 19 Tier One entities.
2. **Sensitivity analysis** — Test thresholds of 15, 18, 20, and 22.
3. **False-positive / false-negative analysis** — Examine which entities change classification and why.
4. **Aggregation bias test** — Evaluate the higher-score-wins rule (and alternatives) for systematic upward bias.

Percentile-based thresholds are not preferred: they make qualification dependent on the composition of the candidate population.

---

## 7. Open Questions

1. What is the exact review cadence for the canonical set — per-entity, per-quarter, or per-schema-change?
2. Should the four source schemas themselves be preserved as versioned artifacts, or is the conversion table + provenance sidecar sufficient?
3. What delta threshold should trigger automatic disagreement flagging on multi-mapped axes?
4. Which catastrophic axes (beyond Governance Lag and Irreversibility) should have independent escalation rights?

---

## 8. Next Steps

- [ ] Extract per-cluster axis sets from curated.json (blocked on local clone)
- [ ] Build conversion tables for all four segments, including equivalence-test results and comparability status
- [ ] Run divergence audit + historical replay on the 19 Tier One entities
- [ ] Execute sensitivity and aggregation-bias tests
- [ ] Define the formal Zone 1 amendment process for the canonical axis set
- [ ] Prototype T1–T8 threshold firing on normalized scores with independent catastrophic-axis triggers

---

*v0.2 incorporates the design review of 2026-12-21. The system is not yet considered ready for operational use.*
