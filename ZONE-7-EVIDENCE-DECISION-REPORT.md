# Zone 7 Evidence and Constitutional Decision Report
## Date: December 13, 2026
## Status: Research deliverable. Does not modify SPEC.md.
## Baseline preserved: SPEC.md Locked Baseline December 12, 2026 (Revision 4) untouched.

---

## Stage 1 — Evidence Audit

Four citations tagged [verify] in ZONE_7_INSPIRATION.md, evaluated for whether the source supports the exact claim, needs qualification, or is incorrectly cited.

### 1.1 Certificate Transparency RFC Number

**Claim as written:** Merkle trees; Certificate Transparency (IETF RFC 6962); append-only logs; signed checkpoints; consistency proofs.

**Finding: Needs qualification. The RFC number is stale.**

RFC 6962 (June 2013) was experimental and has been obsoleted by RFC 9162, Certificate Transparency Version 2.0 (December 2021). The architectural claims the document relies on survive the supersession: append-only Merkle tree, signed timestamps, consistency proofs, and independent monitors remain the core of 9162. But any citation should read "RFC 9162 (obsoleting RFC 6962)" or simply cite 9162.

**Additional qualification:** 9162's abstract states clients should eventually refuse unlogged certificates, but that enforcement is browser policy, not a protocol requirement. The document's stronger claim — that tamper-evidence makes lies detectable by any independent party — is accurate for the mechanism but overstates the ecosystem assumption. 9162 assumes a global, well-resourced monitor ecosystem. Zone 7's monitors may be fewer and less resourced. The document already flags this as an open question (minimum viable witness set undefined); that flag stands and is a genuine research gap, not a solved problem.

**Recommendation:** Replace RFC 6962 with RFC 9162 throughout. Retain the open-question flag on monitor ecosystem assumptions. No change to the architectural borrowing.

### 1.2 Ostrom's Seventh Design Principle

**Claim as written:** "I believe minimal recognition of rights to organize is Ostrom's own seventh design principle, so 'a seventh principle' is ambiguous; use distinct wording."

**Finding: The verify tag is self-aware and correct. The attribution is right; the numbering is contested.**

Ostrom's eight design principles appear in *Governing the Commons* (1990). Principle 7 is commonly rendered as "Minimal recognition of rights to organize" — the community's right to devise its own institutions is not challenged by external governmental authorities. That mapping is sound.

However, the principle numbering varies across Ostrom's own works and secondary literature. Some presentations number differently or fold principles together. The document's instinct — that saying "a seventh principle" is ambiguous — is the right call. The safer formulation: "Ostrom's design principle on minimal recognition of rights to organize (commonly numbered seven)."

**Secondary flag:** The document also notes polycentricity as a concept predates Ostrom. This is accurate. Polycentricity appears in political theory well before Ostrom's empirical work; her contribution was demonstrating it empirically in commons governance. The document already carries this caveat — retain it.

**Recommendation:** Use distinct wording as the document itself suggests. Cite *Governing the Commons* (1990) as primary; the 2009 Nobel lecture as secondary. Do not assert a unique canonical numbering.

### 1.3 FAA Just-Culture Framing

**Claim as written:** "I believe this is a real FAA framework, but confirm the agency itself describes its approach as 'just culture'; the term is also associated with other bodies of work."

**Finding: The suspicion is well-founded. The FAA does not officially brand its program "Just Culture."**

The FAA's actual framework is the Compliance Program (formerly the Compliance and Enforcement Program), which emphasizes corrective action over punitive enforcement for many violations. The two-axis taxonomy the document borrows — cause (honest error, negligence, deliberate misconduct, structural failure) crossed with post-event behavior (concealment) — resembles just-culture thinking but is a synthesis, not a direct FAA export.

"Just Culture" as a named framework is primarily associated with James Reason's work in aviation and healthcare safety, and with Eurocontrol's safety literature. Attributing it to the FAA specifically would be an incorrect citation.

**Recommendation:** Reword to: "Drawing on just-culture principles (Reason; Eurocontrol), as reflected in the FAA's Compliance Program emphasis on corrective action over punishment." This preserves the borrowing, credits the actual intellectual lineage, and accurately describes the FAA's role without misattributing the term.

**Agent-layer conflict flag (retained from source):** The taxonomy assumes a human actor whose intent can be inferred. An agent's "deliberate" action is output of training and configuration tracing to human design choices. This conflict stands as written and is one of the stronger open questions in the document.

