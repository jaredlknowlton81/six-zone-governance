# Stage 2 Recovery Pass 01 — Top Tier One by Composite

**Date:** 2026-12-21  
**Status:** Partial execution complete (3 entities assessed from curated.json)  
**Source extraction:** foresightinstitute/existential-hope-archive @ main (curated.json; metadata timestamp 2026-03-09)  
**Rules:** Quote-only; no inference from cluster, name, or general description  
**Priority order:** Governance Lag → Irreversibility → Human Agency Impact → remaining

---

## Component Availability — CONFIRMED

Direct inspection of curated.json confirms component-level d/acc fields are present with per-dimension evidence:

```json
"dacc": {
  "democratic": 5,
  "democratic_evidence": "...",
  "decentralized": 5,
  "decentralized_evidence": "...",
  "defensive": 4,
  "defensive_evidence": "...",
  "differential": 3,
  "differential_evidence": "...",
  "total": 17
}
```

**Consequence:** T4 (component asymmetry) and a component-aware values-bias audit are **fully activatable**.

Note: Entity names in the original inventory were slightly simplified. "AI Cryptographic Oracle" appears in the data as "AI cryptographic oracle with zero-knowledge IoT auditing and jury-DAO".

---

## Entity Assessments

### 1. Community-Governed AI Mesh Systems
**Composite:** 21 | **d/acc:** 17 (D5 / Dec5 / Def4 / Diff3) | **Transformative:** 4  
**Group:** Decentralized & Democratic Institutions  
**Source quote:** "communities shaped by displacement, colonization, and exclusion are building decentralized, care-centered mesh networks. These relational systems are trained on locally governed data, stewarded by Indigenous and racialized trust circles, and guided by protocols rooted in consent, dignity, and interdependence—not control."  
**Assessment version:** recovery-pass-01-20261221  
**Reviewer:** system (bounded recovery)

#### Governance Lag
- **Status:** absent
- **Rationale:** No quote or research field directly addresses the gap between entity trajectory and institutional capacity to oversee it. Barriers discuss "governance scalability" and "representation, conflict resolution, and accountability across distributed networks" — these are internal coordination challenges of the proposed system, not institutional lag relative to its deployment trajectory.
- **Confidence:** n/a

#### Irreversibility
- **Status:** absent
- **Rationale:** No quote addresses rollback cost, path dependency after deployment, or permanence of effects. TRL 4 and "no integrated system... has been fully implemented" describe current non-existence, not irreversibility upon future deployment.
- **Confidence:** n/a

#### Human Agency Impact
- **Status:** recovered (low-confidence directional)
- **Score:** Expands agency (directional; no 0–3 scale applied)
- **Rationale:** Source quote and mechanism explicitly center consent frameworks, community trust circles, local data sovereignty, and "protocols rooted in consent, dignity, and interdependence—not control." Democratic=5 and Decentralized=5 evidence reinforce distributed decision-making authority. This is the design intent of the entity, not an impact assessment of realized effects.
- **Supporting quote:** "guided by protocols rooted in consent, dignity, and interdependence—not control."
- **Source location:** source_quote; scores.dacc.democratic_evidence; scores.dacc.decentralized_evidence
- **Confidence:** medium (design intent is clear; realized impact is not observed)
- **Notes:** Recorded as directional expansion of agency at the design level. Does not claim measured outcome.

#### T7 check
- No high-consequence Stage 2 value recovered at a severity that would fire T7.

---

### 2. Universal AI Learning UnCommons (UALU)
**Composite:** 20 | **d/acc:** 17 (D5 / Dec4 / Def5 / Diff3) | **Transformative:** 3  
**Group:** Education, Development & Human Flourishing  
**Source quote:** "A federated, community-led network responsible for developing, maintaining, and auditing AI education tools. Overseen by councils including elders, learners, technologists, and ethicists to uphold justice and care."  
**Assessment version:** recovery-pass-01-20261221  
**Reviewer:** system (bounded recovery)

#### Governance Lag
- **Status:** absent
- **Rationale:** Barriers discuss institutional fragmentation and cross-border coordination difficulty. These describe barriers to *creating* UALU, not a lag between UALU's trajectory and external institutional capacity to govern it.
- **Confidence:** n/a

