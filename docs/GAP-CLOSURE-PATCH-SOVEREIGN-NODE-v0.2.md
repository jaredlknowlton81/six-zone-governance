# Gap-Closure Patch — Sovereign Node Governance Spec v0.1
**Date:** 2026-12-24  
**Target:** `docs/SOVEREIGN-NODE-GOVERNANCE-SPEC.md` (v0.1, Dec 21, 2026)  
**Source reviewed:** `pi-brain/research/sovereign-node/SOVEREIGN-NODE-ASSEMBLY.md` (v0.2, Dec 24, 2026)  
**Branch:** `gap-closure-sovereign-node-v0.2`

This patch closes four gaps identified in a side-by-side review of the assembly guide (pi-brain) and the governance spec (six-zone-governance). Each section states the gap, the prescribed change, and the rationale.

---

## Section 1 — Stale Open Item (Section 6, Item 1)

**Gap:** Open item 1 in Section 6 of the governance spec states that Seam 5 (T1 exit-event → Zone 4 log) requires recovering the T1 schema from pi-brain and drafting the adapter. Both the schema and the adapter code already exist in pi-brain.

**Change:** Replace Section 6, Item 1 with:

> Seam 5 (T1 exit-event → Zone 4 log) is partially closed. The schema lives at `research/agent-village/t1-exit-event-schema-dec-2026.md` and the adapter at `research/agent-village/t1_exit_adapter.py`, both in pi-brain. What remains is the bridge that writes adapter output as hash-linked Zone 4 entries. This is the first implementation task.

**Rationale:** The spec's open-item list must reflect repo state, not the state at draft time. Tracking a solved problem as open creates false work and hides the real remaining gap (the bridge).

---

## Section 2 — Event Classification (New Subsection under Section 4)

**Gap:** The assembly guide (Section 7) treats power loss of Node 1 as a T1-class exit event. The governance spec defines T10–T12 as energy-state alarms (throughput divergence, succession opacity, critical reserve breach) — not power loss itself. A dead primary could be a T1 exit, a T10 trigger, or both, with no resolution rule.

**Change:** Add to Section 4:

> **Power-loss classification:** Power loss or physical loss of Node 1 is classified as a T1 exit event by default, per the assembly guide's Section 7. T10–T12 may fire concurrently as energy-state alarms during the same outage but do not replace or suppress the T1 classification. The T1 adapter emits the exit event; the energy-state controller emits T10–T12 independently. Both land in Zone 4 as separate hash-linked entries.

**Rationale:** Without an explicit classification rule, implementers must guess whether a dead node is an exit or an alarm. The assembly guide already made the call operationally; the governance spec must ratify it so the two documents cannot diverge in implementation.

---

## Section 3 — Zone 4 Survival on the Secondary Node (Amends Section 2, Zone 4)

**Gap:** The governance spec requires the Zone 4 movement log to survive the node it describes, stored independently via S3 Object Lock or DarkMatter sealed proof bundles. The assembly's secondary node holds last-known-good copies of configs and procedures but does not specify hash-linked, independently stored provenance.

**Change:** Amend the Zone 4 homestead application:

> The secondary node's storage requirement expands: it must hold a hash-linked append-only log of all T1 events and T10–T12 firings, sealed with the same mechanism the primary uses, and that copy must be independently readable without the primary. S3 Object Lock remains the preferred off-node store when connectivity exists; the secondary's local copy is the offline fallback, not a substitute. The log's survival property is the property that makes Zone 4 meaningful — a provenance store that dies with the node it describes records nothing.

**Rationale:** The assembly's secondary node is the physical embodiment of non-abandonment (I3). If it cannot carry the provenance record, the governance layer's core evidence mechanism has no offline home. This is the one place where the physical design must meet the governance requirement or the invariants fail together.

---

## Section 4 — Meaningful-Exit Wiring in the Recovery Flow (Amends Assembly Guide Checklist)

**Gap:** The assembly guide's recovery checklist (Section 5) references the T1 adapter but never wires the meaningful-exit test's four verifiable fields into the operational steps. The human-layer pillars (housing, livelihood, memory, identity) plus infrastructure can be silently skipped during a recovery event.

**Change:** Add to the assembly guide's Section 5 recovery checklist, after step 8 (switch control surface to Mobile + Secondary):

> 8a. [ ] Evaluate the four verifiable fields — `memory_portable`, `memory_provenance_intact`, `identity_portable`, `infrastructure_intact` — using the T1 schema. Compute `meaningful_exit_pass`. Record the boolean result in the T1 event before declaring degraded mode active. A false result does not block the exit; it records the failure and offers recovery, preserving evidence, exactly as required by the six-zone spec-dec-2026 Revision 5.

