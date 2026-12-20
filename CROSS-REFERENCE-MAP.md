# Cross-Reference Map: Six-Zone Governance as One System

**Date:** 2026-12-20
**Purpose:** Establish the architecture as one coherent governance system, not a collection of Markdown files. Classify documents by role, trace dependencies, and flag contradictions, missing links, duplicated authority, and unresolved dependencies.

---

## 1. Core Architecture: Zones 1-8

### Zones 1-6 (Base Infrastructure) — SPEC.md

- **Zone 1 — Constitutional Kernel:** Cedar forbid-rules. Two non-amendable invariants listed here: no sole interpreter of legitimacy; no cost externalization. (See Section 5 for the invariant collision.)
- **Zone 2 — Local Sovereignty:** Entra identities.
- **Zone 3 — Cross-Network Interoperability:** W3C verifiable credentials.
- **Zone 4 — Movement Log:** Sealed by S3 Object Lock or DarkMatter proof bundles (EXTERNAL-ANCHOR.md).
- **Zone 5 — Consent Gating:** Das EP-51, AgentCore separation-of-duties.
- **Zone 6 — Feedback and Escalation:** Gavel tiered autonomy, Agentic Circuit Breaker.

### Zone 7 — Accountability and Remedy Layer (Cross-Cutting)

Introduced in Revision 4. Not a seventh horizontal band — a layer laid over all six zones. Detects, attributes, routes, and closes the costs of governance failure. The Evidence Decision Report (ZONE-7-EVIDENCE-DECISION-REPORT.md) chose **Model B**: Zone 7 is a kernel property, not a distinct institutional layer. This gives the remedy machinery constitutional status.

Key files:
- ZONE-7-EXIT-REMEDY-PATHWAY.md — seven-step closure
- ZONE-7-HUMAN-WITNESS-PROTOCOL.md — human attestation for soft holdings
- ZONE-7-GAVEL-WITNESS.md — constitutional enforcement function
- ZONE-7-FUNDING-CLASSIFICATION.md — resourced vs. unfunded fork
- ZONE-7-RE-CONTESTATION.md — post-closure reopenings
- ZONE-7-EVIDENCE-DECISION-REPORT.md — constitutional audit
- ZONE-7-VISUAL-RENDERING.md, ZONE_7_INSPIRATION.md — evidence/simulation

### Zone 8 — Protective Membrane (Outside the Operational Body)

ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md. Catches T10-T12 triggers: purpose-metric divergence, succession opacity, dissent channel collapse. Interrupts agency erosion even when formal exit exists but is not meaningful in practice. Preemptive, not reactive.

---

## 2. Remedy Pathway

**ZONE-7-EXIT-REMEDY-PATHWAY.md** defines seven steps:

1. Scope and diagnose
2. Assess and prioritize
3. Design remedies
4. Resource and commit
5. Implement and integrate
6. Monitor and verify
7. Close and handover

Each step gates on the three invariants and the five-pillar Meaningful-Exit Test.

**Connection to right-to-leave:**
- MEANINGFUL-EXIT-BRIDGE.md (right-to-leave repo) operationalizes the five pillars — housing, livelihood, memory, identity, infrastructure — as the threshold closure must satisfy.
- UNFUNDED-NODE-EXIT-PROTOCOL.md (right-to-leave repo) supplies the Minimum Exit Floor for nodes the funding classification marks unfunded: memory continuity, identity continuity, unpenalized departure, consent revocation, independent contest. Housing and livelihood are deliberately omitted because they are assumed withheld.
- The fork between full test and floor test is decided by ZONE-7-FUNDING-CLASSIFICATION.md (actual resource access, not nominal budget) and disposed by the Gavel-Witness.

**Cost classes** (ACCOUNTABILITY.md): material — 30 days; moral — 14 days; structural — 60 days. Named owners per class. **Contradiction:** these deadlines appear in ACCOUNTABILITY.md but not in ZONE-7-EXIT-REMEDY-PATHWAY.md itself, which specifies no deadlines.

**Anti-diffusion floor:** liability routes to the actor holding narrowest decisive control at the moment of failure. A collective cannot sacrifice one member and call it procedural.

**Triggers T1-T9** escalate into Zone 8.

---

## 3. Human Witness Integration

