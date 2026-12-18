# Lahaina Partial-Obstruction Simulation
## Zone 7 Pressure-Test Scenario — Meaningful-Exit Test Against 2-of-5 Pillar Failure
**Date:** December 18, 2026
**Status:** Research artifact. Does not modify SPEC.md baseline.
**Companion:** ZONE-7-EXIT-REMEDY-PATHWAY.md, ACCOUNTABILITY.md, Meaningful-Exit Field Protocol v1.0 (Lahaina Community Land Trust)

---

## 1. Scenario Definition

**Setting:** Lahaina Community Land Trust (LCLT) pilot — 29 residential parcels + 1 cultural/open-space parcel, 99-year renewable inheritable transferable ground lease, >$4M mobilized, first home in escrow.

**Trigger event:** LCLT dissolves at year twelve. No successor entity exists. The dissolution is procedurally valid — board vote, majority support, no individual actor crossed a bright line.

**Pillar state at dissolution:**

| Pillar | State | Rationale |
|--------|-------|-----------|
| Housing | PASS | Ground lease is inheritable and transferable; escrow structure holds; tenure survives dissolution on paper |
| Livelihood | FAIL | Trust's economic development arm was primary employer for 12 residents; no transition plan, no successor |
| Memory | FAIL | Cultural open-space parcel's oral history program was trust-funded; records live only in trust-internal system, no external mirror |
| Identity | AMBIGUOUS | Cultural belonging damaged but not destroyed; recognition continues through community networks |
| Infrastructure | AMBIGUOUS | Essential services continue through county fallback; connectivity intact |

---

## 2. Meaningful-Exit Test Result

Per ZONE-7-EXIT-REMEDY-PATHWAY.md Section 6: the exit is meaningful only if **all five pillars** are demonstrably met and sustained.

**Result: EXIT OBSTRUCTED.**

Two of five holdings fail. Per ACCOUNTABILITY.md Section 6: "If exercising exit costs the node any of the five, the exit is recorded as obstructed even if no actor physically blocked the door. The right to leave and the right to make leaving possible are both kernel-level. One without the other is a trap with a door drawn on it."

**Key finding:** Formal exit rights (inheritable, transferable lease) are insufficient. The test fires on *practical* obstruction — livelihood collapse and provenance severance — not on physical blockage.

This is the exact failure mode identified in ARCHITECTURE.md's stress-test for Invariant 1 (Individual Exit Sovereignty): "Economic or infrastructural lock-in makes exit formally possible but practically catastrophic."

---

## 3. Trigger Firing

| ID | Trigger | Condition Met | Evidence |
|----|---------|---------------|----------|
| T1 | Exit Obstruction | Meaningful-exit test fails before exit declared clean | 2/5 pillars red; 30-day compensation timeline required |
| T11 | Invariant Breach | I2 non-reversibility (livelihood gains undone) + I3 systemic non-abandonment (residents left to recurrence risk) | Dissolution without succession clause |
| T4 | Viability Failure | Community governance arrangement fails | LCLT ceases to exist; no reconstitution path defined |

T1 fires first — it is the gate. T11 and T4 fire as consequence triggers. T1's remedy clause (compensation timeline, 30 days) activates before any exit is declared clean.

---

## 4. Cost Attribution (Anti-Diffusion Floor)

Per ACCOUNTABILITY.md Section 4: accountability cannot diffuse below the actor who held the **narrowest decisive control** at the moment of failure.

### 4.1 Material Cost (30-day compensation timeline)
- **Owing actors:** Board members who signed the dissolution vote
- **Rationale:** Narrowest decisive control at dissolution was the board vote. Not the commune, not the departing residents.
- **Routing:** Zone 2 (Local Sovereignty) resource pool — the zone that exercised blocking/enabling power

### 4.2 Moral Cost (14-day acknowledgment)
- **Owing actors:** Specific trustees who approved moving livelihood programs in-house without external backup provisions
- **Rationale:** Named in the movement log, not the collective. A collective cannot apologize; only actors can.
- **Routing:** The individuals who signed the in-house decision, traceable via movement log provenance

### 4.3 Structural Cost (60-day redesign proposal)
- **Owing actors:** Spec authors of the trust's governance charter — the designers who omitted a succession clause
- **Rationale:** Per ACCOUNTABILITY.md Section 3.3: "Operators inherit the failure; designers inherit the fix."
- **Routing:** Constitutional Kernel (Zone 1) — the one place no zone can veto

**Diffusion check:** If the board argues "majority decision, procedurally valid," the floor rule holds: the actors who exercised decisive control at the moment of sacrifice are named and owe — even if the decision was majority-supported. Diffusion is not absolution.

