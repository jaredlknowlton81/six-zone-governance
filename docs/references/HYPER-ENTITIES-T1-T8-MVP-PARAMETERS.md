# Hyper-Entities T1–T8 MVP — Open Parameters & Defaults

**Date:** 2026-12-21  
**Status:** Provisional defaults proposed  
**Depends on:** `HYPER-ENTITIES-T1-T8-MVP-SPEC.md`, `HYPER-ENTITIES-ARCHITECTURAL-DECISIONS.md`

---

## Purpose

Lock provisional values for the parameters left open in the T1–T8 MVP Spec so the system can move from specification to implementable contract. All values below are provisional and subject to revision after the first operational cycle.

---

## 1. d/acc Component Availability (Gates T4 + Values-Bias Audit)

**Status:** Unknown until component-level fields are confirmed in retained data.

**Provisional rule:**
- If component-level scores (Democratic, Decentralized, Defensive, Differential) are present → T4 is active; values-bias audit can isolate Democratic-axis effects.
- If only aggregate d/acc totals are present → T4 remains dormant; values-bias audit is limited to selection effects vs pool concentration and cannot attribute scoring effects to the Democratic component specifically.

**Action required:** One-time inspection of a Tier One record structure (or schema documentation) to confirm presence/absence of component fields. Record the result here as a permanent fact.

---

## 2. T2 Composite Thresholds (Provisional)

| Crossing | Direction | Meaning | Review urgency |
|----------|-----------|---------|----------------|
| 18 | Rising | Enter elevated watch | Normal tracker cadence |
| 20 | Rising | Priority review | Expedited human review |
| 15 | Falling | Demotion candidate | Normal tracker cadence |

These numbers are chosen for continuity with the methodology’s 18-point Stage 1 threshold language while remaining explicitly provisional. They must be validated against the actual composite distribution of the 188 entities before being treated as definitive.

---

## 3. T8 Review Window

**Provisional:** 14 days from the date a question is marked high-consequence and unresolved.

After 14 days without recorded resolution or explicit deferral-with-rationale, the item remains in T8 and is surfaced in the next scheduled tracker cycle as overdue.

---

## 4. Highest Available Human Authority (T8)

**Provisional mapping (personal / single-operator context):**

- The repository owner / system operator is the highest available human authority.
- T8 items are written into the hyper-entities tracker delta (or equivalent daily/weekly brief) with an explicit “requires decision” flag.
- No automated resolution path exists for T8.

If the system later operates in a multi-person or institutional context, this mapping must be amended under Zone 6 governance approval.

---

## 5. Storage Format for Trigger Events & Versioned Assessments

**Provisional:**

- Trigger events: append-only markdown or JSONL log under `research/hyper-entities/triggers/` (or equivalent path in pi-brain / six-zone-governance).
- Versioned assessments (including any recovered Stage 2 values): separate versioned files or dated entries that reference the original observed record by entity ID and extraction commit; never overwrite the original.

Exact directory layout and filename convention to be finalized on first write.

---

## 6. Bounded Stage 2 Recovery Scaffold

**Goal:** Recover Stage 2 dimensions only where existing evidence quotes directly support them.

**Process (per entity, starting with Tier One):**

1. Inventory all evidence quotes attached to the entity.
2. For each quote, ask: Does this quote directly and specifically support a score on Governance Lag, Irreversibility, Misuse Asymmetry, Power Concentration, Path Dependency, Narrative Lock-In, Externality Magnitude, or Human Agency Impact?
3. If yes → draft a recovered value package:
   - Dimension
   - Proposed score + rationale
   - Exact quote + source location
   - Confidence / evidence-strength
   - Reviewer
   - Version identifier
   - Status: `recovered`
4. If no supporting quote → record the dimension as `absent` or `not assessed` for that entity. Do not infer.
5. Persist as a new versioned assessment. Do not alter the original observed record.

**Priority order for recovery attempts:**
1. Governance Lag
2. Irreversibility
3. Human Agency Impact
4. Remaining Stage 2 dimensions

**Output of a recovery pass:** A versioned assessment file (or section) per entity that was examined, plus a summary of how many dimensions were recovered vs left unknown.

---

## Immediate Next Actions

1. Confirm d/acc component field presence (one-time schema check).
2. Accept or revise the provisional T2 thresholds, T8 window, and authority mapping.
3. Run the first bounded Stage 2 recovery pass on a small subset of Tier One entities (e.g., top 5 by composite) to test the process.
4. Record results as versioned assessments and update the trigger log if any T7 conditions are met.

---

*Provisional defaults set 2026-12-21. All values remain revisable; the structure is intended to make revision explicit and versioned.*
