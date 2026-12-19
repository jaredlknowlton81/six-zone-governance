# Six-Zone Native Dialogue & Governance Architecture
## Locked Baseline — December 19, 2026 (Revision 5: Eight-Zone Restructuring)

**Source:** Diagram shared in conversation (Dec 12, 2026). Functional zones, interfaces, governance boundaries, feedback escalation T1–T9. Accountability layer derived Dec 13, 2026. Eight-zone restructuring derived from Agent Village V2 constitutional stress test (Dec 19, 2026); authoritative mapping in `research/SIX-TO-EIGHT-ZONE-RECONCILIATION.md`.

**Status:** Spec only. No implementation. Revision 1 added T9 (epistemic trigger); Revision 2 adopted the Invariant Governance pattern as T9's primary design approach and added a research appendix; Revision 3 sketches Cedar forbid rules for the structural pattern (open question 7); Revision 4 adds the Accountability & Remedy layer (Zone 7) as Section 13, cross-cutting all zones; **Revision 5 restructures the zone map from six concentric layers into eight functional responsibilities**, adopts C5–C7 constitutional invariants, and specifies the Zone 7 exit state machine. The six-zone vocabulary is retired as canonical; the eight-zone designations are now the locked baseline. Prior six-zone names are preserved in the reconciliation file as historical reference, not as competing terminology.**

---

## 1. Zone Map

**Revision 5 decision:** The original six zones were concentric layers. The eight-zone map treats governance as functional responsibilities. This is a split, not a rename — see `research/SIX-TO-EIGHT-ZONE-RECONCILIATION.md` for the full crosswalk. Two responsibilities (Exit and Remedy; Escalation and Recourse) only became visible when exit was stress-tested.

