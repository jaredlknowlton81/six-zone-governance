# Hyper-Entities Local Extraction & Divergence Audit Process

**Date:** 2026-12-21  
**Status:** Extraction complete (user report). Nine-axis harmonization and Stage 2 trigger evaluation blocked by missing fields.  
**Source:** foresightinstitute/existential-hope-archive @ 98d4253  
**Related:** `HYPER-ENTITIES-AXIS-NORMALIZATION-SPEC.md` (v0.3), `HYPER-ENTITIES-SIX-ZONE-CROSSWALK.md`

---

## Goal (Original)

Extract the full scored dataset locally, complete conversion tables, and run the Tier One divergence audit to test whether harmonized scores can feed the T1–T8 trigger registry.

## Outcome

Extraction completed. Key findings:

- 188 entity records (not 189); 169 Tier Two (not 170).
- All records use a **unified** schema: `dacc` + `actionability` + `transformative` (0–5) + `composite`.
- Stage 1 nine-axis scores and Stage 2 impact dimensions (Governance Lag, Irreversibility, etc.) are **not present** as structured fields.
- Tier One is a separate curation process from the 18/27 Stage 1 threshold.

**Consequence:** The original conversion-table and nine-axis harmonization agenda is no longer the blocking path. The blocking path is the absence of the Stage 2 trigger dimensions themselves.

---

## Completed Steps

1. [x] Dataset reconstruction (188 records, 12 clusters, 19 Tier One)
2. [x] Scoring schema discovery (unified d/acc + transformative)
3. [x] Tier One inventory with available scores
4. [x] Documentation of count and Stage 1 vs Tier One discrepancies
5. [x] Source files confirmed present at pinned commit

## Remaining / Revised Steps

1. **Decide operational Zone 1 surface**  
   Adopt native d/acc + transformative composite as the current scoring surface, or retain the nine-axis set as contingent only.

2. **Stage 2 recovery exploration**  
   Investigate whether Governance Lag, Irreversibility, and related dimensions can be recovered or re-scored from the evidence quotes already extracted by the pipeline.

3. **T1–T8 registry on available fields**  
   Design initial trigger conditions that can fire on composite / d/acc / transformative thresholds, while reserving slots for catastrophic axes when/if they become available.

4. **Values-bias audit**  
   Formalize the observation that Tier One density tracks the Democratic axis; decide whether Zone 1 requires a neutrality audit.

5. **Do not impute**  
   Missing Stage 2 values remain unknown. Never treat them as zero.

---

## Open Questions (Carried Forward)

1. Can Stage 2 dimensions be regenerated from existing evidence without a full re-extraction?
2. Should conversion / normalization machinery be mothballed until multi-schema data reappears, or kept as a standing capability?
3. What is the lightest viable T1–T8 design that works with only the observed fields?

---

*Process document updated 2026-12-21 after local extraction report. Original four-schema conversion agenda superseded by observed unified schema.*
