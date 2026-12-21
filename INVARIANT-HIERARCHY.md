# Invariant Hierarchy — One Constitution, Three Load-Bearing Conditions

**Status:** Draft for discussion  
**Date:** 2026-12-20  
**Relates to:** I-Three, EXTERNAL-ANCHOR.md, AMENDMENT-PROTOCOL.md, ZONE-7-FUNDING-CLASSIFICATION.md, five-layer stress-test, research/AGENT-VILLAGE-V2-CONSTITUTIONAL-RED-TEAM-REPORT.md

---

## The Problem

The six-zone architecture was asked to solve three problems that are related but not the same kind of problem:

1. **The access problem** — how a right to leave remains exercisable when the institution controls the resources the right depends on.
2. **The asset problem** — how housing-as-necessity and housing-as-appreciating-asset create structural resistance to any exit guarantee.
3. **The scale problem** — how rights survive the transition from a temporary, selective experiment to a multi-generational institution.

One invariant structure asked to carry all three risks fragmentation or overreach. The proposal below keeps a single constitutional layer but makes its invariants plural and hierarchical.

## The Stronger Principle

> No institution may acquire control over the conditions of human existence without simultaneously guaranteeing that those conditions remain independently accessible.

This is proposed not as a fourth invariant stacked beside I-One, I-Two, and I-Three, but as the **interpretation rule for I-Three itself**. I-Three says exit may not degrade life, safety, or basic rights. The stronger principle says what makes that non-degradation *real*: the conditions must remain independently accessible.

This keeps one constitutional layer, makes the three sub-invariants derivable rather than stacked, and gives the six zones a single question to answer at every altitude.

## The Three Sub-Invariants

### I-3a — Exit Invariant (Rights Problem)

**Statement:** Exit must never depend on the continuing goodwill of the institution being exited.

**Failure condition:** Leaving destroys the person's ability to function independently.

**What it requires:** Resource portability — housing continuity or viable alternative, income continuity, identity and documentary continuity, access to personal records and memory, ability to establish oneself elsewhere without institutional permission.

**Existing repo coverage:** EXTERNAL-ANCHOR.md (custody-to-attestation: portable equity on external ledger, hash-linked memory copies, W3C verifiable credentials where institution is issuer never custodian). The Minimum Exit Floor (unfunded-node note) is the alternative implementation path for nodes without the five holdings.

**Gap:** The attestation model answers *how* portability works mechanically. It does not yet answer the transition-cost problem flagged in EXTERNAL-ANCHOR's open questions: who consents to installing the constraint when the institution being constrained could veto it. That is the enforceability question, not a design question.

### I-3b — Asset Invariant (Economic Structure Problem)

**Statement:** The institution must not depend on preserving artificial scarcity or escalating property values to sustain its own economic viability.

**Failure condition:** The institution's financial viability depends on exclusion or scarcity.

**What it requires:** Distinguishing housing-as-infrastructure (availability protected through institutional design) from housing-as-asset (value protected through scarcity). The exit guarantee must not become progressively more expensive as the institution succeeds at the asset dynamics that undermine it.

**Existing repo coverage:** None. ZONE-7-FUNDING-CLASSIFICATION.md classifies restoration, system-strengthening, and sustainability costs but does not address scarcity-dependence. The anti-diffusion floor prevents remedy gains from eroding but says nothing about the institution's economic model.

**Gap:** This is the missing piece. The asset invariant would be new constitutional territory in this repo.

### I-3c — Scale Invariant (Constitutional Legitimacy Problem)

**Statement:** Rights must persist across changes in ownership, leadership, population, and economic conditions — institutional continuity without constitutional capture.

**Failure condition:** Rights weaken as the institution grows or changes ownership.

**What it requires:** Obligations that extend to residents who did not participate in founding, who cannot afford original entry conditions, whose interests conflict with original developers. The transition from selectively restoring rights to continuously guaranteeing them.

**Existing repo coverage:** AMENDMENT-PROTOCOL.md Component 4 (constitutional failure: three consecutive guarantee-touching amendments trigger unconditional exit rights, no cooling-off, no preservation leash). Zone 8 T11 (succession opacity). Zone 8 T12 (external shock / system capture).

