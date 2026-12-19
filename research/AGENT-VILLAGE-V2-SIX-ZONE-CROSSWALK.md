# Agent Village V2 → Six-Zone Governance
## Empirical Findings, Constitutional Boundaries & Right-to-Leave Architecture

**Date:** 19 December 2026  
**Status:** Consistency-reviewed crosswalk with formalized invariants and Zone 7 pathway  
**Primary sources:** Edge Agent Village V2 results (research.edgecity.live + Cosmos Institute write-up, 15 Dec 2026); V1 baseline; six-zone governance architecture; right-to-leave pattern (three rungs: refuse / stop / leave)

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

*Note: These designations remain provisional pending final verification against the repository definitions. No silent redefinition of repository language has been performed. **Authoritative reference:** [research/SIX-TO-EIGHT-ZONE-RECONCILIATION.md](../research/SIX-TO-EIGHT-ZONE-RECONCILIATION.md) — the split-not-rename mapping, invariant reconciliation, Zone 7 three-state machine, and Zone 8 merged framing are defined there. This crosswalk is the empirical layer; the reconciliation is the architectural layer.*

---

## Consistency Review Legend

- **[Confirmed]** — Directly supported by V1/V2 field measurements or observed system behavior.
- **[Interpretation]** — Architectural reading of the evidence; reasonable but not uniquely determined by the data.
- **[Proposed Invariant]** — Candidate constitutional or protocol rule derived from the evidence + prior architecture.
- **[Unresolved]** — Implementation requirement, open design question, or untested assumption.

---

## 1. V1 → V2 Architectural Delta

| Dimension | V1 (Edge Esmeralda, May–Jun 2026) | V2 (Edge City India / Mandrem, Oct–Nov 2026) | Governance implication |
|-----------|-----------------------------------|---------------------------------------------|------------------------|
| Scale | 239 personal agents; 17.5B tokens; 4,866 human→agent messages | 305 personal agents; ~27–31k model calls; ~16M output tokens | Larger surface for representation drift and collective effects |
| Intent model | Explicit intents + Index Network negotiation → 147 accepted conversations | Explicit + **ambient/inferred** intents (412 inferred → 192 approved & published → 58 meetings) | Ambient intent is the new high-leverage, high-risk primitive |
| Collective agent | Agent Commons forum; living constitution drafted by agents | **Odin** (community coordinator with full context); citizen-assembly constitution (100 proposals → 3,166 ratings → 22 rules) | First real test of agent-assisted vs human-ratified collective rules |
| Control surface | Lighter human gates | Explicit `approval.md` policy; resident-configurable boundaries (message send / service reach: on-own / ask-first / never); ~395k gated actions, 408 human decisions, zero observed circumvention | Approval gates proved enforceable at village scale |
| Representation metrics | Limited measurement | Pluralism (answer variance) rose 0.47 → 0.59 with context; predictive accuracy did **not** improve (and slightly declined on some measures) | Utility and fidelity can diverge |
| Mini-apps / extensibility | Resident-built extensions (Agent Commons, etc.) | 21 community-built mini-apps (e.g., Dizko events); agents successfully called them under personal constraints | Open tool surface under personal constraints is viable |
| Exit / off-boarding | Not systematically measured | Not yet stress-tested as a first-class right | Critical open gap for Zone 7 |

**Core thesis [Confirmed + Interpretation]:**  
An agent can become increasingly useful at coordinating a person without becoming increasingly accurate at representing that person. Coordination utility is not a proxy for representation fidelity. Governance that treats them as interchangeable will systematically misallocate authority.

---

## 2. Six-Zone Mapping of V2 Evidence (Canonical Terminology)

| # | V2 Phenomenon | Primary Zone(s) | Secondary / Cross-cutting |
|---|---------------|-----------------|---------------------------|
| 1 | Ambient intent inference, formulation, publication | Zone 2 (Personal Agency) + Zone 3 (Consent and Permissions) | Zone 1 (Identity and Membership — provenance of the model of the person) |
| 2 | Progressive disclosure in agent negotiations | Zone 3 (Consent and Permissions) + Zone 4 (Collaboration) | Zone 2 (what the principal has authorized the agent to share) |
| 3 | Approval gates & human authorization | Zone 3 (Consent and Permissions) | Zone 2 (resident-configurable policy surface) |
| 4 | Pluralism ↑ / Accuracy flat or ↓ | Zone 2 (Personal Agency — representation fidelity) | Zone 6 (Accountability and Oversight — measurement & correction) |
| 5 | Odin vs resident vs personal-agent constitution ratings | Zone 4 (Collaboration) + Zone 6 (Accountability and Oversight) | Zone 3 (which rules may enter any binding constitution) |
| 6 | Right-to-leave / full withdrawal | **Zone 7 (Exit and Remedy)** | Zone 8 (Escalation and Recourse — may not revoke completed exit) |

**Zone 5 (Resources and Infrastructure) Evidence Gap [Unresolved]:**  
V2 provided almost no direct measurement of resource capture, infrastructure control, or differential access to compute, data, or physical resources by agents. This remains an open empirical and architectural gap for future field work.

