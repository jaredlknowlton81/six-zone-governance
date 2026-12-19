# Trench-Cost Sensitivity → Six-Zone Governance Crosswalk
## Physical Infrastructure Cost as a De Facto Rules-Layer Variable

**Date:** 19 December 2026  
**Status:** Extended with OpenWorld Box power-draw variable  
**Primary sources:** powur-node-presets.md (pi-brain, trench modeling at $35/ft); Alt Ordo Freedom Score methodology (rules-first weighting); six-zone canonical zone designations; OpenWorld Box program page (Dec 17, 2026 launch)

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
| 6 | Unpublished compute load as hidden Zone 5 variable | **Zone 5** | Zone 6 (measurement gap — the number that would close the model) |
| 7 | Battery/inverter upsizing as cost cascade from load uncertainty | Zone 5 | Zone 3 (Consent — committing capital against an unknown draw) |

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

## 6. Extension: OpenWorld Box as Unknown Zone 5 Load

**[Unresolved — the measurement gap that I5 exists to close]**  
OpenWorld launched its residential program December 17, 2026. The OpenWorld Box power draw, GPU model, and duty cycle are unpublished. The only public signal is the hardware class it implies: a locked garage cabinet running inference, likely one or two datacenter-class GPUs. Proxy envelope: 600–1,200 W continuous with cooling overhead (RTX PRO 6000 at ~600 W, RTX 5090 at ~575 W).

**Why this is a Zone 5 governance problem, not just an engineering unknown [Interpretation]:**  

| Load scenario | Continuous draw | Battery implication (Powerwall 3, 13.5 kWh) | Cost cascade |
|---------------|----------------|-----------------------------------------------|--------------|
| Low (600 W) | Bridges ~4–5 hrs dark | Inverter + battery adequate as-is | Minimal added cost |
| High (1,200 W) | Bridges ~2–2.5 hrs dark | Needs supplemental storage or generator | +$3,000–$8,000 battery tier |
| Unknown (middle) | Planning band 2x wide | Host commits capital against a range, not a number | Consent problem under Zone 3 |

**The Zone 3 connection [Interpretation]:**  
Powur's model publishes wattage up front — the host consents to a known load. OpenWorld's model asks the host to consent to an unpublished load with a 30-year-class infrastructure commitment behind it (tokenization, $1B term sheet, 10,000-home target). Under C2 (Inference Requires Ratification) and the Zone 3 Floor item on irreversible commitments, an unpublished baseload is an unratifiable consent surface: the principal cannot give informed authorization for a draw they have not been shown.

**I5 extension [Proposed]:**  
Where a resource-layer input is unknown rather than merely costly, the governance gap is not just missing cost data — it is missing the data required for consent. Unknown load = unknown trench adequacy = unknown battery adequacy = unknown total cost surface. The invariant should read: no irreversible resource commitment shall proceed on an unpublished load profile. The burden of publication sits with the infrastructure provider, not the host.

**Testable prediction [Falsifiable]:**  
If OpenWorld publishes Box specs showing ≤600 W continuous, the I5-extension cost cascade collapses and the Pecos trench math holds as-is. If specs show ≥1,000 W, the 300-ft trench scenario's payback on Entry tier exceeds the 30-year term's early window, making the short-trench siting preset mandatory rather than optional. Either outcome is decidable from one published number.

---

## 7. Open Items

- [ ] Encode trench distance (150 ft / 300 ft) as explicit siting presets in Alt Ordo simulator crosswalk — partially done in powur-node-presets.md.
- [ ] Test whether Alt Ordo's county-level Freedom Score correlates with trenching/interconnection cost variance within a single county.
- [ ] Extend I5 invariant language into CANONICAL-REFERENCE.md if elevated.
- [ ] Instrument Zone 5 resource-capture metrics in next off-grid AI field experiment (Q1 2027 milestone 1).
- [ ] Verify whether Pecos County electrical permit for 16-GPU residential rack exists as formal rule or emerges only as cost/timeline (the PDF question).
- [ ] Monitor OpenWorld Box spec publication; run the I5-extension falsifiable test on first release.
- [ ] Add OpenWorld Box as a fourth preset tier in powur-node-presets.md once wattage is known, with both 600 W and 1,200 W scenarios.

---

*This document treats trench-cost data as empirical input to governance architecture, not as settled doctrine. The I5 invariant is a specification candidate. Where Alt Ordo's Freedom Score is silent on cost surfaces, the six-zone architecture's Zone 5 prior remains binding until tested. The OpenWorld extension adds the consent dimension: unknown load is not a missing spec, it is an unratifiable commitment.*
