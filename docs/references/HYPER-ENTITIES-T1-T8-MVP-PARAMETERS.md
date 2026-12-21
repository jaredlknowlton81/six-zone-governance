# Hyper-Entities T1–T8 MVP — Open Parameters & Defaults

**Date:** 2026-12-21  
**Status:** Component availability confirmed; provisional thresholds retained  
**Depends on:** `HYPER-ENTITIES-T1-T8-MVP-SPEC.md`, `HYPER-ENTITIES-ARCHITECTURAL-DECISIONS.md`  
**Related:** `HYPER-ENTITIES-STAGE2-RECOVERY-PASS-01.md`

---

## 1. d/acc Component Availability — CONFIRMED

Direct inspection of `curated.json` (2026-12-21) confirms component-level fields with per-dimension evidence strings:

- `democratic` (0–5) + `democratic_evidence`
- `decentralized` (0–5) + `decentralized_evidence`
- `defensive` (0–5) + `defensive_evidence`
- `differential` (0–5) + `differential_evidence`
- `total`

**T4 is active.** Values-bias audit can use component-level data.

---

## 2. T2 Composite Thresholds (Provisional)

| Crossing | Direction | Meaning | Review urgency |
|----------|-----------|---------|----------------|
| 18 | Rising | Enter elevated watch | Normal tracker cadence |
| 20 | Rising | Priority review | Expedited human review |
| 15 | Falling | Demotion candidate | Normal tracker cadence |

Validate against the full 188-entity composite distribution before treating as definitive.

---

## 3. T8 Review Window

**Provisional:** 14 days from the date a question is marked high-consequence and unresolved.

---

## 4. Highest Available Human Authority (T8)

**Provisional (single-operator context):** Repository owner / system operator. T8 items surface in the hyper-entities tracker delta with a “requires decision” flag. No automated resolution.

---

## 5. Storage Format

- Trigger events: append-only log (path to be fixed on first write).
- Versioned assessments: separate dated objects referencing entity ID + extraction commit; never overwrite originals.

---

## 6. Stage 2 Recovery Status

**Recovery Pass 01** (partial): See `HYPER-ENTITIES-STAGE2-RECOVERY-PASS-01.md`.

Finding: Governance Lag and Irreversibility are **not recoverable** from existing quotes for the assessed Tier One entities without inference. Human Agency Impact is partially recoverable as design-intent directional signal only.

This confirms the MVP must run primarily on observed fields. Absent Stage 2 dimensions stay visible as unknowns (T5).

---

## Immediate Next Actions

1. [x] Component availability confirmed by direct inspection.
2. [x] Recovery Pass 01 partial execution recorded.
3. [ ] Accept or revise provisional T2 / T8 parameters if desired.
4. [ ] Activate T4 analysis and begin values-bias audit on component scores across Tier One.
5. [ ] Resolve remaining entity name mismatches and complete Recovery Pass 01 for Moral Trade and BCI-related entity.
6. [ ] Do not expand Stage 2 recovery via inference; new scores require new evidence or re-scoring.

---

*Updated 2026-12-21 after direct curated.json inspection and Recovery Pass 01 results.*