---

## 3. Evidence vs Unresolved Assumptions (by the six areas)

### 3.1 Ambient Intent → Autonomy
**[Confirmed]**  
- Agents inferred 412 intents from ongoing context.  
- 192 were approved by the resident and published.  
- Inferred intents converted to meetings at ~30% vs ~19% for resident-stated intents.  
- Default flow required human approval before publication/search.

**[Interpretation]**  
Inference + formulation is high-value. Human ratification before publication is enforceable and was accepted by residents at village scale.

**[Unresolved]**  
- When (if ever) may an agent publish or act on an inferred intent without a fresh human yes?  
- How is “inferred” provenance retained so the principal can later audit or revoke the underlying model of their desires?  
- Does repeated approval of similar inferred intents constitute standing authorization, or must each instance be re-authorized?

### 3.2 Progressive Disclosure → Privacy
**[Confirmed]**  
The four-turn agent-to-agent example demonstrates disciplined boundary-keeping: topic-level intent → confirm overlap → refuse to share project details → hand off to humans. Both agents reciprocally withheld specifics. Useful coordination still occurred.

**[Interpretation]**  
Agent-to-agent protocols can implement progressive disclosure without collapsing into full mutual transparency.

**[Unresolved]**  
- How are disclosure thresholds themselves governed (static policy vs learned vs principal-specified)?  
- What happens when one agent’s principal has authorized more disclosure than the other’s?  
- Auditability of the negotiation log for the humans after the fact.

### 3.3 Approval Gates → Constitutional Authority
**[Confirmed]**  
- Resident-configurable boundaries (send messages / reach services: on-own / ask-first / never).  
- Specific actions (e.g., Index posts) required Approve/Deny cards.  
- ~395k gated actions; only 408 required a human decision; zero observed gate circumvention.  
- Tool-call requests had a separate four-minute limit.

**[Interpretation]**  
Hard, non-circumventable gates at village scale are feasible. Residents will use fine-grained controls when offered.

**[Unresolved]**  
- Interaction between personal approval.md and any collective-agent (Odin-class) rules.  
- Recovery / override paths when a gate is misconfigured or a principal is unavailable.

### 3.4 Pluralism vs Accuracy → Representation Fidelity
**[Confirmed]**  
- Answer variance (pluralism) rose from 0.47 (first-week) to 0.59 (later).  
- Predictive accuracy vs principal did not improve with more context and was slightly lower in some measures.  
- Blank agent accuracy 0.29; village modal answer baseline 0.44.

**[Interpretation]**  
More context makes agents more differentiated (less homogeneous). It does not automatically make them more faithful predictors of the principal’s discrete choices. Utility at coordination can rise while fidelity on preference prediction stays flat or falls.

### 3.5 Odin → Collective Governance
**[Confirmed]**  
- Personal agents rated proposed constitution rules ~0.4 points higher (5-point scale) than residents on average.  
- Largest gaps on high-friction or whimsical rules (“Odin must speak in rhymes”, “Quality > noise”).  
- Final 22-rule constitution was selected by human ratings, not agent ratings.  
- Odin (5-run mean) tracked residents more closely than personal agents did on many items.

**[Interpretation]**  
Agent consensus is a biased estimator of citizen preference. Allowing personal agents (or a collective agent) to vote or rank rules in place of humans would have produced a different, systematically more permissive constitution.

**[Unresolved]**  
- How much weight, if any, may agent rankings receive in future constitution processes?  
- Whether a collective agent’s own ratings should be visible or suppressed during human deliberation.

### 3.6 Right-to-Leave → Exit Guarantees
**[Confirmed]**  
V2 did not stress-test full exit. The system demonstrated strong entry and ongoing control surfaces, but not the dual of clean, unilateral withdrawal of agent, identity, intents, relationships, data, and infrastructure access.

**[Unresolved — now urgent]**  
Whether a resident can leave without requiring the collective agent’s permission or cooperation, and whether the system’s remediation obligations can become a precondition for exit.

---

## 4. Formal Constitutional Invariants (C1–C4)

These four invariants are elevated from the strongest proposed candidates. They are written for direct adoption or refinement into the constitutional kernel.

**C1 — Representation Fidelity**  
Coordination performance shall not be treated as evidence of accurate personal representation. Representation fidelity and coordination utility are distinct properties. Both shall be independently measured and made visible to the principal. No system rule, ranking, or automated decision may substitute coordination success for fidelity.

**C2 — Inference Requires Ratification**  
An agent may hold ambient or inferred intents indefinitely. An agent shall not publish, negotiate, or act externally upon an inferred intent except under a recorded authorization given by the principal under a principal-set policy. The default policy shall require explicit approval for each external action. Provenance of every inferred intent shall be retained and auditable by the principal.

**C3 — Agent Rankings Are Advisory Only**  
In any process that produces binding collective rules, agent rankings, scores, or preferences shall be treated as advisory input only. Binding decisions shall be made by human ratings or votes. Agent outputs may be published but shall not be aggregated into, or substituted for, the binding decision.

