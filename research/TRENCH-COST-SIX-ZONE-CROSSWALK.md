# Trench-Cost Sensitivity → Six-Zone Governance Crosswalk
## Physical Infrastructure Cost as a De Facto Rules-Layer Variable

**Date:** 19 December 2026  
**Status:** First-pass mapping from Alt Ordo / Powur Pecos County case study  
**Primary sources:** powur-node-presets.md (pi-brain, trench modeling at $35/ft); Alt Ordo Freedom Score methodology (rules-first weighting); six-zone canonical zone designations

### Canonical Zone Designations (working)

| Zone | Canonical working designation |
|------|-------------------------------|
| 1 | Identity and Membership |
| 2 | Personal Agency |
| 3 | Consent and Permissions |
| 4 | Collaboration |
| 5 | Resources and Infrastructure |
| 6 | Accountability and Oversight |
| 7 | Exit and Remedy |
| 8 | Escalation and Recourse |

*Authoritative reference: [research/SIX-TO-EIGHT-ZONE-RECONCILIATION.md](./SIX-TO-EIGHT-ZONE-RECONCILIATION.md). This crosswalk is the empirical layer.*

---

## 1. The Core Claim

**[Interpretation]**  
Physical infrastructure costs that are not themselves governed — trenching, permitting timelines, site-work premiums — function as de facto rules-layer constraints. They determine which legal permissions are economically exercisable and which are not. A zoning rule that permits residential compute is meaningless if the trench to the meter costs more than the annual hosting revenue. Governance that only regulates formal rules while ignoring cost-as-constraint systematically misreads the actual constraint surface.

This is the Zone 5 (Resources and Infrastructure) failure mode that the Agent Village V2 crosswalk flagged as unmeasured: differential access to physical resources shapes agency more than formal policy does.

---

## 2. Empirical Anchor: Pecos County Trench Modeling

From powur-node-presets.md (sourced Dec 2026):

| Variable | Value | Source |
|----------|-------|--------|
| Trench rate | $35/ft (dirt) | Groundmounts.com TX installer |
| 150 ft run | $5,250 | — |
| 300 ft run | $10,500 | — |
| Panel band (1.2–2.2 kW) | $2.50–$3.50/W installed | EnergySage Pecos + TX installer data |
| Rocky soil premium | +10% | Groundmounts.com |
| Slope premium | +5–10% | Groundmounts.com |

**Swing analysis [Confirmed from sourced numbers]:**  
Trench distance alone swings all-in cost by $5,250 — exceeding the panel array cost on the Entry tier ($3,600 at $3.00/W). At 150 ft, base-revenue payback stays under 4 years. At 300 ft, Entry-tier payback stretches toward 6 years on base revenue.

**Governance implication [Interpretation]:**  
The trench is not infrastructure. It is a permission with a price tag. Whoever controls the meter location, the right-of-way, or the trenching contractor controls the effective rules layer — regardless of what the county code says.

---

## 3. Six-Zone Mapping

| # | Phenomenon | Primary Zone(s) | Secondary / Cross-cutting |
|---|-----------|-----------------|---------------------------|
| 1 | Trench cost as siting constraint | **Zone 5 (Resources and Infrastructure)** | Zone 3 (Consent — who authorizes the physical intervention) |
| 2 | Cost-as-permission (economic exercisability of legal rights) | Zone 5 + Zone 6 (Accountability — measuring which rules are actually binding) | Zone 2 (Personal Agency — what the principal can afford to do) |
| 3 | Rocky/slope soil premiums as hidden governance | Zone 5 | Zone 6 (measurement of site-condition variance) |
| 4 | Meter location as chokepoint | Zone 5 | Zone 1 (Identity and Membership — utility relationship as membership) |
| 5 | 30-year baseload as irreversible infrastructure commitment | Zone 3 (Consent — irreversible commitments) + Zone 7 (Exit — stranded infrastructure) | Zone 5 |

---

## 4. Proposed Invariant

**[Proposed Invariant — I5]**  
No resource-layer decision (siting, trenching, metering, interconnection) shall be treated as cost-neutral or governance-neutral. Every physical intervention that carries a cost differential shall be logged as a constraint input alongside formal rules, with the cost differential treated as equivalent to a regulatory barrier of equal economic weight. Systems that govern only formal permissions while ignoring cost-as-constraint shall be flagged as incomplete governance.

**Rationale:** The Pecos trench data shows a single ungovernered variable swinging project viability by 40–60%. Formal rules-layer analysis (Alt Ordo's Freedom Score) would score Pecos 7.1/A and miss that the economic exercisability of that score depends on trench distance the score does not measure.

---

## 5. Crosswalk to Alt Ordo Freedom Score

| Freedom Score input | Governance character | Cost-as-constraint overlay |
|--------------------|--------------------|---------------------------|
| Tiny-home legality | Formal rule | Exercisable only if build cost ≤ hosting revenue horizon |
| Composting-toilet permission | Formal rule | Exercisable only if install + maintenance cost justified |
| Rainwater catching | Formal rule | Exercisable only if catchment/storage cost ≤ water-purchase alternative |
| Building-code requirements | Formal rule + cost | Permit fees, inspection timelines = direct cost; electrical permits for compute racks = the Pecos open question |
| Land price | Pure cost | No formal rule at all — cost IS the governance |
| Property tax | Cost + rule | Rate set by jurisdiction; amount set by assessed value |

**[Interpretation]**  
Alt Ordo's rules-first methodology is directionally correct but incomplete: it weights formal permissions without weighting the cost surface that determines whether those permissions are exercisable. The Freedom Score measures legal possibility; it does not measure economic possibility. A 7.1 score in Pecos with a 300-ft trench is not the same 7.1 as Pecos with a 150-ft trench.

---

## 6. Open Items

- [ ] Encode trench distance (150 ft / 300 ft) as explicit siting presets in Alt Ordo simulator crosswalk — partially done in powur-node-presets.md.
- [ ] Test whether Alt Ordo's county-level Freedom Score correlates with trenching/interconnection cost variance within a single county.
- [ ] Extend I5 invariant language into CANONICAL-REFERENCE.md if elevated.
- [ ] Instrument Zone 5 resource-capture metrics in next off-grid AI field experiment (Q1 2027 milestone 1).
- [ ] Verify whether Pecos County electrical permit for 16-GPU residential rack exists as formal rule or emerges only as cost/timeline (the PDF question).

---

*This document treats trench-cost data as empirical input to governance architecture, not as settled doctrine. The I5 invariant is a specification candidate. Where Alt Ordo's Freedom Score is silent on cost surfaces, the six-zone architecture's Zone 5 prior remains binding until tested.*