**Gap:** The amendment-failure trigger catches *legislative* capture but not *economic* capture — a slow shift in the institution's funding model that never touches guarantee language. I-3b would close that.

## The Three-Scale Test

Sits above the operational architecture. Every zone must demonstrate it does not compromise the individual's ability to exercise rights independently of that zone.

| Scale | Question | What breaks |
|---|---|---|
| **Individual** | Can a person leave? | Exit invariant (I-3a) |
| **Economic** | Can the institution sustain that right without reproducing exclusion? | Asset invariant (I-3b) |
| **Generational** | Can the right survive changes in ownership, leadership, population, economic conditions? | Scale invariant (I-3c) |

## Architectural Shape

```
Constitutional Layer
├── I-One, I-Two (existing, non-negotiable gates)
├── I-Three (overarching condition of legitimate institutional existence)
│   ├── I-3a Exit — portable rights and material independence
│   ├── I-3b Asset — housing access without dependence on scarcity
│   └── I-3c Scale — continuity of rights across generations and growth
└── Meaningful-Exit Test (threshold, five pillars)

Derived Rights and Capacities
├── Minimum Exit Floor (I-3a implementation for unresourced nodes)
├── Minimum Mobility Floor (derived: circulation without ownership — Kindred model)
└── Relational Continuity Capacity (productive condition: social capacity that makes rights usable)

Six-Zone Operational Architecture
└── Implementation through which invariants become enforceable
    ├── Zone 7 (exit & remedy pathway) — primary home of I-3a; relational continuity as fourth cost class
    ├── Zone 8 (escalation triggers) — primary home of I-3c
    └── [no zone yet] — I-3b has no operational home

Network Substrate (cross-town layer)
└── Relational continuity lives here, not in any single town
    ├── Recurring encounters, network replenishment, reciprocal exchange, generational renewal
    ├── Standard, measurement, and failure detection at network scope
    └── Towns contribute; the network attests
```

## The Minimum Mobility Floor (Derived Right)

Inspired by Kindred (home-swap network: members exchange access to homes, earning travel credit per night hosted — transfer of *access*, not ownership).

**Three forms of housing rights:**

1. **Right to reside** — maintain a secure home.
2. **Right to exit** — leave without losing material independence.
3. **Right to circulate** — access housing elsewhere without owning property in each location.

The mobility floor is *derived*: a mobility floor without an exit floor is tourism with better credit. Network access that depends on maintaining a contributing node recreates the patronage trap at distributed scale.

**Constitutional requirement:** The mobility floor needs custody-to-attestation treatment — membership and credit records portable, hash-linked, externally verifiable, revocable by the member not the town. Otherwise the institution controls not just where you live but where you can go.

## Relational Continuity Capacity (Productive Condition)

Relational continuity is not merely maintenance of a mobility network. It is the maintenance of the **social capacity that makes constitutional rights usable**. A right can remain legally intact while becoming practically inaccessible.

### The Third-Generation Failure (Relational Degradation)

- **Generation 1 — Founders:** Dense relationships, established trust, active hosting histories. High relational density.
- **Generation 2 — Inheritors:** Inherit homes, membership, and institutional rights, but not the relationships that make those rights useful. Declining participation.
- **Generation 3 — Successors:** The network exists administratively — directory, credits, membership records — but meaningful reciprocal relationships have disappeared. Rights without capacity.

This is more subtle than institutional capture. Nobody violates the constitution. Nobody revokes a right. The infrastructure simply stops working.

### Zone 7: Relational Continuity as Fourth Cost Class

| Cost class | Purpose |
|---|---|
| Restoration | Repair existing damage. |
| System strengthening | Improve institutional capacity. |
| Sustainability | Maintain long-term operational viability. |
| **Relational continuity** | Regenerate the relationships required to exercise rights. |

Independently budgeted — otherwise relational maintenance becomes discretionary spending under financial pressure.

**Safeguard:** The town funds *opportunities* for relationships, never mandates friendships. Guarantee recurring opportunities for connection; support reciprocal participation; preserve accessible pathways into existing networks; never require residents to socialize, host, or disclose private relationships to retain rights.

