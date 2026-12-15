# Zone C Companion Amendment: The Non-Substitutive Care Check — Passing Condition
**Date:** December 15, 2026
**Status:** Proposal — pending independent review per AMENDMENT-PROTOCOL.md Component 1
**Amends:** CUSTODIAL-TRIGGERS-T1-T8.md, Zone C non-substitutive care check (T-C4 Mode 2 companion logic); cross-references ELYSIAN-FRACTURE-T1-AMENDMENT.md
**Related:** Elysian Model (Zone C scaffold definition), right-to-remain-capable principle, Movement Log (Zone 4)

## The Gap This Amendment Closes

The Zone C non-substitutive care check currently routes detected dependency to examination but defines no passing condition. Without one, the check can examine indefinitely — dependency gets noticed, logged, and never resolved. That converts a diagnostic into a permanent state, which is itself a form of the substitution the Elysian Model warns about: the system carries the load forever because no threshold exists for when it must stop.

This amendment supplies the missing threshold, anchored to the right-to-remain-capable principle: dependency in Zone C is permissible only while it is *trending toward independence on a defined schedule*.

## Amendment: Zone C Care Check — Passing Condition

### Definition

A Zone C arrangement passes its non-substitutive care check when three conditions hold simultaneously:

1. **Scheduled reduction:** The proportion of load carried by infrastructure is decreasing across consecutive Fracture Test cycles, measured by the initiation ratio and recovery test signals.
2. **Demonstrated transfer:** At least one capability the infrastructure previously carried has moved to human-initiated execution within the measurement window — evidenced by the knowledge-ownership signal scoring human-oriented without transcript access.
3. **Governable horizon:** The subject can state, in their own words, when the scaffold is expected to withdraw and what they will be able to do without it. The horizon must be concrete (a date, a milestone, or a capability threshold), not aspirational.

### Failure Condition

The care check fails when any of the following occurs:

- Load-bearing share is stable or increasing across two consecutive test cycles.
- No capability transfer is demonstrated within the defined window.
- The subject cannot articulate a withdrawal horizon, or the horizon has slipped across two consecutive cycles without a logged reason.

On failure: the arrangement enters a **capacity restoration review** (same mechanism as T-C4 Mode 3 remediation) before renewal or expansion. The review must produce a revised schedule or a justified reclassification — Zone C is not a permanent designation.

### What This Does Not Require

- Zero dependency at any moment. Scaffolding that carries load the subject has not yet built the capacity to carry is the legitimate function of Zone C.
- Immediate independence. The principle is directional, not instantaneous.
- Punishment for the subject. Failure triggers review of the *arrangement*, not sanction of the person. The subject's standing is preserved; the configuration is what gets examined.

### Relationship to the Right-to-Remain-Capable

The right-to-remain-capable principle (ELYSIAN-FRACTURE-T1-AMENDMENT.md) states that a governance arrangement must preserve the practical ability to function outside it. In Zone C, that ability is not present *yet* — it is the thing being built. The passing condition is what makes the building legible: without a measurable trend toward independence, Zone C is indistinguishable from permanent substitution wearing a care label.

### Cadence and Logging

- Care check evaluations run on the same schedule as Fracture Tests for the arrangement class.
- Results (pass / fail / trend direction) log to the Movement Log with the three condition scores.
- A failing check that is not followed by a restoration review within the defined window itself constitutes a T-C4 Mode 2 structural signal.

## Constitutional Compliance Check (AMENDMENT-PROTOCOL.md)

- **Component 1 — Independent Review:** This amendment adds a procedural threshold to an existing diagnostic check. It narrows no exit right. Independent review required before certification.
- **Component 2 — Participant Standing:** Any participant may invoke review. The subject of a failing check has automatic standing to contest the failure classification.
- **Component 3 — Retaliatory Amendment Check:** No exit-right narrowing. Presumption of voidness does not apply.
- **Component 4 — Constitutional Failure:** No threshold crossed.

## Open Questions

1. What is the minimum measurement window before a stable load-bearing share counts as failure — two cycles, or three?
2. Should the withdrawal horizon requirement differ between Zone C-for-recovery (person rebuilding after shock) and Zone C-for-augmentation (person extending capability)? The former may legitimately have a longer or softer horizon.
3. Can the care check's passing condition be evaluated by the same structurally isolated observer proposed for the Fracture Test, or does the contest-right safeguard require a different evidence channel here?
