# Hyper-Entities Axis Normalization Spec

**Date:** 2026-12-21  
**Source:** Foresight Institute existential-hope-archive (commit 98d4253), curated.json scoring data  
**Status:** Draft v0.4 — architectural decisions locked  
**Zone role:** Zone 4 (research and evidence) artifact with Zone 1 (definitional kernel) dependency  
**Related:** `HYPER-ENTITIES-ARCHITECTURAL-DECISIONS.md` (locked), `HYPER-ENTITIES-T1-T8-MVP-SPEC.md`, `HYPER-ENTITIES-NORMALIZATION-DESIGN-REVIEW.md`, `HYPER-ENTITIES-SIX-ZONE-CROSSWALK.md`

---

## Governing Principle

Normalization may change the representation of evidence, but it must never silently change the definition of risk, the qualification standard, or the conditions under which escalation occurs.

**Additional locked constraint:** Enrichment must never silently rewrite history. Recovered or future scores create new versioned assessments; they do not overwrite observed records.

---

## 1. Observed Reality (Local Extraction, 2026-12-21)

- **188 actual entity records** (metadata claimed 189; Tier Two claimed 170, actual 169).
- **All 188 records use a single top-level scoring structure**:
  - `dacc` (Democratic, Decentralized, Defensive, Differential)
  - `actionability`
  - `transformative` (0–5)
  - `composite` (= d/acc total + transformative)
- Nine-axis Stage 1 scores and Stage 2 impact dimensions are **not present** as structured fields.
- Tier One is produced by a **separate curation mechanism**.

**Hard rule:** The 18/27 Stage 1 qualification threshold and the Tier One curation rules are separate decision mechanisms. They must not be collapsed.

---

## 2. Locked Operational Scoring Contract

Per `HYPER-ENTITIES-ARCHITECTURAL-DECISIONS.md`:

- **Operational Zone 1 surface (current):** Native composite (d/acc total + transformative).
- **Contingent enrichment:** Nine-axis model and Stage 2 dimensions. Activated only when underlying evidence and scores become available under the recovery rules.
- Do not rename or reinterpret the composite as the nine-axis Stage 1 score.

---

## 3. Current Scoring Surface (Available Now)

| Field | Range / Structure | Notes |
|-------|-------------------|-------|
| d/acc Democratic | component (if retained) | Collective decision-making vs elite concentration |
| d/acc Decentralized | component (if retained) | Power distribution / capture resistance |
| d/acc Defensive | component (if retained) | Protective vs offensive orientation |
| d/acc Differential | component (if retained) | Should this be accelerated? |
| transformative | 0–5 | Breadth / depth of systemic reorganization |
| composite | d/acc total + transformative | Primary ranking surface |

This surface is already cross-comparable. No conversion tables are required for the data that exists.

---

## 4. Methodology-Described but Unavailable Axes

Retained as contingent Zone 1 enrichment candidates only:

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

**Severity polarity (binding when activated):** Higher = higher risk / greater concentration of power or exclusion.

**Independent catastrophic triggers:** Governance Lag and Irreversibility remain eligible for independent escalation rights (see T7 in the T1–T8 MVP Spec) when recovered under the evidence rules.

---

## 5. Stage 2 Recovery Rules (Locked)

- Recover only where an existing evidence quote **directly** supports the dimension.
- No quote → no score. No inference from general description or cluster.
- Every recovered value carries: quote + location, rationale, confidence, reviewer, version, and status (`recovered` | `absent` | `not assessed`).
- Recovery creates a new versioned assessment; it does not rewrite the original observed record.

---

## 6. Version Controls and Change Authority

| Component | Change Authority |
|-----------|------------------|
| Operational scoring surface definition | Zone 1 amendment |
| Contingent enrichment schemas | Zone 1 amendment to activate |
| Conversion / recovery mappings | Zone 4 evidence review |
| Trigger thresholds and escalation rules | Zone 6 governance approval, subject to Zone 1 constraints |

Every change that affects operational scores or triggers must produce an immutable version, before/after comparison, affected-entity list, and explicit approval.

---

## 7. Implications for T1–T8 Routing

See `HYPER-ENTITIES-T1-T8-MVP-SPEC.md`.

- Available today: change detection, composite/transformative threshold crossings, evidence-gap flags, schema-break protection, human escalation.
- Blocked today: deterministic firing on Governance Lag or Irreversibility values (fields absent).
- Do not impute zeros for missing dimensions.

---

## 8. Next Steps

- [x] Local extraction completed
- [x] Observed schema documented
- [x] Architectural decisions locked
- [x] T1–T8 MVP Spec drafted
- [ ] Confirm whether d/acc component-level scores are retained (gates T4 and values-bias audit precision)
- [ ] Set final numeric thresholds for T2
- [ ] Bounded Stage 2 evidence recovery (quote-supported only)
- [ ] Values-bias audit (selection vs scoring vs pool concentration)

---

*v0.4 incorporates the locked architectural decisions of 2026-12-21. Operational core is grounded in available evidence; enrichment and catastrophic-axis paths are defined but dormant until evidence exists.*