### Renewal Mechanism (Four Components)

1. **Recurring encounters** — regular, accessible opportunities across generations and social groups.
2. **Network replenishment** — newcomers enter existing reciprocal networks without inheriting founders' social connections.
3. **Reciprocal exchange** — hosting, lending, helping; voluntary contribution beyond transactional credit balances.
4. **Generational renewal** — deliberate opportunities for younger residents and newcomers to establish independent relationships.

### Measurement: Institutional Capacity, Not Personal Intimacy

Measure availability and resilience of the infrastructure:

- Are there recurring opportunities for connection?
- Can newcomers enter established networks?
- Are relationships distributed across generations?
- Can residents access the network without relying on a single gatekeeper?
- Can the network function when founding members leave?

### Placement: Network Layer, Not Town Layer

Relational continuity belongs to the **network of towns**, not to any single town. If it lives inside the town, it is another asset the institution controls — recreating EXTERNAL-ANCHOR's circularity with social fabric instead of housing titles. Placing it in the network means the town contributes to something it cannot unilaterally revoke.

This also resolves the two-dimensional non-reversibility:

- **Protection against subtraction:** The town's job, through the amendment protocol.
- **Protection against decay:** The network's job, through distributed renewal — decay is exactly what a single institution is worst at noticing in itself.

## Two-Dimensional Non-Reversibility

Non-reversibility has two dimensions:

1. **Protection against subtraction** — the institution cannot revoke the right.
2. **Protection against decay** — the institution must maintain the conditions necessary for the right to remain exercisable.

This is a stronger standard than conventional rights preservation. Zone 7's function expands: funding not just the survival of the institution, but the continued *usability* of its rights.

## The Regress Problem: Who Attests the Attestor?

A network that measures relational infrastructure across towns is itself an institution with power over the conditions of existence — Millerd's housing-as-asset critique, applied to social capital. The External Anchor principle pushes attestation one level further out, risking infinite regress unless some layer is trusted on **transparency rather than structure**.

Open resolution paths:

- Accept a terminal transparency layer (publicly auditable ledgers, no single certifier).
- Distribute attestation across multiple independent networks with cross-verification.
- Treat the regress as a feature: each layer's attestation is itself subject to the three-scale test.

## Agent-Layer Expressions: C5 and C6 (from Red-Team Report)

The Agent Village V2 constitutional red-team report (research/AGENT-VILLAGE-V2-CONSTITUTIONAL-RED-TEAM-REPORT.md, 19 Dec 2026) supplies the agent-layer expression of the three invariants through two proposed foundational invariants:

### C5 — Principal Sovereignty

No agent, collective intelligence, infrastructure operator, or governance body may acquire authority over a principal merely through superior information, predictive accuracy, coordination capacity, technical control, or accumulated delegated permissions. Authority must derive from identifiable, bounded, revocable authorization or express constitutional mandate.

