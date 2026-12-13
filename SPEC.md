# Six-Zone Native Dialogue & Governance Architecture
## Locked Baseline — December 12, 2026 (Revision 2: T9 Structural Design + Research Appendix)

**Source:** Diagram shared in conversation (Dec 12, 2026). Functional zones, interfaces, governance boundaries, feedback escalation T1–T9.

**Status:** Spec only. No implementation. This is the second published version — Revision 1 added T9 (epistemic trigger); Revision 2 adopts the Invariant Governance pattern as T9's primary design approach and adds a research appendix on epistemic monitoring prior art.

---

## 1. Zone Map

### Zone 1 — Constitutional Kernel
Non-negotiable guarantees. Protect autonomy and technical effectiveness. Prevent unauthorized overrides of foundational rights. Maps to: Cedar policy language (AWS/Gavel) forbid rules that permits cannot override.

### Zone 2 — Local Sovereignty
Community decision-making authority and infrastructure. Permission-committed bridges (L1–L4) between local nodes. Explicitly authorized handoffs only. Maps to: Microsoft Entra automatic agent identities (one per agent, 60-day inactivity disable).

### Zone 3 — Cross-Network Interoperability
Explicit scope, expiry, revocation of permissions. Prevent silent authority transfer. Maps to: Hyland-AWS passport pattern — W3C Verifiable Credentials checked at two gateway points (before start, before every tool call).

### Zone 4 — Movement Log & Evidence Provenance
Timestamped, hash-linked record of every observation, interpretation, decision, outcome, closure. Maps to: S3 Object Lock in compliance mode, or DarkMatter sealed proof bundles (independently verifiable, stored outside system).

### Zone 5 — Local Governance & Consent
Every inter-zone handoff requires consent. Material protocol changes require explicit authorization from consenting parties. Maps to: Das EP-51 non-delegable owner veto; AgentCore separation-of-duties approval (different principal approves than authored).

### Zone 6 — Feedback, Escalation & Remediation
Detect-timestamp-preserve-route-review-remediate-verify-close workflow. T1–T9 trigger registry. Maps to: Gavel tiered autonomy 0–3 + liveness monitor; Agentic Circuit Breaker escalate-and-recover step.

---

## 2. T1–T9 Escalation Trigger Registry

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

**Assembly note:** No off-the-shelf component covers T1–T9 as a unified registry. Assemble from Gavel liveness monitor (SLA timers), Anthropic conflict-classification logic (T5/T6), custom dispute ledger (T7), custom taxonomy (T1–T4, T8), and custom epistemic monitoring (T9).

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

---

## 3. Governance Principles (1–7) + Constitutional Invariant

1. Dialogue is not authorization.
2. No objection recorded does not mean authorization.
3. Authority remains local unless explicitly and narrowly delegated.
4. Majority decisions cannot override reserved local authority.
5. Material protocol changes require technically effective, explicit consent and non-punitive process.
6. Material protocol changes require explicit consent from the parties whose consent is required.
7. Escalation must be evidence-based, reviewable, and accountable.

**Deployment requirement:** Deployment and implementation capabilities require independent verification.

### Constitutional Invariant (non-amendable by operational rule)

**No authority should become the sole surviving interpreter of the legitimacy of its own decisions.**

The deepest failure isn't that someone changes the original intent. It's that the system eventually loses the ability to remember that the original intent could be questioned. A system needs witnesses not only to remember what happened, but to preserve the possibility that its current understanding is wrong.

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

- **The witness has no write channel.** Like Invariant Governance's telemetry observer — a security camera with no controls — the witness can see everything but cannot modify state. This makes witness capture structurally expensive: there is no path for the authority to co-opt the witness through the witness's own interface, because the witness's interface admits no writes.
- **The governance kernel cannot execute.** The kernel that evaluates policy and signs receipts has no execution credentials. It can rule but cannot act. This separates interpretation from action at the capability layer, so no single actor can both decide and witness.
- **Independence is enforced by credential isolation, not policy configuration.** Two observers are not independent because they have different process IDs; they are independent because they have different privilege roots and no shared failure dependency. (IETF draft-das-agent-cross-layer-continuity-00, Nov 2026, explicitly warns that two cryptographically signed witnesses are not independent if both rely on the same attacker-controlled input.)