### 1.4 POGO Whistleblower Protections

**Claim as written:** Project On Government Oversight (POGO) work on whistleblower accountability; institutional retaliation-prevention frameworks. Tagged: add a specific document.

**Finding: Incorrectly cited — no specific source provided.**

POGO does publish on whistleblower protection, but the document cites the organization, not a document. Without a specific title, date, or URL, the citation is unverifiable and does not meet the repo's fact-vs-claim standard.

**Recommendation:** Either (a) locate and cite a specific POGO publication — their work on the Whistleblower Protection Act, on retaliation case patterns, or on institutional frameworks — or (b) generalize the attribution to "whistleblower-protection literature (POGO among sources)" and drop the organizational claim. Option (b) is faster; option (a) is stronger if a suitable document exists.

**Core finding stands regardless:** A system that protects evidence but not the person producing it has only partially protected truth. That is a sound inference from the broader literature, not dependent on the specific POGO citation.

### 1.5 Audit Summary

| Item | Verdict | Action |
|------|---------|--------|
| RFC 6962 | Stale number, mechanism sound | Cite RFC 9162 |
| Ostrom P7 | Attribution right, numbering contested | Use distinct wording |
| FAA Just Culture | Term misattributed | Credit Reason/Eurocontrol; FAA as Compliance Program |
| POGO | No specific source | Cite a document or generalize |

None of the four findings undermine Zone 7's architectural borrowing. All four are citation hygiene. The evidence layer is usable after these fixes.

---

## Stage 2 — Zone Seven Constitutional Decision

### 2.1 The Two Models

**Model A — Seventh Zone:** A distinct institutional layer with its own authority, responsibilities, and peer standing alongside Zones 1–6. Zones negotiate with it through normal handoff and consent machinery.

**Model B — Kernel Property:** A constitutional constraint operating across all six zones, sitting inside the Constitutional Kernel (Zone 1) as a property every zone must satisfy — analogous to the non-delegable owner veto (Das EP-51) — rather than as territory peers negotiate with.

### 2.2 Evaluation

**Independence test.** Model A routes accountability through the same six-zone handoff and consent machinery that Zone 7 would review. A zone under review could obstruct access to the reviewer through ordinary T1-style exit obstruction. Model B, by sitting in the kernel, is reachable without passing through the reviewed authority's consent gates. Model B passes the independence test; Model A fails it by construction.

**Silo test.** Model A creates a seventh institutional center with its own appointment, funding, and quorum politics — a new locus of power that itself requires oversight (the recursion problem in ACCOUNTABILITY.md Section 11). Model B distributes the constraint rather than concentrating it, though it still requires a Contest Authority for operational review — that authority is an instrument of the property, not a peer institution.

**Complexity test.** Model A adds a zone map entry, new interfaces, and peer-negotiation overhead. Model B adds a kernel invariant and one operational instrument (Contest Authority). Model B is leaner.

**Precedent test.** The existing spec already uses the kernel-property pattern: the Constitutional Invariant ("No authority should become the sole surviving interpreter of the legitimacy of its own decisions") is non-delegable, non-scopable, non-expirable, and sits in Zone 1. The anti-diffusion floor and meaningful-exit test in ACCOUNTABILITY.md are already written as kernel-level invariants. Model B is consistent with the spec's own established pattern; Model A would be the departure.

### 2.3 Decision

**Adopt Model B — kernel property — as the draft lean, consistent with ZONE_7_INSPIRATION_RESTRUCTURED.md.**

Zone 7 is not a seventh zone. It is a cross-cutting constitutional property: liability follows exercised power, enforced as a kernel invariant with the Contest Authority as its operational instrument, appointed and funded outside the six-zone loop (sortition from a sealed endowment per the restructured draft).

**Practical enforcement test (from restructured draft, retained):** If a zone's leadership tries to block a contest filing, that attempt is automatically a T8 policy review trigger plus an anti-retaliation violation, with no discretion involved.

**Open item carried forward:** The terminology in ACCOUNTABILITY.md still says "Proposed Zone 7" throughout. On promotion, rename to "Accountability & Remedy Layer" or "Accountability Property" to match the decision. The restructured document already uses cross-cutting language; ACCOUNTABILITY.md needs the pass.

### 2.4 What This Decision Does Not Settle

- T9 evaluation against T1–T8 (Stage 3 gate).
- Contest Authority independence model beyond the sortition draft.
- Meaningful-exit test pressure-testing.
- The recursion: who enforces the enforcer when the accountability layer itself fails. Candidate approaches in ACCOUNTABILITY.md Section 11 remain unadopted.