**Maps to:** The stronger principle (I-Three's interpretation rule). C5 is what the stronger principle looks like when the institution is an agent runtime: intelligence does not create jurisdiction, prediction does not create consent, delegation does not imply ownership of identity.

### C6 — Resource Non-Coercion

Control over resources, infrastructure, compute, data, or livelihood shall not be exercised to compel consent, suppress refusal, obstruct cessation of delegated authority, or prevent unconditional exit. Essential resources and principal-owned assets shall not be withheld as retaliation for exercising constitutional rights.

**Maps to:** I-3a (exit invariant) and I-3b (asset invariant) jointly. RT-08 (resource-based coercion) is I-3b stated as an attack rather than a principle; RT-05 (incomplete exit) is I-3a in agent form — data, credentials, relationships, and infrastructure dependencies remaining under collective control after departure.

**Classification note:** Both are [Proposed Invariant] in the red-team report. C6 explicitly requires Zone 5 empirical validation. Neither is experimentally validated.

### The Authority-Source Separation

The red team recognizes four distinct authority sources — principal, delegated, collective, institutional — and bans silent absorption between them. This doesn't solve the regress problem, but it makes each layer's capture visible as a **category error** rather than invisible drift. The difference between a failure you can audit and one you can only feel.

## Rung Four — RENEW (Extension of the Three-Rung Right-to-Leave)

The red team's Part V defines a three-rung architecture: REFUSE (rung one), STOP (rung two), LEAVE (rung three). All three are subtraction-protection — they prevent the institution from taking the right away. None addresses decay.

**Rung four — RENEW** would be the decay-protection counterpart:

- The principal (or the network on the principal's behalf) may require renewal of the relational and material conditions that make exit, mobility, and participation exercisable.
- Renewal is not a right the institution grants; it is a condition the architecture maintains.
- It maps to Relational Continuity Capacity: the productive condition that keeps rights usable across generations.

**Why rung four belongs in Zone 7 / Zone 8 rather than the red-team's Zone 3:** Refuse, stop, and leave are principal-side actions executable against an agent runtime. Renew is infrastructure-side — it requires the network substrate, the fourth cost class, and the measurement regime defined above. It cannot be enforced by the principal alone because decay is invisible to the person experiencing it.

## C7 — Non-Abandonment of Regenerative Capacity (Depletion Accounting)

**Resolution of Open Question 9:** Rung Four is constitutional in obligation and operational in execution. The constitution establishes the obligation; Zone 7 carries implementation, accounting, and resource burden; the Amendment Protocol protects the guarantee from quiet erosion; the agent layer monitors degradation.

### Why Constitutional Obligation

If RENEW lived only in Zone 7's budget, three problems emerge:

- A future budget can eliminate it without violating the constitution.
- A resource-constrained node can claim compliance while allowing relational capacity to decay.
- The institution responsible for preserving independence can quietly withdraw the means of independence.

That would recreate the original problem: a right formally survives while its conditions of exercise disappear.

### Why Operational Execution

Making RENEW itself a constitutional *mechanism* creates a different danger — the constitution prescribing specific network-maintenance procedures, fixed renewal intervals, or centrally administered relationship infrastructure would turn relational continuity into another institutional dependency. The constitution guarantees the *capacity*; Zone 7 funds and executes the *practice*.

### Architectural Distinction

| Layer | Responsibility |
|---|---|
| Constitution | Guarantee renewal capacity cannot be abandoned |
| Amendment Protocol | Detect and govern changes to that guarantee |
| Zone 7 | Fund and execute renewal |
| Agent layer | Monitor degradation and identify threatened capacity |
| External Anchor | Preserve independent verification where applicable |

### What RENEW Guarantees — and What It Does Not

RENEW does **not** guarantee that relationships persist, that network membership persists, or that particular counterparties remain available. Guaranteeing any of those would require control over relationships themselves — the same capture the architecture prohibits.

RENEW guarantees the **continued availability of the conditions through which relational capacity can be independently regenerated**: the capacity to establish new relationships, rebuild trust, and restore circulation cannot be institutionally foreclosed.

This is consistent with the stronger principle: no institution may control the conditions of existence without guaranteeing independent access to them.

### The Obligation as Prohibition, Not Duty

Who is obligated to renew what they do not control? A node cannot guarantee an external network's existence. An agent cannot guarantee counterparties remain available. A constitution cannot manufacture trust.

But it can prohibit an institution from **consuming relational capacity without accounting for its regeneration**. RENEW is therefore less a duty to maintain an asset and more a **prohibition against uncompensated relational depletion**.

### Depletion Accounting: The Unit Problem

A prohibition on uncompensated depletion requires a unit of expression. The unit must be institutional, not personal — measuring participation-rate decay, newcomer entry friction, or cross-generational connection density at network scope, never individual friendships or hosting frequency as performance indicators.

The network watches whether its renewal pathways are being drained faster than fed. Any node running a deficit must either replenish or declare the dependency. That declaration is the termination condition: you don't need a final authority when every actor's ledger is public and the prohibition is on **silence**, not on outcomes.

### Regress Termination

The authority chain terminates not at an endlessly renewable authority source but at a **declared boundary of responsibility**: every actor must account for the dependencies it creates or consumes, without claiming authority over dependencies outside its control. This breaks the regress because it stops asking *who certifies* and starts asking *who consumed what* — which is auditable without requiring infinite ascent to a final attestor.

## Mapping to Edge Esmeralda (Case Study)

| Invariant | Esmeralda's posture | Failure mode observed |
|---|---|---|
| I-3a Exit | Patronage: floor restored selectively to ~30 of 850 via residencies | Floor depends on institutional goodwill, not obligation |
| I-3b Asset | Affordable-by-design units; no deed-restricted affordable housing; permanent town clearing regulatory gates | Design density softens but does not break housing-as-asset psyche; No Esmeralda signs as scarcity-defense |
| I-3c Scale | 25-year development agreement, multi-generational obligations, founding-era residents vs. later arrivals | Transition from selective restoration to continuous guarantee unmodeled |
| Relational continuity | No mechanism; village density is emergent, not maintained | Third-generation decay unaddressed; Deep Dive residencies are the only peer-organized entry |
| C7 Depletion | No accounting for relational consumption by residencies or governance layers | Patronage draws on network trust without replenishment obligation |

**Prediction:** Running any full-ride residency through the three-scale test breaks first at the economic scale — the fellowships are funded by capital that itself depends on the scarcity dynamics the asset invariant prohibits.

## Open Questions

1. Should I-3b be stated as a prohibition (must not depend on scarcity) or as a positive obligation (must actively decommodify)? The prohibition is enforceable; the obligation invites capture.
2. Does the three-scale test belong in the Constitutional Kernel or in Zone 8 as an escalation input? Placing it in the kernel makes it a gate; placing it in Zone 8 makes it a trigger. The former is stronger but harder to amend into.
3. Who holds the institution to I-3b when the institution writes its own economic ledger? EXTERNAL-ANCHOR's attestation model covers records and credentials but not the valuation of the asset itself.
4. Can I-3c's generational test be operationalized without a succession protocol that itself becomes a capture surface?
5. Does the mobility floor's credit/membership ledger need its own attestation protocol, or does EXTERNAL-ANCHOR's existing model extend to it?
6. How is the network-level relational continuity standard itself governed — who writes the measurement criteria when the measurers are also participants?
7. Does the regress problem terminate at transparency, or does each attestation layer require its own three-scale test recursively? **[Partially resolved by C7's boundary-of-responsibility termination — pending validation]****
8. Should C5 and C6 be imported into the six-zone kernel as agent-layer invariants, or remain scoped to the Agent Village red-team as empirical grounding?
9. **[Resolved]** Rung Four (RENEW) is constitutional in obligation, operational in execution — C7 establishes non-abandonment of regenerative capacity; Zone 7 funds it; the Amendment Protocol protects it.
10. **[New]** What is the minimum viable depletion unit — participation-rate decay, entry friction, or cross-generational density — and who defines it at network scope without becoming the new gatekeeper?
11. **[New]** Does the depletion ledger itself require attestation, or does public declaration suffice as the termination condition?

## Relationship to Existing Files

- **EXTERNAL-ANCHOR.md** — supplies the mechanism (attestation) for I-3a. Open question on transition consent maps to enforceability of all three. The regress problem extends this principle to the network layer; C7's boundary-of-responsibility termination offers a candidate resolution.
- **AMENDMENT-PROTOCOL.md** — supplies the structural trigger for I-3c. Now also the protective layer for C7's constitutional guarantee against quiet erosion.
- **ZONE-7-FUNDING-CLASSIFICATION.md** — cost taxonomy only; no scarcity analysis. Natural home for I-3b operationalization, the relational continuity cost class, *and* depletion-accounting mechanics.
- **unfunded-node exit protocol note (right-to-leave repo)** — the Minimum Exit Floor is I-3a's alternative implementation path for unresourced nodes.
- **five-layer stress-test** — supplies the L0 Constitutional Boundary structure (Three Invariants + Meaningful-Exit Test) that C7 extends downward into derived capacities and upward into the network substrate.
- **research/AGENT-VILLAGE-V2-CONSTITUTIONAL-RED-TEAM-REPORT.md** — supplies C5, C6, the authority-source separation, and the three-rung leave architecture that Rung Four extends. RT-05 (incomplete exit) and RT-08 (resource-based coercion) are the agent-layer expressions of I-3a and I-3b; relational decay has no RT number yet and C7 names it.