---

## 5. Gavel-Witness Role

Per ZONE-7-GAVEL-WITNESS.md (resolved Dec 14, 2026): the Gavel-witness holds blocking authority over provisional closure.

**Action in this scenario:** The witness blocks any provisional closure that declares the exit "clean" or "verified" while livelihood and memory pillars are red. The block is contestable through T10 (witness overreach), so it cannot freeze the process indefinitely — but it prevents the Verified/Reported/Unknown register (per the Lahaina protocol's decision framework) from publishing "Verified" against contradictory evidence.

**Independence requirement:** The witness must be appointed and funded outside the six-zone loop (sortition from a sealed endowment per the restructured draft). If LCLT's dissolution also dissolved the witness appointment mechanism, T9 (Witness Independence Failure) fires as a secondary trigger — the system lost its interpretive memory alongside its operational memory.

---

## 6. The Provenance Gap — Sharpest Finding

**Section 10 of ACCOUNTABILITY.md states the honest limit:** Zone 7 assumes the movement log is trustworthy. If the log is what's being falsified, Zone 7 is auditing a crime scene with the criminal's notes.

**In this scenario:** The livelihood program's financials and the memory archive existed only in LCLT's internal system. No external seal (S3 Object Lock, DarkMatter-style proof bundle) was established at formation.

**Consequence:** 
- Material cost attribution for livelihood compensation cannot be computed — the financial records needed to quantify harm are the ones that vanished.
- Memory pillar failure is both the harm AND the evidence of the harm. The oral history program's records are the proof that the program existed and the proof of what was lost.
- Zone 7's closure protocol (Section 8) cannot complete Step 6 (Verify) because the independent check has nothing external to check against.

**The structural implication:** The protocol's rigor at *exit* does not compensate for missing provenance at *formation*. The scorecard's question marks in year one are the same cells that go red in year twelve. External sealing must be a formation requirement, not a dissolution retrofit — retrofitting after the fact cannot restore what was never mirrored.

This maps directly to SPEC.md Zone 4 (Movement Log & Evidence Provenance): "Timestamped, hash-linked record of every observation, interpretation, decision, outcome, closure" with the mapping note "DarkMatter: no independent witness co-sign today" as an acknowledged gap.

---

## 7. Partial-Obstruction Edge Cases (Open Integration Gate)

Per ZONE-7-EVIDENCE-DECISION-REPORT.md Section 3.1, gate 3: the meaningful-exit test has not been simulated against partial-obstruction scenarios. This simulation addresses the 2-of-5 case. Remaining untested:

1. **Sequential vs simultaneous loss** — housing fails in year 5, livelihood fails in year 12. Does the test accumulate or reset?
2. **Agent vs human nodes** — for agent participants, memory portability and identity continuity are the non-negotiable exit conditions (per ARCHITECTURE.md). Does a 2-of-3 agent-pillar failure produce the same obstruction verdict?
3. **Ambiguous pillars** — identity and infrastructure were ambiguous in this run. Does ambiguity count as pass, fail, or a third state requiring independent adjudication?

---

## 8. Crosswalk to Lahaina Protocol Decision Framework

The Lahaina protocol's four-step decision framework:
1. Complete 6-Category Evidence Dossier — **BLOCKED** at category 1 (longitudinal outcomes) and category 5 (portability) by the internal-only records
2. Evaluate Against 5 Pillars + 3 Invariants — **FAILS** on livelihood (I2 breach) and memory (I3 breach)
3. Identify Gaps, Not Assumptions — the gap is formation-stage provenance, not exit-stage rigor
4. Publish a Verified, Reported, or Unknown Register — must publish **Unknown** for livelihood and memory categories; Gavel-witness blocks "Verified"

**Bottom line per the protocol:** "A meaningful exit is not a better program. It is durable sovereignty." This simulation demonstrates the test catching a case where sovereignty was formally granted but practically dissolved — which is precisely what the test exists to catch.

---

## 9. Recommendations

1. **Immediate:** Add external-seal-at-formation as a mandatory element of the Lahaina evidence-request category 4 (failure scenarios) — the counterfactual must include "what records survive if the trust ends."
2. **Next:** Run the sequential-loss and agent-node edge cases (Section 7) before any Zone 7 promotion discussion.
3. **Standing:** Track whether LCLT's actual governance charter contains a succession clause. If absent, this simulation's structural-cost attribution (Section 4.3) has a real-world target.

---

*Research artifact. Companion to the Meaningful-Exit Field Protocol v1.0 crosswalk. Does not increment SPEC.md revision.*