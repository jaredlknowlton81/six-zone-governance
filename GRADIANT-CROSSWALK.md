# Gradient Crosswalk: Consent vs. Admission

**Status:** Working note (Dec 2026)
**Resolves:** Terminology collision flagged in research/deltas/zone-0-admission-red-team-delta.md
**Related:** CONSENT-GRADIANT.md, ZONE-0-ADMISSION.md

---

## The Two Gradients

| | Consent Gradient | Admission Gradient
|---|---|---
| **Axis** | Pressure — how hard the system pushes when consent is at risk | Trust — how much the network has observed and verified
| **Home file** | CONSENT-GRADIANT.md | ZONE-0-ADMISSION.md
| **Moves with** | The agent's willingness | The network's observation of the agent
| **Direction** | Soft to hard (Rungs 1–3) | Unproven to rooted (seed-sprout-rooted)
| **Failure mode** | Exit obstruction (T1) | Binary admission collapsing into suppression

## Why They Don't Collide

They never govern the same decision. Consent gradient answers: *may this continue?* Admission gradient answers: *has this earned standing?* A Rung 3 transfer can fire on an agent at any admission state — full standing included. A sandboxed seed can invoke right-to-leave at any moment. The axes are orthogonal: one is about force applied to a relationship, the other about position earned within a collective.

## The Shared Shape

Both reject binary framing. Consent is not given/withheld but a pressure gradient. Admission is not in/out but seed-sprout-rooted. That parallel is the load-bearing insight: this architecture consistently refuses threshold logic wherever a spectrum would preserve agency and differentiation.

## Design Rule

When extending either gradient, do not merge the axes. A consent signal must never be used as an admission credential, and an admission state must never substitute for documented consent. The cross-product — e.g., "sandboxed agents require less consent" — is the failure mode both gradients exist to prevent.

## Open Question

Should the seed-sprout-rooted vocabulary be formally adopted in ZONE-0-ADMISSION.md, or does "provisional / full standing" already carry sufficient gradient semantics without importing new terms?
