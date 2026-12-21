# Invariant Hierarchy — One Constitution, Three Load-Bearing Conditions

**Status:** Draft for discussion  
**Date:** 2026-12-20  
**Relates to:** I-Three, EXTERNAL-ANCHOR.md, AMENDMENT-PROTOCOL.md, ZONE-7-FUNDING-CLASSIFICATION.md, five-layer stress-test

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

| Scale | Question | What breaks
|---|---|---
| **Individual** | Can a person leave? | Exit invariant (I-3a)
| **Economic** | Can the institution sustain that right without reproducing exclusion? | Asset invariant (I-3b)
| **Generational** | Can the right survive changes in ownership, leadership, population, economic conditions? | Scale invariant (I-3c)

## Architectural Shape

```
Constitutional Layer
├── I-One, I-Two (existing, non-negotiable gates)
├── I-Three (overarching condition of legitimate institutional existence)
│   ├── I-3a Exit — portable rights and material independence
│   ├── I-3b Asset — housing access without dependence on scarcity
│   └── I-3c Scale — continuity of rights across generations and growth
└── Meaningful-Exit Test (threshold, five pillars)

Six-Zone Operational Architecture
└── Implementation through which invariants become enforceable
    ├── Zone 7 (exit & remedy pathway) — primary home of I-3a
    ├── Zone 8 (escalation triggers) — primary home of I-3c
    └── [no zone yet] — I-3b has no operational home
```

## Mapping to Edge Esmeralda (Case Study)

| Invariant | Esmeralda's posture | Failure mode observed |
|---|---|---
| I-3a Exit | Patronage: floor restored selectively to ~30 of 850 via residencies | Floor depends on institutional goodwill, not obligation |
| I-3b Asset | Affordable-by-design units; no deed-restricted affordable housing; permanent town clearing regulatory gates | Design density softens but does not break housing-as-asset psyche; No Esmeralda signs as scarcity-defense |
| I-3c Scale | 25-year development agreement, multi-generational obligations, founding-era residents vs. later arrivals | Transition from selective restoration to continuous guarantee unmodeled |

**Prediction:** Running any full-ride residency through the three-scale test breaks first at the economic scale — the fellowships are funded by capital that itself depends on the scarcity dynamics the asset invariant prohibits.

## Open Questions

1. Should I-3b be stated as a prohibition (must not depend on scarcity) or as a positive obligation (must actively decommodify)? The prohibition is enforceable; the obligation invites capture.
2. Does the three-scale test belong in the Constitutional Kernel or in Zone 8 as an escalation input? Placing it in the kernel makes it a gate; placing it in Zone 8 makes it a trigger. The former is stronger but harder to amend into.
3. Who holds the institution to I-3b when the institution writes its own economic ledger? EXTERNAL-ANCHOR's attestation model covers records and credentials but not the valuation of the asset itself.
4. Can I-3c's generational test be operationalized without a succession protocol that itself becomes a capture surface?

## Relationship to Existing Files

- **EXTERNAL-ANCHOR.md** — supplies the mechanism (attestation) for I-3a. Open question on transition consent maps to enforceability of all three.
- **AMENDMENT-PROTOCOL.md** — supplies the structural trigger for I-3c. Does not cover economic capture.
- **ZONE-7-FUNDING-CLASSIFICATION.md** — cost taxonomy only; no scarcity analysis. Natural home for I-3b operationalization.
- **unfunded-node exit protocol note (right-to-leave repo)** — the Minimum Exit Floor is I-3a's alternative implementation path for unresourced nodes.
- **five-layer stress-test** — L0 Constitutional Boundary is where this hierarchy would live.