**ZONE-7-HUMAN-WITNESS-PROTOCOL.md** is one permitted implementation of the Gavel-Witness function (ZONE-7-GAVEL-WITNESS.md) — not a separate authority. It covers the two soft holdings machines cannot verify:

- **Housing:** tenure secure against unilateral revocation; affordable relative to actual income; occupancy provable without hosting community cooperation.
- **Livelihood:** income survives exit intact; work dignified not coerced; credentials/reputation portable.

Three questions per holding: reversibility, control, correctability. Any "no" keeps closure provisional and auto-opens Zone 8 escalation.

**Integration points:**
- Gavel-Witness (ZONE-7-GAVEL-WITNESS.md): blocking authority over provisional closure, six independence requirements, mandatory substitution, contestable via T10 Witness Overreach.
- Evidence Decision Report (ZONE-7-EVIDENCE-DECISION-REPORT.md): upstream constitutional choice of Model B; the witness protocol inherits it but does not cite it.
- Re-contestation (ZONE-7-RE-CONTESTATION.md): three tiers — procedural error within 30 days; new material evidence, no window; continuing harm/retaliation auto-escalating to T9 freezing the owing zone's authority transfers. **Missing link:** re-contestation never names the Gavel-Witness despite sharing the closure-step contest surface.
- Sealed records (witness identity, timestamp, tenure type, three answers, evidence hash) feed EXTERNAL-ANCHOR.md.

**Gap:** RIGHT-TO-LEAVE-BRIDGE.md and MEANINGFUL-EXIT-BRIDGE.md both predate the Human Witness Protocol and do not acknowledge it, despite the bridge rule stating the five pillars sit above the zones as the evaluation threshold — which is exactly what the witness protocol operationalizes.

---

## 4. Three Invariants

**THE INVARIANT COLLISION — highest-severity flag.**

TWO different triads, both called "the three invariants":

| Source | I1 | I2 | I3 |
|---|---|---|---|
| THREE-INVARIANTS.md | Individual Exit Sovereignty | Decision Provenance | Structural Observability |
| ZONE-7-EXIT-REMEDY-PATHWAY.md, MEANINGFUL-EXIT-BRIDGE.md, ACCOUNTABILITY.md, ZONE-7-HUMAN-WITNESS-PROTOCOL.md | Human Dignity | Non-Reversibility of Gains | Systemic Non-Abandonment |

SPEC.md's Zone 1 lists yet a third pair: no sole interpreter of legitimacy; no cost externalization.

PATTERN.md (right-to-leave) cites an **Invariant 4 — Agency Preservation** that exists in neither triad.

**Consequence:** a closure gate could be evaluated against two different constitutional standards depending on which document the evaluator opens first. The Evidence Decision Report flagged terminology cleanup but the dual sets have not been reconciled. No reconciliation document exists.

---

## 5. Accountability Spine

Three documents form one enforceability chain:

1. **ACCOUNTABILITY.md** (governing principles): cost classes with named owners and deadlines; anti-diffusion floor; closure escalation to kernel on missed deadlines.
2. **EXTERNAL-ANCHOR.md** (evidence layer): S3 Object Lock WORM storage or DarkMatter proof bundles outside any zone's control. Zone 4's movement log is the artifact being audited and cannot certify itself — without the seal, every attestation is circular.
3. **ZONE-7-FUNDING-CLASSIFICATION.md** (fork decision): actual resource access determines full test vs. minimum floor; hosting community proposes, independent witness disposes.

ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md completes the spine by catching pre-failure patterns where exit is formally available but practically meaningless.

---

## 6. Right to Leave: Repository Connection

**right-to-leave repo:**
- PATTERN.md — philosophical root: three rungs (refuse, stop, leave), live clause that consent is continuous.
- MEANINGFUL-EXIT-BRIDGE.md — human-scale expansion of the five pillars.
- UNFUNDED-NODE-EXIT-PROTOCOL.md — starvation fallback.

**six-zone-governance repo:**
- RIGHT-TO-LEAVE-BRIDGE.md — hub file mapping PATTERN.md's rungs onto Zone 7's pillars and invariants; points at MEANINGFUL-EXIT-BRIDGE.md.
- T1 exit event schema operationalizes the pattern.

**Asymmetry:** six-zone-governance references right-to-leave more thoroughly than the reverse. The dependency is one-directional and incomplete — neither bridge knows ZONE-7-HUMAN-WITNESS-PROTOCOL.md exists.