**What remains procedural:** Detection conditions (withdrawal, displacement, succession failure, monoculture) still fire as alerts for human review. The structural layer prevents the *silent* failure modes; the procedural layer handles the noisy ones. Proportionate restriction (4.4) remains the bridge between the two.

**Open question carried forward:** Whether the Zevin-style respawn mechanic — a forced re-litigation of original intent before monoculture can form — can be expressed as an additional structural property. Not adopted in this revision; flagged for prototype evaluation.

---

## 5. Component Mapping (Open-Source / Production)

| Zone | Component | Type | Caveat |
|------|-----------|------|--------|
| 1 | Cedar (AWS) | Policy language | Forbid rules no permit can override |
| 2 | Microsoft Entra agent identities | Identity infra | 60-day inactivity auto-disable |
| 3 | W3C Verifiable Credentials (Hyland-AWS passport) | Credential check | Two gateway points |
| 4 | S3 Object Lock / DarkMatter proof engine | Immutable log | DarkMatter: no independent witness co-sign today |
| 5 | Das EP-51 / AgentCore SoD | Consent gate | EP-51: non-delegable owner veto |
| 6 | Gavel tiers 0–3 + Circuit Breaker | Escalation runtime | Degrade mode (autonomy drop) not in diagram; T9 epistemic monitoring not in any off-the-shelf component |

---

## 6. Seam Interfaces (Custom Build Required)

1. **Cedar ↔ W3C credentials:** Cedar does not natively evaluate W3C Verifiable Credential presentations. Bridge: credential-to-Cedar attribute translation layer.
2. **Entra ↔ provenance chain:** Entra identity events do not emit hash-linked audit entries. Bridge: event-to-receipt adapter writing to S3 Object Lock or DarkMatter bundle.
3. **T3 clustered-exit → Gavel governance chain:** No routing from multi-agent departure clustering into a governance review chain. Bridge: departure-event aggregator feeding Gavel tier escalation.
4. **T9 witness-state monitor:** No component tracks witness activity, capture, or succession as a first-class signal. Bridge: witness-liveness probe feeding Zone 6 escalation — estimated additional weekend prototype effort beyond the original three seams. **Revision 2 note:** The structural approach (4.5) reduces but does not eliminate this seam — capability isolation must still be wired into the runtime.

These seams are where T-triggers would actually fire in a running system. Estimated integration effort for seams 1–3: weekend prototype. Seam 4 (T9): additional weekend prototype, now scoped to wiring structural isolation rather than building detection from scratch.

---

## 7. External Parallel Tracks (Not in Tracker Set)

- **Sangam Kumar Das (IETF drafts, Nov 2026):** Cross-organizational agent supervision. Self-expiring authority, threshold membership, independent enforcement points, EP-51 owner veto. Reference implementation: 188/188 tests passed. Families: EP-41/42 supervisor formation, EP-45/46 policy compatibility (strict intersection), EP-51/52 native-effect admission. Sub-claims E23-S001–S100. E23-S079: irreversible ops require fresh remediation authorization. E23-S065: contradictory receipts → DISPUTED, not newest-timestamp.
- **Autonomous Intelligence / ChronaGate:** 61-day red team, zero unauthorized executions. Pre-execution authorization grants.
- **Gavel:** Open-source governance runtime. Proposal → policy check → sandbox evidence → deterministic review → independent attestation → independent approval → scoped execution token → verified outcome. Tiered autonomy 0–3. Constitutional invariants.
- **Agentic Circuit Breaker:** Six runtime functions — observe, evaluate, contain, degrade, escalate, recover. Degrade = autonomy drop, middle path between fail-closed and remediation.
- **Containment Framework (Dec 2026 paper):** Five controls — verification gates, blast-radius limits, checkpointing with compensation, abstention with human escalation, independent audit traces.
- **Anthropic political-economy post (Dec 8, 2026):** Tragedy of commons, free-riding mapped to agent swarms. Quota rules and individual accountability tested in controlled reproductions. Related: Anthropic internal multi-agent bureaucracy findings (Dec 2026) — agents building sprawling rule sets, shared delusions; rules more effective than incentives for agents.

---

## 8. Gap Analysis

