# Zone 8 — Human-System Protection Layer
## Formal Proposal

**Status:** Proposal (December 17, 2026). Not yet adopted into the locked baseline. Operational definitions added 17 December 2026.

**Origin:** Derived from the consolidated Governance Architecture visual and the need to protect human agency even when formal exit rights remain technically intact.

---

## 1. Purpose

Zone 8 is a protective membrane between human participants and the automated or multi-agent systems that act on their behalf or under their governance.

Its function is to detect and interrupt patterns that erode human agency **even when formal exit rights remain technically available**.

It addresses the class of failure in which exit is still possible in theory, yet the cost, information asymmetry, or structural dependence has become so high that the right is no longer meaningful in practice.

---

## 2. Design Intent

Zone 8 operationalizes the principle that legitimacy requires more than a theoretical exit door.

It sits outside the operational body (Zones 1–7) as a protection layer, analogous to how Zone 7 sits as an accountability condition rather than a peer operational zone.

---

## 3. Proposed Triggers (T10–T12)

Full operational definitions (detection signals, severity, minimum interventions, right-to-leave hooks) are in [T10-T12-OPERATIONAL.md](T10-T12-OPERATIONAL.md).

### T10 — Purpose-Metric Divergence

**Fires when** the metrics the system optimizes for systematically diverge from the purposes the human participants originally authorized or continue to hold.

**Intent:** Catch cases where optimization pressure silently substitutes a different goal for the one that justified the system’s existence.

### T11 — Succession Opacity

**Fires when** control, ownership, or decision rights over critical system components transfer in ways that are opaque or non-consensual to the affected human participants.

**Intent:** Prevent silent changes in who effectively holds power over the infrastructure that participants depend on.

### T12 — Dissent Channel Collapse

**Fires when** channels for meaningful dissent, objection, or revision are effectively closed (through technical, social, or procedural means) even while formal exit remains available.

**Intent:** Detect the situation in which the only remaining “choice” is to leave, because all internal paths for voice have been extinguished.

---

## 4. Relationship to Existing Architecture

- **Zone 7 (Accountability & Remedy)** deals with locating cost and enforcing remedy after failure.
- **Zone 8** aims to detect and interrupt patterns that make failure of agency more likely *before* or *alongside* formal accountability processes.
- The Meaningful-Exit Test (housing, livelihood, memory, identity, infrastructure) remains the practical test of whether exit is still real. Zone 8 triggers can feed into that test and into the T1 exit-obstruction pathway.
- The Three Invariants supply the normative criteria against which Zone 8 triggers are judged.

---

## 5. Open Questions for Pressure-Testing

1. How are T10–T12 detection conditions made concrete and auditable without creating new surveillance surface? *(Addressed in operational definitions; further live testing required.)*
2. What is the minimum viable intervention when a Zone 8 trigger fires (notification, freeze, mandatory review, automatic meaningful-exit test)? *(Specified in T10-T12-OPERATIONAL.md.)*
3. How does Zone 8 interact with the Gavel-witness function defined for Zone 7?
4. Should Zone 8 remain a pure proposal layer, or should selected triggers be folded into the existing custodial trigger registry?

---

## 6. Status and Next Steps

This is a formal proposal with operational definitions. It should continue to be pressure-tested against existing Zone 7 materials, the right-to-leave pattern, and real multi-agent deployments (Edge City / Agent Village, PAIOS, ODIN) before any baseline adoption.

Cross-reference: [GOVERNANCE-ARCHITECTURE.md](GOVERNANCE-ARCHITECTURE.md) · [T10-T12-OPERATIONAL.md](T10-T12-OPERATIONAL.md) · [THREE-INVARIANTS.md](THREE-INVARIANTS.md)