**Rationale:** The Edge City exit-test crosswalk already established that housing and livelihood sit outside the machine-verifiable schema scope while memory, identity, and infrastructure-adjacent state are checkable. This step makes that boundary explicit in the operational flow: the machine evaluates what it can, records what it cannot, and never pretends a pass it did not compute.

---

## Section 5 — Companion Hardening Reference (Amends Assembly Guide Companion List)

**Gap:** The assembly guide's companion file list references `pi-brain-to-sovereign-node-mapping.md` but never states what hardenings that file mandates, leaving the secondary knowledge layer's non-negotiable requirements implicit.

**Change:** Add one line to the assembly guide's companion list or Section 3 (Secondary node software):

> The mapping file defines required hardenings for power isolation, firewall default-deny, and T1 provenance on the secondary knowledge layer. These three are non-negotiable at provisioning time, not optional polish.

**Rationale:** A reference that points to requirements without naming them is not a reference. Provisioning-time enforcement is the difference between a hardening that exists on paper and one that exists on the device.

---

## Section 6 — Framing Note: DIY Severance Package

**Gap:** The Zone 7 remedy pathway and T1 exit-event adapter implement machine-enforceable exit logic, but the documents never name the employment-law analogy that makes the structure legible. Without the frame, the five pillars, three invariants, and Zone 8 escalation read as abstract governance rather than as a concrete protection mechanism the operator can hold themselves to.

**Change:** Add as a framing note (not a normative amendment) to `SOVEREIGN-NODE-GOVERNANCE-SPEC.md` Section 4 or as a standalone note in the assembly guide:

> **Framing — DIY severance package.** The Zone 7 remedy pathway and the T1 exit-event adapter implement, in machine-enforceable form, what employment law calls a severance package. A corporate severance bundles livelihood continuity, non-disparagement as memory protection, reference as identity continuity, and sometimes relocation as infrastructure. This system does the same for a node: the secondary survival node is the income bridge, the immutable audit log is the non-disparagement clause that prevents the record from being rewritten after the fact, the credential revocation is the access termination that makes the separation real, and degraded sovereign mode is the continuation of essential services during transition.
>
> The three invariants map to severance law's core protections. I1 human dignity is the floor that no exit may worsen the departing party's condition. I2 non-reversibility is why gains transfer before access ends rather than after. I3 non-abandonment is the clause that the system retains responsibility for recurrence prevention.
>
> The meaningful-exit test is the functional equivalent of a release agreement's conditions: the exit is not complete until all five pillars are demonstrably met, and a false pass is recorded rather than hidden.
>
> Zone 8 escalation is the wrongful-termination remedy — an external authority that can reverse or correct an exit that breached the invariants.
>
> The key difference from corporate practice: here the departing party writes the package before the separation, and the machine enforces it without discretion. No negotiation under duress, no quiet carve-outs. That asymmetry — the leaver holding the pen — is the entire point of the right-to-leave architecture.

**Rationale:** Naming the analogy does three things. It makes the invariant structure testable against a body of law that has already litigated these questions. It gives the operator a familiar mental model for why each component exists. And it exposes the asymmetry that corporate severance never achieves: the person leaving drafts the terms, not the institution cutting them loose.

---

## Summary of Disposition

| Gap | Disposition |
|-----|------------|
| Stale Seam 5 open item | Resolved — schema and adapter exist; bridge remains as scoped first task |
| T1 vs T10–T12 classification | Resolved — T1 default, T10–T12 concurrent, both to Zone 4 |
| Zone 4 survival on secondary | Resolved — hash-linked append-only log required on secondary; S3 preferred when connected |
| Meaningful-exit wiring | Resolved — checklist step 8a added; false result records, does not block |
| Companion hardening opacity | Resolved — three hardenings named as non-negotiable at provisioning |
| Severance-package frame unnamed | Resolved — Section 6 framing note added; non-normative, aids legibility |

## What This Patch Does Not Do

- It does not implement the Seam 5 bridge (that is code, not spec).
- It does not amend the canonical SPEC.md locked baseline (Dec 12, 2026) — homestead-specific instances are labeled as such per Section 4's existing convention.
- It does not resolve Section 6, Item 4 (who operates the independent Zone 4 witness in a non-DarkMatter deployment) — that remains open for homestead context.
- It does not make Section 6 normative. The severance frame is explanatory; the invariants and pillars remain the enforceable text.

---

**Document control:** This patch is additive. It amends `SOVEREIGN-NODE-GOVERNANCE-SPEC.md` v0.1 in place upon merge and updates the assembly guide's checklist in pi-brain as a coordinated commit. Version and date both documents on merge.