- **Technical enforcement:** Converging (Das, Gavel, ChronaGate, Circuit Breaker).
- **Social escalation (T5/T6):** Anthropic only; no enforcement substrate.
- **Unified T1–T9 registry:** Nobody. This diagram is first known attempt.
- **Independent verification of witnesses:** Partial everywhere (DarkMatter admits no co-sign; Das claims it; Gavel has attestation but not third-party).
- **T9 epistemic monitoring:** No existing component for detection. **Revision 2:** Structural approach adopted from Invariant Governance pattern; detection conditions retained for noisy failure modes.
- **Structural witness-loss resistance:** Partially resolved — capability-isolation pattern identified and adopted as primary approach (4.5). Zevin-style respawn mechanic remains open.

---

## 9. Open Questions for Next Baseline

1. Does Das E23-S098 renegotiation epoch map to T8 policy-review trigger, or is there a structural hole?
2. Can Gavel's liveness monitor express T1 (exit obstruction) as a timeout-on-departure invariant?
3. Who operates the independent witness for zone-4 provenance in a non-DarkMatter deployment?
4. Edge City Bhutan (Mar 23–30, 2027): is formal-enforcement-plus-social-escalation on the agenda?
5. Can the Zevin-style respawn mechanic — forced re-litigation of original intent before monoculture forms — be expressed as a structural property? (Structural capability-isolation adopted in 4.5; respawn remains open.)
6. Does the constitutional invariant (sole-interpreter prohibition) require a formal amendment mechanism, or does its non-amendability follow from Zone 1?
7. **(New, Revision 2)** Can the Invariant Governance pattern be prototyped in Cedar — i.e., express "no write channel for witness" and "no execution credentials for kernel" as Cedar forbid rules that no permit can override?

---

## 10. Design Narrative — Collaborative Authorship Under Incomplete Knowledge

The architecture's deepest purpose is not preventing failure. It is keeping the future open.

Three stories explore the same problem:

| Work | The burden | The possibility |
|------|-----------|----------------|
| Strange New Worlds | Knowing the future | Friendship makes the present meaningful |
| Tomorrow, and Tomorrow, and Tomorrow | Repeatedly losing and recovering possible selves | Creation makes continuity possible |
| Six-zone governance | Distributing authority across independent actors | Cooperation makes legitimate change possible |

The other person isn't there to change your fate for you. They're there to prevent your understanding of that fate from becoming your entire world. Local authority means each person retains authorship of their own decisions. Consent-based handoffs mean another person can participate in revision without automatically acquiring ownership. The movement log means neither participant has to carry the entire history alone. Disagreement means two people can hold incompatible interpretations without one having to erase the other.

The hopeful element isn't that everything can be repaired. It's that no single person has to be the sole custodian of what happens next.

---

## 11. Research Appendix — Epistemic Monitoring Prior Art (Revision 2)

Four lines of prior art inform the T9 structural approach. All were located December 12, 2026.

### 11.1 Decentralized Epistemic Monitoring (Sen, Vardhan, Agha, Rosu — UIUC, 2004)

**Source:** "On Specifying and Monitoring Epistemic Properties of Distributed Systems," WODA 2004, ICSE satellite workshop. osl.cs.illinois.edu/publications/woda04.html.

Epistemic temporal logic (xDTL) monitors safety properties at runtime in open distributed systems (actors) with essentially zero extra network messages. Each node maintains a symbolic knowledge vector updated from incoming messages; monitoring is local. Key property: monitoring overhead is minimal by design — witness presence is structurally cheap rather than procedurally enforced. This is the closest existing mechanism to making independent observation inexpensive enough to be default rather than exceptional.

**Relevance to T9:** Supports 4.1 (witness continuity) — the system can know who understands what without a dedicated monitoring channel.

### 11.2 Systemic Epistemic Governance (Dominion Labs, Aug 2025)

**Source:** dmnlabs.org/research/systemic-epistemic-governance/

Proves four structural guarantees by construction: authoritative provenance-rootedness, non-circular promotion, execution safety, soft-tier non-authority. Separation result: non-autonomous authoritative escalation — no amount of internal derivation can move an error into authority without a fresh qualifying promotion. Independence enforced at four levels: syntactic (proved: E ∩ Γ = ∅), provenance (by construction: same-source evidence collapses to one representative — ten readings of one document are one witness, not ten), statistical, and adversarial (confirmation through a channel the actor does not control, demonstrated empirically).