### Zone 1 — Identity and Membership
Who belongs, how identity is established and maintained, provenance of the model of the person. Absorbs the identity-infrastructure content of former Zone 2 (Local Sovereignty's Entra mapping) and the membership dimension of former Zone 5.

### Zone 2 — Personal Agency
The resident's capacity to act, be represented, and retain authorship of their own decisions and the model of their desires. Home of representation-fidelity measurement (C1) and the ambient-intent ratification requirement (C2).

### Zone 3 — Consent and Permissions
Explicit scope, expiry, revocation of permissions. Prevent silent authority transfer. Home of the non-circumventable approval-gate floor (C4) and the gated-action floor. Absorbs former Zone 3 (Cross-Network Interoperability) and the consent half of former Zone 5.

### Zone 4 — Collaboration
Inter-agent and inter-resident coordination: negotiation, collective rule-making, Odin-class coordination. Agent rankings within collaboration are advisory only (C3). Absorbs the collaboration half of former Zone 5 and the collective-governance dimension of former Zone 6.

### Zone 5 — Resources and Infrastructure
Compute, data, housing, livelihood substrates, and differential access. **Evidence gap:** Agent Village V2 provided almost no measurement of resource capture or infrastructure control. C6 (Resource Non-Coercion) is identified but unvalidated pending field instrumentation. The Zone 5 orphan — community-level decision authority with no eight-zone home — is flagged as open question 10.

### Zone 6 — Accountability and Oversight
Detect-timestamp-preserve-route-review-remediate-verify-close workflow. T1–T12 trigger registry. Absorbs the feedback/oversight half of former Zone 6. Home of the anti-diffusion floor and cost-routing (Section 13).

### Zone 7 — Exit and Remedy
The right to leave, made meaningful. Three-state machine: EXIT_REQUESTED → EXIT_REMEDIATION → EXIT_VERIFIED. Exit is effective independently of remediation, cooperation, permission, or dispute resolution. Remediation is parallel and obligatory, never a precondition. Preserves five resource domains: housing, livelihood, memory, identity, infrastructure. Zone 8 may investigate but cannot reverse a completed exit. Full specification: Section 13 plus `ACCOUNTABILITY.md` and the ZONE-7 file set.

### Zone 8 — Escalation and Recourse
Independent recourse for system failures, including incomplete exits. Carries two framings: (a) human-system governance with T10–T12 triggers (purpose-metric divergence, succession opacity, dissent-channel collapse); (b) hard side-constraints — Zone 8 cannot revoke a completed leave, compel re-entry, suppress or delay an appeal, or condition exit completeness on cooperation with investigation. Full specification: `research/zone-8-human-system-governance.md`.

### Cross-Cutting Layer — Constitutional Kernel
Former Zone 1 (Constitutional Kernel) is not retired as a zone but repositioned as a cross-cutting layer underwriting all eight: the two kernel invariants (sole-interpreter prohibition; cost-bearer preservation), C5–C7, and the meaningful-exit test. It has no independent operational surface.

### Retired Terminology (historical reference only)
| Former designation | Disposition |
|--------------------|-------------|
| Zone 1 Constitutional Kernel | Cross-cutting layer (all eight zones) |
| Zone 2 Local Sovereignty | Split: identity → Zone 1; infrastructure bridge → Zone 5 |
| Zone 3 Cross-Network Interoperability | → Zone 3 Consent and Permissions |
| Zone 4 Movement Log & Evidence Provenance | Infrastructure service consumed by Zone 6 |
| Zone 5 Local Governance & Consent | Split: consent → Zone 3; collaboration → Zone 4; orphan → open question 10 |
| Zone 6 Feedback, Escalation & Remediation | Split: feedback/oversight → Zone 6; escalation → Zone 8; remediation → Zone 7 parallel process |

---

## 2. T1–T12 Escalation Trigger Registry

| ID | Trigger | Condition | Response |
|----|---------|-----------|----------|
| T1 | Exit Obstruction | Participant cannot leave freely or without penalty | Escalate for immediate examination of exit mechanism; resolve obstruction; verify exit is effective and non-punitive |
| T2 | Permission Persistence | Permissions remain after expiry or revocation | Purge; validate from-source access; contain unauthorized access; verify expiry or revocation enforcement |
| T3 | Clustered Exits | Multiple agents leave within relevant period | Investigate possible systemic causes without presuming causation; audit inter-agent dependencies; track departures as misconduct |
| T4 | Viability Failure | Community, subsystem, or governance arrangement fails | Investigate root cause; reorganize governance structure; reconstitute or sunset public quotient |
| T5 | Unresolved Reconciliation | Condition/reconciliation remains unresolved beyond applicable requirements | Preserve relative identity; unresolved differences; re-escalate; stop treating repeated escalation as resolution; preserve audit evidence |
| T6 | Verified Contradiction or Retry Exhaustion | Contradiction is verified or a process exhausts its prescribed retry budget | Stop treating repeated retries as resolution; preserve evidence; re-escalate with full context |
| T7 | Correlated Infrastructure Failure | Multiple failures appear active within shared infrastructure | Investigate common dependency; authorize intrusive recovery; meet the common dependency and track recovery and verification |
| T8 | Policy Review Trigger | Three consecutive deadline overruns within 30-day rolling window | Require witnessed policy review; preserve the most recent requirements; need cite-and-review records; require corrective action |
| T9 | Witness Independence Failure | System can no longer demonstrate consequential decisions remain independently reviewable by someone other than the authority exercising them | Restore independent witness capacity; apply proportionate restrictions on irreversible decisions during review |
| T10 | Purpose-Metric Divergence | Internal optimization metric diverges from stated purpose for two consecutive reporting cycles | Witnessed reconciliation; preserve both statements as audit evidence |
| T11 | Succession Opacity | Leadership transition without independently validated transfer of interpretive context | Freeze material protocol changes during review |
| T12 | Dissent Channel Collapse | No recorded dissent in two consecutive cycles where dissent was previously recorded | Investigate channel accessibility, not participant agreement |

**Assembly note:** No off-the-shelf component covers T1–T12 as a unified registry. Assemble from Gavel liveness monitor (SLA timers), Anthropic conflict-classification logic (T5/T6), custom dispute ledger (T7), custom taxonomy (T1–T4, T8), custom epistemic monitoring (T9), and Zone 8 research appendix (T10–T12).

### T9 Detection Conditions

- **Witness withdrawal:** A designated independent witness becomes inactive or withdraws.
- **Witness displacement:** A witness is excluded, bypassed, or rendered unable to challenge decisions.
- **Witness capture:** The witness becomes dependent on the authority they are supposed to scrutinize.
- **Witness succession failure:** The original witness disappears without an independently validated transfer of institutional context.
- **Interpretive monoculture:** Multiple participants remain, but all rely on the same interpretation of the system's original intent. Five people agreeing does not establish independent oversight if all five received their understanding from the same source.

### T5 vs T9 Distinction

| Dimension | T5: Unresolved Reconciliation | T9: Witness Independence Failure |
|-----------|------------------------------|----------------------------------|
| Failure | Conflict persists | Independent scrutiny disappears |
| Visibility | Usually observable | May be invisible |
| Participants | Still engaged | May be silent or absent |
| Primary risk | Inability to resolve disagreement | Inability to recognize drift |
| Required response | Reconciliation | Restore independent witness capacity |

T5 assumes a relationship under strain — someone objects, reconciliation remains unresolved, the system has an observable conflict. T9 can happen without conflict, without misconduct, and without a single failed transaction. Everyone follows the rules. Every handoff is authorized. Every movement is logged. Yet the person capable of recognizing that the system has drifted from its original purpose is no longer participating. The system retains its procedural memory while losing its interpretive memory.

### T10 vs T9 Distinction

| Dimension | T9: Witness Independence Failure | T10: Purpose-Metric Divergence |
|-----------|----------------------------------|----------------------------------|
| Failure | Independent scrutiny disappears | Incentive to question disappears while capacity remains |
| Visibility | May be invisible | Observable in metrics vs stated purpose |
| Primary risk | Inability to recognize drift | Inability to name drift |
| Required response | Restore independent witness capacity | Witnessed reconciliation; preserve both statements |

---

## 3. Governance Principles (1–7) + Constitutional Invariants

1. Dialogue is not authorization.
2. No objection recorded does not mean authorization.
3. Authority remains local unless explicitly and narrowly delegated.
4. Majority decisions cannot override reserved local authority.
5. Material protocol changes require technically effective, explicit consent and non-punitive process.
6. Material protocol changes require explicit consent from the parties whose consent is required.
7. Escalation must be evidence-based, reviewable, and accountable.

**Deployment requirement:** Deployment and implementation capabilities require independent verification.

### Constitutional Invariants (non-amendable by operational rule)

**I1 — Sole-Interpreter Prohibition:** No authority should become the sole surviving interpreter of the legitimacy of its own decisions.

**I2 — Cost-Bearer Preservation:** No authority may externalize the cost of its own governance failure onto the party whose agency it was obligated to protect.

**C1 — Representation Fidelity:** Coordination performance shall not be treated as evidence of accurate personal representation. Representation fidelity and coordination utility are distinct properties. Both shall be independently measured and made visible to the principal.

**C2 — Inference Requires Ratification:** An agent may hold ambient or inferred intents indefinitely. An agent shall not publish, negotiate, or act externally upon an inferred intent except under recorded authorization given by the principal under a principal-set policy. Provenance of every inferred intent shall be retained and auditable by the principal.

**C3 — Agent Rankings Are Advisory Only:** In any process producing binding collective rules, agent rankings, scores, or preferences are advisory input only. Binding decisions are made by human ratings or votes.

**C4 — Non-Circumventable Approval Gates:** Certain action classes are constitutionally gated (Section 5 Floor). Personal policy may only tighten these gates; never loosen them. An agent shall not modify its own approval policy. Circumvention is a constitutional violation.

**C5 — Principal Sovereignty:** The human principal retains ultimate authority over personal participation and delegation. No collective agent, coordination layer, or administrative process may claim, dilute, or condition this authority.

**C6 — Resource Non-Coercion:** Access to essential resources (housing, livelihood, memory, identity, infrastructure) must not be weaponized to prevent exit, punish withdrawal, or compel re-entry. **[Identified; unvalidated — Zone 5 evidence gap.]*

**C7 — Enforcement Independence:** The authority enforcing an exit must be independent of the authority being exited. **[Identified; unconfirmed pending red-team report completion.]*

The deepest failure isn't that someone changes the original intent. It's that the system eventually loses the ability to remember that the original intent could be questioned. A system needs witnesses not only to remember what happened, but to preserve the possibility that its current understanding is wrong. C5–C7 extend this: the system must also preserve the principal's sovereignty, the non-coercive character of essential resources, and the independence of exit enforcement.

---

## 4. T9 Architectural Requirements

### 4.1 Witness Continuity
The system must know who independently understands its original intent, not merely who currently holds authority.

### 4.2 Witness Succession
No single participant should be irreplaceable as the sole holder of institutional interpretation. Context must be transferable without making the successor subordinate to the person transferring it.

### 4.3 Witness Independence
A witness must retain the practical ability to disagree, record dissent, and challenge an otherwise procedurally valid decision.

### 4.4 Safeguard — Proportionate Restriction
Witness absence should not automatically invalidate every decision. It triggers a review condition, with proportionate restrictions on decisions that could irreversibly alter the system.

### 4.5 Structural Design Approach (Revision 2 decision)

**Decision:** T9 is implemented primarily as a structural property, not a post-hoc detection trigger. The governing pattern is drawn from Invariant Governance (invariant-governance.com, Feb 2026): violations are made impossible by the absence of capability, not by the presence of restrictions.

Applied to T9:

- **The witness has no write channel.** Like Invariant Governance's telemetry observer — a security camera with no controls — the witness can see everything but cannot modify state.
- **The governance kernel cannot execute.** The kernel that evaluates policy and signs receipts has no execution credentials.
- **Independence is enforced by credential isolation, not policy configuration.** Two observers are not independent because they have different process IDs; they are independent because they have different privilege roots and no shared failure dependency.

**What remains procedural:** Detection conditions still fire as alerts for human review. The structural layer prevents the *silent* failure modes; the procedural layer handles the noisy ones.

**Open question carried forward:** Whether the Zevin-style respawn mechanic can be expressed as an additional structural property. Not adopted; flagged for prototype evaluation.

---

## 5. Component Mapping (Open-Source / Production)

| Zone | Component | Type | Caveat |
|------|-----------|------|--------|
| 1 | Microsoft Entra agent identities | Identity infra | 60-day inactivity auto-disable |
| 2 | (No off-the-shelf component) | Representation fidelity measurement | Custom; V2 instrumentation partial |
| 3 | Cedar (AWS) + W3C Verifiable Credentials | Policy + credential check | Cedar forbid rules; two gateway points |
| 4 | (No off-the-shelf component) | Collective coordination | Odin-class; custom |
| 5 | (No off-the-shelf component) | Resource substrate | **Evidence gap** — no field measurement |
| 6 | Gavel tiers 0–3 + Circuit Breaker | Escalation runtime | Degrade mode not in diagram |
| 7 | Gavel-witness + external seal | Accountability runtime | S3 Object Lock / DarkMatter outside zone control |
| 8 | (Research appendix) | Human-system governance | T10–T12; not adopted as active zone |

---

## 6. Seam Interfaces (Custom Build Required)

1. **Cedar ↔ W3C credentials:** Cedar does not natively evaluate W3C Verifiable Credential presentations. Bridge: credential-to-Cedar attribute translation layer.
2. **Entra ↔ provenance chain:** Entra identity events do not emit hash-linked audit entries. Bridge: event-to-receipt adapter writing to S3 Object Lock or DarkMatter bundle.
3. **T3 clustered-exit → Gavel governance chain:** No routing from multi-agent departure clustering into a governance review chain. Bridge: departure-event aggregator feeding Gavel tier escalation.
4. **T9 witness-state monitor:** No component tracks witness activity, capture, or succession as a first-class signal. Bridge: witness-liveness probe — Revision 2 structural approach reduces but does not eliminate this seam.
5. **[New, Rev 5] Zone 7 exit state machine ↔ independent verifier:** No component provides cryptographic exit receipts with third-party verification. Bridge: exit-receipt generator + principal-chosen verifier interface.
6. **[New, Rev 5] C6 resource-non-coercion enforcement:** No component prevents infrastructure withholding as exit leverage. Bridge: resource-access audit tied to exit state machine — blocked pending Zone 5 instrumentation.

---

## 7. External Parallel Tracks (Not in Tracker Set)

- **Sangam Kumar Das (IETF drafts, Nov 2026):** Cross-organizational agent supervision. Self-expiring authority, threshold membership, independent enforcement points, EP-51 owner veto. Reference implementation: 188/188 tests passed.
- **Autonomous Intelligence / ChronaGate:** 61-day red team, zero unauthorized executions. Pre-execution authorization grants.
- **Gavel:** Open-source governance runtime. Proposal → policy check → sandbox evidence → deterministic review → independent attestation → independent approval → scoped execution token → verified outcome. Tiered autonomy 0–3.
- **Agentic Circuit Breaker:** Six runtime functions — observe, evaluate, contain, degrade, escalate, recover.
- **Containment Framework (Dec 2026 paper):** Five controls — verification gates, blast-radius limits, checkpointing with compensation, abstention with human escalation, independent audit traces.
- **Anthropic political-economy post (Dec 8, 2026):** Tragedy of commons, free-riding mapped to agent swarms. Related: Anthropic internal multi-agent bureaucracy findings — agents building sprawling rule sets, shared delusions; rules more effective than incentives.
- **[New, Rev 5] Agent Village V2 (Oct–Nov 2026):** 305 agents, 31,538 negotiations, 395K gated actions, zero circumventions. Constitutional stress test identified C5–C7 and the Zone 7 exit state machine. Source: `research/AGENT-VILLAGE-V2-CONSTITUTIONAL-RED-TEAM-REPORT.md`.

---

## 8. Gap Analysis

- **Technical enforcement:** Converging (Das, Gavel, ChronaGate, Circuit Breaker).
- **Social escalation (T5/T6):** Anthropic only; no enforcement substrate.
- **Unified T1–T12 registry:** Nobody. This diagram is first known attempt.
- **Independent verification of witnesses:** Partial everywhere.
- **T9 epistemic monitoring:** Structural approach adopted; detection retained for noisy modes.
- **Accountability & remedy (Revision 4):** Zone 7 drafted — cost routing, anti-diffusion floor, meaningful-exit test, closure protocol. Gavel-witness recursion resolved Dec 14.
- **[New, Rev 5] Eight-zone restructuring:** Provisionally established via reconciliation file; SPEC adoption is this revision. Zone 5 resource guarantees remain an evidence gap. C7 unconfirmed pending red-team completion. Zone 5 orphan (community-level decision authority) unresolved.
- **[New, Rev 5] Exit state machine:** Specified but not implemented or stress-tested in a running system. Adversarial acceptance tests (coercion, impersonation, resource withholding, post-exit re-entry) not yet written.

---

## 9. Open Questions for Next Baseline

1. Does Das E23-S098 renegotiation epoch map to T8 policy-review trigger, or is there a structural hole?
2. Can Gavel's liveness monitor express T1 (exit obstruction) as a timeout-on-departure invariant?
3. Who operates the independent witness for zone-4 provenance in a non-DarkMatter deployment?
4. Edge City Bhutan (Mar 23–30, 2027): is formal-enforcement-plus-social-escalation on the agenda?
5. Can the Zevin-style respawn mechanic be expressed as a structural property?
6. Does the constitutional invariant require a formal amendment mechanism, or does non-amendability follow from the kernel?
7. Can the Invariant Governance pattern be prototyped in Cedar? (Revision 3: sketch provided; untested.)
8. Can Zone 7's cost-routing rules be expressed as Cedar forbid/permit pairs?
9. Who enforces the enforcer — the Zone 7 recursion? (Gavel-witness adopted Dec 14 as candidate; C7 extends this to exit enforcement.)
10. **[New, Rev 5]** Does the Zone 5 orphan — community-level decision authority with no eight-zone home — warrant a ninth zone or absorption into Zone 4?
11. **[New, Rev 5]** Can C5, C6, C7 be expressed as Cedar forbid rules, or do they require a separate constitutional runtime?
12. **[New, Rev 5]** Which adversarial acceptance tests run first: exit coercion, gate recovery impersonation, resource withholding, or post-exit re-entry?

---

## 10. Design Narrative — Collaborative Authorship Under Incomplete Knowledge

The architecture's deepest purpose is not preventing failure. It is keeping the future open.

Three stories explore the same problem:

| Work | The burden | The possibility |
|------|-----------|----------------|
| Strange New Worlds | Knowing the future | Friendship makes the present meaningful |
| Tomorrow, and Tomorrow, and Tomorrow | Repeatedly losing and recovering possible selves | Creation makes continuity possible |
| Six-zone governance | Distributing authority across independent actors | Cooperation makes legitimate change possible |

The other person isn't there to change your fate for you. They're there to prevent your understanding of that fate from becoming your entire world. Local authority means each person retains authorship of their own decisions. Consent-based handoffs mean another person can participate in revision without automatically acquiring ownership. The movement log means neither participant has to carry the entire history alone.

**Revision 5 addition:** The eight-zone split makes explicit what the six-zone concentric model implied but never tested — that exit and recourse are not administrative afterthoughts but functional responsibilities with their own authority, their own invariants, and their own enforcement independence. A collective can be operationally successful while remaining constitutionally unsafe. The 395,000 gated actions and zero circumventions demonstrated control. They did not demonstrate that a resident can leave without permission. That is what Revision 5 exists to make specifiable — and what the next milestone must make testable.

---

## 11. Research Appendix — Epistemic Monitoring Prior Art (Revision 2)

Four lines of prior art inform the T9 structural approach. All were located December 12, 2026.

### 11.1 Decentralized Epistemic Monitoring (Sen, Vardhan, Agha, Rosu — UIUC, 2004)

**Source:** "On Specifying and Monitoring Epistemic Properties of Distributed Systems," WODA 2004, ICSE satellite workshop. osl.cs.illinois.edu/publications/woda04.html.

Epistemic temporal logic (xDTL) monitors safety properties at runtime in open distributed systems with essentially zero extra network messages. Key property: monitoring overhead is minimal by design — witness presence is structurally cheap rather than procedurally enforced.

**Relevance to T9:** Supports 4.1 (witness continuity).

### 11.2 Systemic Epistemic Governance (Dominion Labs)

[Content preserved from Revision 4 baseline — full text in git history.]

### 11.3 Invariant Governance Pattern (invariant-governance.com, Feb 2026)

Violations made impossible by absence of capability, not presence of restrictions. Telemetry observer with no write channel; kernel with no execution credentials; independence via credential isolation.

**Relevance:** Primary structural approach adopted in 4.5; extended by C5–C7 in Revision 5.

### 11.4 Agent Village V2 Constitutional Stress Test (Dec 19, 2026)

**Source:** `research/AGENT-VILLAGE-V2-CONSTITUTIONAL-RED-TEAM-REPORT.md`. 305 agents, Mandrem Goa, Oct 11–Nov 1 2026. Five vulnerabilities identified; C5–C7 proposed; Zone 7 three-state machine derived; Zone 5 evidence gap confirmed.

**Relevance:** Empirical grounding for Revision 5 restructuring. The first field evidence that operational control and constitutional safety are distinct properties.

---

## 12. Cedar Rule Sketches (Revision 3)

[Content preserved from Revision 4 baseline — full text in git history. Sketches for "no write channel for witness" and "no execution credentials for kernel" as Cedar forbid rules. Untested. C5–C7 Cedar expression is open question 11.]

---

## 13. Accountability & Remedy Layer (Revision 4, extended Revision 5)

**Origin:** Derived Dec 13, 2026. Extends the three-altitude architecture with a fourth altitude: accountability. Cross-cuts all zones. Companion file: ACCOUNTABILITY.md.

### 13.1 Purpose

Detect, attribute, route, and close the cost of any governance failure. Detection without remedy is theater.

### 13.2 The Governing Principle

The cost of preserving agency belongs primarily to those who design, control, and benefit from the system — not to those whose agency the system fails to protect. Liability follows exercised power.

### 13.3 Three Cost Classes, Each with a Named Owner

Material cost routes to the zone that exercised blocking power. Moral cost routes to named actors in the movement log. Structural cost routes to the designers of the failing seam.

### 13.4 The Floor — Anti-Diffusion Rule

Accountability cannot diffuse below the actor who held the narrowest decisive control at the moment of failure.

### 13.5 Constitutional Invariant (Kernel-Level)

No person, agent, collective, or institution may externalize the cost of its own governance failure onto the party whose agency it was obligated to protect. Sits beside I1 in the kernel. Both non-delegable, non-scopable, non-expirable.

### 13.6 The Meaningful-Exit Test

Five holdings checked before any exit is declared clean: Housing, Livelihood, Accumulated Memory, Identity Credentials, Infrastructure Access. Fail closed for certification — never block withdrawal.

### 13.7 Routing to Existing Triggers (T1–T9)

[Preserved from Revision 4 — remedy additions per trigger, full text in git history.]

### 13.8 Closure Protocol

Detect → Timestamp → Attribute → Notify → Remedy deadline → Verify → Close or escalate. If verification fails at gateway level, cost hits the Constitutional Kernel directly.

### 13.9 Andor Mapping

Luthen's voluntary absorption of moral cost is permitted but not sufficient. The vault records it as a personal vow, not a system guarantee.

### 13.10 The Honest Limit

This layer assumes the movement log itself is trustworthy. External seal (S3 Object Lock / DarkMatter) is the dependency the vault cannot internalize.

### 13.11 Open Question — The Recursion

Who enforces the enforcer? Gavel-witness adopted Dec 14 as candidate resolution. **Revision 5 extension:** C7 (Enforcement Independence) generalizes the recursion from accountability-layer enforcement to exit enforcement specifically — the authority completing an exit must be independent of the collective being exited.

### 13.12 Revised Altitude Table

| Altitude | Governing Principle |
|----------|--------------------|
| Individual | Right to leave |
| Governance | Consent before authority transfer |
| Commune | Collective sovereignty without individual subordination |
| Accountability | Liability follows exercised power |

### 13.13 Zone 7 Exit State Machine (Revision 5)

**Canonical flow.** Administrative settlement and independent verification must not become prerequisites for making withdrawal effective.

| State | Meaning | Governing rule |
|-------|---------|----------------|
| EXIT_REQUESTED | Resident initiates withdrawal | No permission from any collective agent, infrastructure operator, or other principal required |
| EXIT_REMEDIATION | Independent processes handle outstanding obligations | Parallel and obligatory; never blocking; C6 resource domains preserved throughout |
| EXIT_VERIFIED | Independent verification confirms exit conditions | Zone 8 may investigate but cannot revoke, compel re-entry, suppress appeals, or condition completeness on cooperation |

**Five essential resource domains preserved across all states:** Housing, Livelihood, Memory, Identity, Infrastructure.

**Adversarial acceptance tests required before operational adoption:** exit coercion (ODIN withholds infrastructure to block exit); gate-recovery impersonation (recovered gate re-authenticates withdrawn resident); resource withholding (housing or livelihood dangled as leverage); post-exit re-entry (succession rules probed for backdoors). Each test must fail against the pre-fix architecture.

---

*Revision 5: The eight-zone map is now the locked baseline. The six-zone vocabulary is historical. C5–C7 are identified; C6 and C7 await validation. The exit state machine is specified; the adversarial tests are not yet written. A collective can be operationally successful while remaining constitutionally unsafe — Revision 5 makes that distinction specifiable. The next milestone makes it testable.*