**Dangling reference:** RIGHT-TO-LEAVE-BRIDGE.md cites CANONICAL-REFERENCE.md, which does not appear in the six-zone-governance file tree.

---

## 7. Document Classification

### Governing Principles
SPEC.md · THREE-INVARIANTS.md · ETHICS.md · AMENDMENT-PROTOCOL.md · PATTERN.md · ACCOUNTABILITY.md · EXTERNAL-ANCHOR.md

### Procedures
ZONE-7-EXIT-REMEDY-PATHWAY.md · ZONE-7-HUMAN-WITNESS-PROTOCOL.md · ZONE-7-GAVEL-WITNESS.md · ZONE-7-RE-CONTESTATION.md · ZONE-7-FUNDING-CLASSIFICATION.md · UNFUNDED-NODE-EXIT-PROTOCOL.md · T10-T12-OPERATIONAL.md · ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md · MEANINGFUL-EXIT-BRIDGE.md

### Evidence and Simulation
ZONE-7-EVIDENCE-DECISION-REPORT.md · ZONE-7-VISUAL-RENDERING.md · ZONE_7_INSPIRATION.md · docs/ZONE-7-8-SIMULATOR-SPEC.md · research/deltas/zone-7-delta.md · SECTION-13-DIAGRAM.md

---

## 8. Flags Summary

| # | Flag | Severity | Status |
|---|---|---|---|
| 1 | Dual invariant triads (THREE-INVARIANTS vs. remedy pathway set) | Critical — could break a closure decision | Unresolved |
| 2 | T10 = Witness Overreach (Gavel) vs. Purpose-Metric Divergence (Zone 8) | High — duplicated trigger ID, different semantics | Unresolved |
| 3 | PATTERN.md cites Invariant 4 (Agency Preservation) nonexistent in either triad | High | Unresolved |
| 4 | Human Witness Protocol orphaned from both bridge files | Medium — newest, most operationally critical file | Cross-reference pending |
| 5 | CANONICAL-REFERENCE.md referenced but absent from tree | Medium — dangling link | Unresolved |
| 6 | Remedy pathway specifies no deadlines; ACCOUNTABILITY.md does (30/14/60) | Medium — procedural hole in governing doc | Unresolved |
| 7 | Re-contestation does not name Gavel-Witness despite shared contest surface | Low-Medium — soft link should be hard | Unresolved |
| 8 | Simulator spec in docs/ while visual rendering at root | Low — split documentation home | Cosmetic |
| 9 | SPEC.md defines six zones only; Zones 7-8 exist only in satellite files | High — canonical spec does not govern the full architecture | Unresolved |
| 10 | No runtime code for any component | Structural — all spec | Simulator spec is nearest artifact |

---

## 9. Coherent Read

right-to-leave is the **constitutional claim** (the right).
Zones 1-6 are the **infrastructure** (the structure).
Zone 7 is the **remedy engine** (the machinery).
Zone 8 is the **circuit breaker** (the backstop).
The invariants are the **constitution** (the glue) — but the glue currently has two formulas.
The external seal is the **spine** that keeps the system from eating itself.

Four altitudes: strategic (right-to-leave), systemic (zones), operational (Zone 7), local (Zone 8 membrane). The fractures are in naming and cross-references, not in the underlying logic.

---

## 10. Recommended Next Actions

1. **Invariant reconciliation** — merge both triads into one canonical list; retag all citing documents. Highest leverage.
2. **T10 disambiguation** — assign distinct trigger IDs to Witness Overreach and Purpose-Metric Divergence.
3. **Cross-reference the Human Witness Protocol** in both bridge files (one-line fix, closes the orphan gap).
4. **Absorb Zones 7-8 into SPEC.md** so the canonical spec governs the full architecture.
5. **Add time-bound response requirement** for the human witness to prevent stall at the enforcement layer.
6. **Resolve or remove the CANONICAL-REFERENCE.md dangling link.**
7. **Build the simulator** (docs/ZONE-7-8-SIMULATOR-SPEC.md) as the pressure-test harness before Edge City Bhutan.

---

*Generated 2026-12-20 from repository state at commit time. This map should be updated whenever a Zone 7 or Zone 8 file is added, renamed, or retagged.*