**Relevance to T9:** Directly addresses interpretive monoculture (detection condition 5) via provenance collapse, and witness capture via the non-circular promotion theorem. The "by construction" framing is the template for 4.5.

### 11.3 Observer Independence for AI Agent Execution (IETF, Nov 2026)

**Source:** draft-das-agent-cross-layer-continuity-00, nic.funet.fi. Defines observer independence across nine technical criteria: separate protection domains, independently enforced memory isolation, different privilege roots, protected hardware observation, independent data-acquisition interfaces, separately controlled measurement configuration, authenticated observation channels, independently protected event stores, different failure and compromise dependencies. Explicit warning: two observers are not automatically independent because they have different process identifiers; two cryptographically signed witnesses are not independent if both rely on the same attacker-controlled input. Introduces the ObserverIndependenceWitness artifact separating independence verification from measurement verification.

**Relevance to T9:** The nine-criteria list and the shared-input warning map almost verbatim onto the interpretive monoculture condition and 4.3 (witness independence). The separation of "independence witness" from "observation" is the pattern for 4.1–4.3.

### 11.4 Constitutional Invariants for Autonomous AI Action (Art Harol, Apr 2026)

**Source:** SSRN abstract 6557218. Defines twelve constitutional invariants; evaluates representative systems; finds each satisfies a subset, none the full set. Gap is structural: fragment-wise satisfaction does not compose into governance. Five open problems: conformance specification, authority bootstrap, adapter trust, composition governance, adversary modelling.

**Relevance to T9:** Confirms that T9-class failures cannot be patched incrementally — they require architectural treatment, supporting the 4.5 decision to adopt capability-isolation over detection-and-alert.

### 11.5 Invariant Governance (invariant-governance.com, Feb 2026) — Primary Pattern Source

Deterministic governance kernel: evaluates policy and signs receipts but cannot execute (no execution credentials exist). Telemetry observer: observes and computes drift scores but cannot intervene (no write channel exists). Enforcement by absence of capability — logical impossibility through credential isolation — not by rules that can be misconfigured or socially engineered. Hardware HAL Gate extends to physical impossibility via galvanic isolation.

**Relevance to T9:** This is the adopted primary pattern for 4.5. The witness-as-camera-with-no-controls and kernel-as-judge-with-no-gun framing is the design language for the structural approach.

### 11.6 Adjacent Findings (Noted, Not Adopted)

- **CKCS / Observer Problem (Palmer, Feb 2026, SSRN 6189821):** Common-Knowledge Coordination Signals reduce interpretive variance ~76% across 10,000 synthetic trials by making shared reference structurally inevitable rather than persuasive. Identifies three regimes: Interpretive Drift, Ritual Coordination, Reference-Stabilized. Not adopted — orthogonal to T9 but potentially relevant to seam design.
- **Epistemic Claim Architecture (GitHub fxg55647):** Neutral Witness as institutional role (not technology); stateless plural evaluation to prevent narrative lock-in. Not adopted — overlaps with 11.2/11.3.
- **Strategic Algorithmic Monoculture (Ballestero et al., NBER, Mar 2026):** LLM agents exhibit both primary and strategic monoculture in coordination games. Confirms interpretive monoculture is an empirically observed failure mode in multi-agent LLM systems, not merely theoretical.
- **Constitutional Consensus (arXiv 2505.19216):** Democratic paradigm for amending constitutions via consensus; three amendable components (participant set, supermajority threshold, timeout). Relevant to open question 6 — demonstrates that non-amendability of core invariants coexists with amendable parameters in practice.

---

## Notes

- Baseline date: 2026-12-12. Revision 1 added T9, constitutional invariant, T9 architectural requirements, and design narrative. Revision 2 adopts Invariant Governance structural pattern (4.5), adds research appendix (Section 11), updates gap analysis and open questions.
- Distinguishes confirmed facts (component capabilities, test counts, paper findings) from project claims (roadmap phases, patent status).
- No email/calendar access used.
- Primary sources: foresight.org, edgecity.live, darkmatterlabs.org, IETF datatracker, arXiv, SSRN, Anthropic engineering blog, invariant-governance.com, dmnlabs.org.

---

*Extracted from the pi-brain research vault (jaredlknowlton81/pi-brain) as a standalone public artifact. Original research and incremental baselines remain in the vault.*