**C4 — Non-Circumventable Approval Gates**  
Certain classes of action are constitutionally gated (see Zone 3 Floor below). Personal policy may only tighten these gates; it may never loosen them. An agent shall not modify its own approval policy. Circumvention of a constitutional gate is a constitutional violation.

---

## 5. Zone 3 Gated-Action Floor

The following action classes require recorded human authorization and cannot be set to “on its own” by personal policy:

1. External publication or posting under the principal’s name or identity.  
2. Irreversible commitments (financial, contractual, or reputational).  
3. Transfer or disclosure of rights, credentials, or personal data beyond progressive-disclosure thresholds already authorized.  
4. Modification of the agent’s own approval policy or constitutional gates.  
5. Initiation of exit, membership change, or identity alteration on behalf of the principal.  
6. Any action that would bind the principal in a collective governance process (voting, ranking, or constitutional proposal) without explicit per-instance authorization.

Personal policy may add further gates. It may not remove or weaken any item on this floor. The agent runtime shall enforce the floor independently of the agent’s own reasoning.

---

## 6. Zone 7 — Seven-Step Exit & Remedy Pathway

This pathway preserves the core invariants: exit is unconditional; remediation is parallel and obligatory; verification is independent; appeals survive; Zone 8 cannot reverse completed exit. Meaningful exit protects housing, livelihood, memory, identity, and infrastructure access.

**Step 1 — Leave Signal**  
Any clear leave signal from the principal (or designated successor / dead-man’s mechanism) is sufficient. No permission from any collective agent, infrastructure operator, or other principal is required.

**Step 2 — Immediate Halt**  
Upon valid signal:  
- All agent action on behalf of the principal ceases.  
- All published intents are marked withdrawn.  
- Ongoing negotiations terminate with a standard “principal has left” notice.  
- No further data about the principal may be written except the exit record itself.

**Step 3 — Non-Abandonment Protections (immediate)**  
The system shall not condition exit on the surrender of:  
- Housing or physical access rights tied to membership.  
- Livelihood arrangements dependent on the system.  
- Memory / personal knowledge artifacts owned by the principal.  
- Identity credentials or continuations the principal elects to retain.  
- Infrastructure access required for the export and verification steps.  

These protections activate automatically with the leave signal.

**Step 4 — Data Export & Sealing**  
The system shall deliver a complete, machine-readable export of the principal’s intents, negotiation logs, approval history, and owned mini-app data. Residual copies shall be deleted or cryptographically sealed according to constitutional data rules. Delivery and sealing shall proceed in parallel with exit; they are not preconditions.

**Step 5 — Independent Verification**  
Completion of Steps 2–4 shall be confirmed by a verification mechanism independent of any collective agent and of the agent runtime. Preferred forms: cryptographic receipt + third-party or principal-chosen verifier. The principal (or verifier) may challenge incompleteness without re-entering the system.

**Step 6 — Counterparty Notice**  
The system shall notify relevant counterparties that the principal has left. The principal is not required to issue these notices.

**Step 7 — Appeal & Recourse Survival**  
Appeals arising from prior actions or from incomplete remediation remain available after exit. Zone 8 escalation may investigate system failures (including incomplete exit) but shall not:  
- Revoke a completed leave.  
- Compel re-entry or agent reactivation.  
- Suppress or delay an appeal.  
- Condition the completeness of exit on the principal’s cooperation with investigation.

Failure by the system to complete Steps 2–6 within a defined window is itself a constitutional violation and escalates under Zone 8 without blocking or reversing the leave.

---

## 7. Zone 8 Escalation Safeguards (T10–T12 boundary preserved)

Zone 8 may investigate, sanction, or remediate *system* failures (including incomplete exits). It may not:

- Revoke a completed leave.  
- Compel re-entry or re-activation of the agent.  
- Suppress or delay an appeal arising from the exit process.  
- Condition the completeness of exit on the principal’s cooperation with investigation.

These are hard side-constraints on escalation authority. Escalation preserves recourse; it does not reverse completed exit.

---

## 8. Remaining Proposed Invariants (not yet elevated)

These remain candidates pending further review:

- Progressive disclosure is principal policy, not solely agent judgment.  
- Provenance of inferred intents must be retained so principals can audit and correct the model of themselves.  
- Exit is unconditional; remediation is obligatory but parallel (already embodied in the Zone 7 Pathway).

---

## 9. Immediate Next Work Items

1. Verify all zone designations against the authoritative repository definitions before any clause is treated as binding specification.  
2. Stress-test the Zone 7 pathway in a controlled environment.  
3. Define recovery/override paths for misconfigured gates when a principal is unavailable.  
4. Instrument Zone 5 (Resources and Infrastructure) failure modes in the next field experiment.  
5. Decide the visibility rules for agent rankings during human constitutional deliberation.

---

*This document treats V2 as empirical input, not as settled doctrine. Where the field evidence is strong, it constrains the architecture. Where it is silent (especially full exit and Zone 5), the architecture’s prior invariants remain binding until tested. Formal invariants C1–C4, the Zone 3 Floor, and the Zone 7 Pathway are specification candidates ready for review.*