#### Irreversibility
- **Status:** absent
- **Rationale:** No discussion of rollback difficulty, lock-in, or permanent effects of deployment.
- **Confidence:** n/a

#### Human Agency Impact
- **Status:** recovered (low-confidence directional)
- **Score:** Expands agency (directional)
- **Rationale:** Explicit multi-stakeholder councils (elders, learners, technologists, ethicists), co-creation, community-led oversight, and bias-mitigation standards are designed to increase participatory control over AI education tools. Democratic=5 evidence is strong on this point.
- **Supporting quote:** "Overseen by councils including elders, learners, technologists, and ethicists to uphold justice and care."
- **Source location:** source_quote; scores.dacc.democratic_evidence
- **Confidence:** medium (design intent)
- **Notes:** Same caveat as entity 1 — design-level expansion, not measured outcome.

#### T7 check
- No T7 flag.

---

### 3. AI cryptographic oracle with zero-knowledge IoT auditing and jury-DAO
**(Inventory name: AI Cryptographic Oracle)**  
**Composite:** ~19 (per inventory) | **Group:** Decentralized & Democratic Institutions  
**Source quote:** "A hard-fork deployed AI cryptographic oracles tied to sensor roots for zero-knowledge IoT based auditing, quadratic-stake slashing to take on 'too-big-to-fail' cheaters, and a jury-DAO to retro-adjust balances."  
**Assessment version:** recovery-pass-01-20261221  
**Reviewer:** system (bounded recovery)  
**Note:** Full scores block not fully retrieved in this pass; assessment limited to available quote + mechanism text.

#### Governance Lag
- **Status:** not assessed
- **Rationale:** Insufficient retrieved research text to evaluate. Available mechanism describes post-crisis deployment ("post-Shadow Impact Crash") which *implies* a prior governance failure, but implication is not direct evidence of ongoing lag.
- **Confidence:** n/a

#### Irreversibility
- **Status:** not assessed
- **Rationale:** Quadratic slashing and retroactive balance adjustment via jury-DAO suggest the system is designed with *reversibility* of fraudulent outcomes in mind. No direct statement about irreversibility of the system itself.
- **Confidence:** n/a

#### Human Agency Impact
- **Status:** not assessed
- **Rationale:** Jury-DAO provides human override on automated decisions — suggestive of preserved agency — but full evidence package not retrieved for confident recovery.
- **Confidence:** n/a

#### T7 check
- No T7 flag from available text.

---

## Pass Summary

| Entity | Gov Lag | Irreversibility | Human Agency | Other recovered | T7 flag? |
|--------|---------|-----------------|--------------|-----------------|----------|
| Community-Governed AI Mesh Systems | absent | absent | recovered (expands, medium conf.) | — | No |
| Universal AI Learning UnCommons | absent | absent | recovered (expands, medium conf.) | — | No |
| AI cryptographic oracle + ZK-IoT + jury-DAO | not assessed | not assessed | not assessed | — | No |
| Moral Trade | not yet assessed | | | | |
| BCI Operating System | not found under that exact name; needs name resolution | | | | |

### Key finding from this pass

**Stage 2 dimensions (Governance Lag, Irreversibility) are not recoverable from the existing evidence quotes and research fields for these entities without inference.**

The extraction pipeline produced rich d/acc, transformative, actionability, and mechanism evidence. It did not produce statements that directly score or describe institutional lag relative to trajectory, or rollback cost after deployment. Human Agency Impact is partially recoverable as *design intent* (consent, multi-stakeholder control, local sovereignty) but not as measured impact.

This validates the architectural decision: Stage 2 recovery is evidence-bounded and will often correctly return `absent`. The T1–T8 MVP must operate primarily on observed fields (composite, d/acc components, transformative, tier changes) until new evidence is generated.

### Recommended next steps

1. Resolve exact names for remaining inventory entities (BCI Operating System, etc.) against curated.json.
2. Complete Moral Trade assessment when full record is retrieved.
3. Do **not** expand recovery via inference. If Stage 2 scores are needed, they require new research or re-scoring prompts, not reinterpretation of existing quotes.
4. Activate T4 using confirmed component scores; begin values-bias audit with component-level data.
5. Treat "absent" Stage 2 dimensions as visible unknowns in any escalation context (T5).

---

*Recovery Pass 01 partial results recorded 2026-12-21. Original observed records unchanged. All assessments are new versioned objects.*
