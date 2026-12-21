# Hyper-Entities T1–T8 MVP — Open Parameters & Defaults

**Date:** 2026-12-21  
**Status:** Provisional defaults set; component availability provisionally confirmed  
**Depends on:** `HYPER-ENTITIES-T1-T8-MVP-SPEC.md`, `HYPER-ENTITIES-ARCHITECTURAL-DECISIONS.md`  
**Related:** `HYPER-ENTITIES-STAGE2-RECOVERY-PASS-01.md`

---

## Purpose

Lock provisional values for the parameters left open in the T1–T8 MVP Spec so the system can move from specification to implementable contract. All values below are provisional and subject to revision after the first operational cycle.

---

## 1. d/acc Component Availability (Gates T4 + Values-Bias Audit)

**Status:** Provisionally available.

From the Local Extraction Report (2026-12-21): the data model includes `dacc` with named dimensions Democratic, Decentralized, Defensive, and Differential. Aggregate totals were reported for Tier One entities; component fields are described as part of the structure.

**Provisional rule:**
- Treat component-level scores as present → T4 is **activatable**; values-bias audit can attempt to isolate Democratic-axis effects.
- Final confirmation still requires one direct inspection of a raw record before T4 is used in operational escalations.

**Action remaining:** Spot-check one Tier One raw record and record the result here as a permanent fact.

---

## 2. T2 Composite Thresholds (Provisional)

| Crossing | Direction | Meaning | Review urgency |
|----------|-----------|---------|----------------|
| 18 | Rising | Enter elevated watch | Normal tracker cadence |
| 20 | Rising | Priority review | Expedited human review |
| 15 | Falling | Demotion candidate | Normal tracker cadence |

Chosen for continuity with the methodology’s 18-point language while remaining explicitly provisional. Validate against the actual composite distribution of the 188 entities before treating as definitive.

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

- Trigger events: append-only markdown or JSONL log under a `triggers/` path (location to be fixed on first write).
- Versioned assessments (including recovered Stage 2 values): separate versioned files or dated entries that reference the original observed record by entity ID and extraction commit; never overwrite the original.

---

## 6. Bounded Stage 2 Recovery

**Scaffold and first pass:** See `HYPER-ENTITIES-STAGE2-RECOVERY-PASS-01.md`.

- Top 5 Tier One entities by composite selected.
- Priority dimensions: Governance Lag → Irreversibility → Human Agency Impact.
- Strict quote-only rule; no inference.
- Output = versioned assessments + pass summary + any T7 flags.

---

## Immediate Next Actions

1. [x] Provisional component availability recorded from extraction report.
2. [ ] Spot-check one raw Tier One record to finalize component confirmation.
3. [ ] Accept or revise provisional T2 thresholds / T8 window / authority if desired.
4. [ ] Execute Recovery Pass 01 against evidence quotes for the five listed entities.
5. [ ] Write pass summary and any T7 flags into the trigger / assessment log.

---

*Updated 2026-12-21 with Recovery Pass 01 link and provisional component availability.*