---

## Stage 3 — Integration Boundary

### 3.1 ACCOUNTABILITY.md Status

Remains explicitly marked as research proposal. Not adopted into SPEC.md baseline. The following gates must clear before any promotion consideration:

1. **T9 vs T1–T8 evaluation.** ACCOUNTABILITY.md defines T9 (Witness Independence Failure) with a remedy clause, but SPEC.md's T1–T8 registry has no T9 entry in its primary table — T9 appears in Section 2's full registry and Section 4's architectural requirements, yet the remedy-routing table in ACCOUNTABILITY.md Section 7 treats T9 as established. The spec and the proposal disagree on T9's status. Resolve before integration.
2. **Contest Authority independence.** The sortition clause (pool criteria, selection method, endowment rules, conflict bar) is a draft. It has not been pressure-tested against capture, funding failure, or pool-shrinkage attacks beyond the companion T8 crosswalk.
3. **Meaningful-exit test.** Five holdings checked before exit declared clean. Not yet simulated against edge cases: partial obstruction (two of five holdings compromised), sequential vs simultaneous loss, or agent vs human nodes.
4. **Terminology decision formally recorded.** This report records it (Section 2.3). On SPEC promotion, the rename must be part of the revision.

### 3.2 SPEC.md Preservation Rule

SPEC.md Locked Baseline December 12, 2026 remains the constitution. Research drafts — ACCOUNTABILITY.md, ZONE_7_INSPIRATION.md, ZONE_7_INSPIRATION_RESTRUCTURED.md, CLEAR-VSA charters, ARC proposal — may challenge the constitution but do not silently become part of it. Promotion requires: (a) evidence audit cleared, (b) constitutional decision recorded, (c) integration gates evaluated, (d) explicit revision number increment.

### 3.3 Design Principle Affirmed

Do not let the sophistication of Zone 7's design become a reason to adopt it prematurely. The Contestable Closure proposal, the three cost classes, the anti-diffusion floor — all are well-constructed. None are load-bearing on the current baseline. The baseline functions without them. Adoption is earned by cleared gates, not by design quality.

---

## Recommendations

1. **Immediate (citation hygiene):** Update RFC 6962 → RFC 9162; reword Ostrom principle attribution; reattribute Just Culture to Reason/Eurocontrol with FAA Compliance Program as the operational instance; cite or generalize the POGO reference. Estimated effort: under one hour.
2. **Next (terminology):** Rename ACCOUNTABILITY.md's "Zone 7" references to "Accountability & Remedy Layer" to match the kernel-property decision. Do not promote.
3. **Then (T9 reconciliation):** Produce a one-page T9 status note reconciling SPEC.md's treatment with ACCOUNTABILITY.md's remedy-routing table. This is the highest-priority integration gate.
4. **Later (pressure-test):** Simulate the meaningful-exit test against partial-obstruction scenarios before any adoption discussion.
5. **Standing:** The recursion question (Section 11 of ACCOUNTABILITY.md) stays open. Do not adopt candidate approaches until the T9 reconciliation exists — the recursion is T9's problem applied to remedy.

---

## Unresolved Questions

1. Minimum viable witness set for consistency proofs when monitors are few and system-internal. (Carried from ZONE_7_INSPIRATION.md 3.1.)
2. Whether T9 is one track (witness independence + retaliation protection) or two. (Carried from 3.3.)
3. How the agent-layer failure category should be defined in the Just Culture taxonomy. (Carried from 3.4.)
4. How victim-defined repair is bounded without hollowing it out. (Carried from 3.5.)
5. Who enforces the enforcer. (Carried from ACCOUNTABILITY.md 11.)
6. Whether Das E23-S098 maps to T8 or leaves a structural hole. (Carried from SPEC.md open question 1.)
7. Edge City Bhutan (Mar 23–30, 2027) agenda relevance. (Carried from SPEC.md open question 4.)

---

## Notes for Next Baseline

- This report is a research artifact, not a spec revision. It does not increment SPEC.md's revision number.
- On the next SPEC revision, if Zone 7 material is promoted: increment to Revision 5, rename per Section 2.3, integrate only cleared gates, and append this report's evidence audit as an appendix or link.
- The four citation fixes (Section 1.5) are independent of the constitutional decision and can ship immediately without waiting for promotion.
