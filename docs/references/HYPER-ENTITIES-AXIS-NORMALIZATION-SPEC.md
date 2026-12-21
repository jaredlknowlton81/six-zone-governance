# Hyper-Entities Axis Normalization Spec

**Date:** 2026-12-21  
**Source:** Foresight Institute existential-hope-archive (commit 98d4253), curated.json scoring data  
**Status:** Draft v0.3 — updated after local extraction report  
**Zone role:** Zone 4 (research and evidence) artifact with Zone 1 (definitional kernel) dependency  
**Related:** `HYPER-ENTITIES-NORMALIZATION-DESIGN-REVIEW.md`, `HYPER-ENTITIES-SIX-ZONE-CROSSWALK.md`

---

## Governing Principle

Normalization may change the representation of evidence, but it must never silently change the definition of risk, the qualification standard, or the conditions under which escalation occurs.

---

## 1. Observed Reality (Local Extraction, 2026-12-21)

Local extraction of `curated.json` at commit 98d4253 established the following facts:

- **188 actual entity records** (metadata claimed 189; Tier Two claimed 170, actual 169).
- **All 188 records use a single top-level scoring structure**:
  - `dacc` (Democratic, Decentralized, Defensive, Differential)
  - `actionability`
  - `transformative` (0–5)
  - `composite` (= d/acc total + transformative)
- The **nine-axis Stage 1 scores** described in METHODOLOGY.md are **not present** as structured fields in the scored records.
- The **Stage 2 impact dimensions** (Governance Lag, Irreversibility, etc.) are **not present** as structured numeric fields.
- Tier One (19 entities) is produced by a **separate curation mechanism** (d/acc + transformative + foresight connection + TRL + v2 consensus), not by the 18/27 nine-axis threshold.

**Hard rule:** The 18/27 Stage 1 qualification threshold and the Tier One curation rules are separate decision mechanisms. They must not be collapsed.

---

## 2. Revised Problem Statement

The original v0.1–v0.2 problem assumed four incompatible Stage-1 axis schemas requiring conversion tables. That assumption does not hold against the observed data.

The actual situation is:

1. A unified observed schema (d/acc + transformative) that is already comparable across all 188 records.
2. A richer multi-stage scoring apparatus *described* in METHODOLOGY.md and PROMPTS.md that is not materialized in the scored dataset.
3. Therefore the primary blocker for T1–T8 escalation routing is **missing fields** (especially Governance Lag and Irreversibility), not incompatible scales.

---

## 3. Current Scoring Surface (Available Now)

| Field | Range / Structure | Notes |
|-------|-------------------|-------|
| d/acc Democratic | component of d/acc total | Collective decision-making vs elite concentration |
| d/acc Decentralized | component of d/acc total | Power distribution / capture resistance |
| d/acc Defensive | component of d/acc total | Protective vs offensive orientation |
| d/acc Differential | component of d/acc total | Should this be accelerated? |
| transformative | 0–5 | Breadth / depth of systemic reorganization |
| composite | d/acc total + transformative | Primary ranking surface used for Tier One |

This surface is already cross-comparable. No conversion tables are required for the data that exists.

---

## 4. Methodology-Described but Unavailable Axes

The following remain conceptually important and are retained as a **contingent Zone 1 candidate set**. They become operational only if/when the underlying scores are recovered or regenerated:

| # | Axis | Status |
|---|------|--------|
| 1 | Governance lag | Methodology-described; not in curated.json |
| 2 | Misuse asymmetry | Methodology-described; not in curated.json |
| 3 | Irreversibility | Methodology-described; not in curated.json |
| 4 | Democratic access | Partially covered by native d/acc Democratic |
| 5 | Decentralization | Partially covered by native d/acc Decentralized |
| 6 | Defensive orientation | Partially covered by native d/acc Defensive |
| 7 | Differential impact | Partially covered by native d/acc Differential |
| 8 | Transformative scope | Covered by native transformative (0–5) |
| 9 | Human agency impact | Methodology-described; not in curated.json |

**Severity polarity rule (still binding):** When any of these axes become available, higher = higher risk / greater concentration of power or exclusion.

**Independent catastrophic triggers:** Governance Lag and Irreversibility remain eligible for independent escalation rights even if aggregate scores are low. This rule is preserved for the day the fields appear.

---

## 5. Version Controls and Change Authority (Unchanged)

| Component | Change Authority |
|-----------|------------------|
| Canonical axes, definitions, severity direction, qualification threshold | Zone 1 amendment |
| Conversion tables and source mappings (if ever needed) | Zone 4 evidence review |
| Trigger thresholds and escalation rules | Zone 6 governance approval, subject to Zone 1 constraints |

Every change that affects operational scores must produce an immutable version, before/after comparison, affected-entity list, and explicit approval.

Zone 4 can propose changes to measurement. It cannot independently redefine what constitutes qualification.

---

## 6. Implications for T1–T8 Routing

- **Available today:** Ranking and filtering on composite / d/acc / transformative. Tier One list is usable as a curated watchlist.
- **Blocked today:** Deterministic escalation on Governance Lag ≥ X or Irreversibility ≥ Y, because those fields do not exist in the data.
- **Do not impute zeros.** Missing Stage 2 dimensions must be treated as unknown, not as zero risk.

---

## 7. Open Questions (Updated)

1. Should the six-zone model adopt the native d/acc + transformative composite as the *current* Zone 1 scoring surface for hyper-entities, while keeping the nine-axis set as a contingent enrichment?
2. Is recovery or regeneration of Stage 2 dimensions (especially Governance Lag and Irreversibility) feasible from the existing evidence quotes in the pipeline?
3. What is the formal process for promoting a methodology-described axis into the operational kernel once scores become available?
4. Does the observed Tier One concentration on high-Democratic clusters constitute a values bias that Zone 1 should audit?

---

## 8. Next Steps

- [x] Local extraction of curated.json completed (user report, 2026-12-21)
- [x] Observed schema documented
- [ ] Decide whether native d/acc + transformative becomes the operational Zone 1 surface
- [ ] Explore whether Stage 2 dimensions can be recovered or re-scored from evidence quotes
- [ ] Update T1–T8 registry design to operate on available fields first, with catastrophic-axis slots reserved
- [ ] Keep Stage 1 18/27 threshold and Tier One curation as permanently separate mechanisms

---

*v0.3 supersedes the four-schema conversion agenda. The constitutional machinery (version controls, comparability status, independent catastrophic triggers, Zone 1/4/6 separation) remains fully in force.*
