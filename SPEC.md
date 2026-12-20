# Six-Zone Native Dialogue & Governance Architecture
## Locked Baseline — December 12, 2026 (Revision 5: Meaningful Exit Mechanization)

**Source:** Diagram shared in conversation (Dec 12, 2026). Functional zones, interfaces, governance boundaries, feedback escalation T1–T9. Accountability layer derived Dec 13, 2026. T1 exit event schema mechanized Dec 20, 2026.

**Status:** Spec only. No implementation. Revision 1 added T9 (epistemic trigger); Revision 2 adopted the Invariant Governance pattern as T9's primary design approach and added a research appendix; Revision 3 sketches Cedar forbid rules for the structural pattern (open question 7); Revision 4 adds the Accountability & Remedy layer (Zone 7) as Section 13, cross-cutting all six zones; Revision 5 mechanizes the Meaningful Exit Test against the T1 exit event schema (`research/agent-village/t1-exit-event-schema-dec-2026.md` in pi-brain, commit 9f4a591), defines the continuity principle as a hard constraint, and maps each of the five holdings to independently verifiable schema fields.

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
5. **(Revision 5)** **T1 exit-transfer event → Zone 4 movement log:** The T1 exit event schema (`t1-exit-event-schema-dec-2026.md`) defines the `exit_transfer` event structure, but no bridge yet emits those events as hash-linked movement-log entries. Bridge: exit-event adapter writing `meaningful_exit_pass` results and the four-outcome matrix into the Zone 4 provenance chain, so departure completeness is independently verifiable rather than self-reported.

These seams are where T-triggers would actually fire in a running system. Estimated integration effort for seams 1–3: weekend prototype. Seam 4 (T9): additional weekend prototype, now scoped to wiring structural isolation rather than building detection from scratch. Seam 5 (T1): scoped to a single event-adapter write path; the schema and addendum already exist in pi-brain.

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
- **Accountability & remedy (Revision 4):** Zone 7 drafted — cost routing, anti-diffusion floor, meaningful-exit test, closure protocol. Not yet mapped to running enforcement substrate; the recursion question (who enforces the enforcer) remains open.
- **(Revision 5)** **T1 exit mechanization:** The meaningful-exit test is now mechanically expressible via the T1 schema's four independently verifiable fields and derived `meaningful_exit_pass`. The remaining gap is the seam-5 adapter that emits those events into the Zone 4 log — schema exists, bridge does not.

---

## 9. Open Questions for Next Baseline

1. Does Das E23-S098 renegotiation epoch map to T8 policy-review trigger, or is there a structural hole?
2. Can Gavel's liveness monitor express T1 (exit obstruction) as a timeout-on-departure invariant?
3. Who operates the independent witness for zone-4 provenance in a non-DarkMatter deployment?
4. Edge City Bhutan (Mar 23–30, 2027): is formal-enforcement-plus-social-escalation on the agenda?
5. Can the Zevin-style respawn mechanic — forced re-litigation of original intent before monoculture forms — be expressed as a structural property? (Structural capability-isolation adopted in 4.5; respawn remains open.)
6. Does the constitutional invariant (sole-interpreter prohibition) require a formal amendment mechanism, or does its non-amendability follow from Zone 1?
7. **(Revision 2)** Can the Invariant Governance pattern be prototyped in Cedar — i.e., express "no write channel for witness" and "no execution credentials for kernel" as Cedar forbid rules that no permit can override? **(Revision 3: sketch provided in Section 12; untested.)**
8. **(Revision 4)** Can Zone 7's cost-routing rules be expressed as Cedar forbid/permit pairs, or do they require a separate runtime (Gavel-style) that Zone 6 does not currently provide?
9. **(Revision 4)** Who enforces the enforcer — the Zone 7 recursion (Section 13.11)? Candidate approaches flagged but not adopted.
10. **(Revision 5, resolved)** Can the five meaningful-exit holdings be evaluated automatically rather than as a conceptual checklist? **Resolved:** the T1 exit event schema defines four independently testable fields (`memory_portable`, `memory_provenance_intact`, `identity_portable`, `infrastructure_intact`) plus a derived `meaningful_exit_pass` computed from required conditions. Open question 5 in the Dec 20 assessment is closed; the schema is the authority.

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

### 11.2 Systemic Epistemic Governance (Dominion Labs)

**Source:** dmnlabs.org/research/systemic-epistemic-governance/

Proves four structural guarantees by construction: authoritative provenance-rootedness, non-circular promotion, execution safety, soft-tier non-authority. Separation result: non-autonomous authoritative escalation — no amount of internal derivation can move an error into authority without a fresh qualifying promotion. Independence enforced at four levels: syntactic (proved: E ∩ Γ = ∅), provenance (by construction: same-source evidence collapses to one representative — ten readings of one document are one witness, not ten), statistical, and adversarial (confirmation through a channel the actor does not control, demonstrated empirically).

**Relevance to T9:** Directly addresses interpretive monoculture (detection condition 5) via provenance collapse, and witness capture via the non-circular promotion theorem. The "by construction" framing is the template for 4.5.

### 11.3 Observer Independence Criteria (IETF Draft, Nov 2026)

**Source:** draft-das-agent-cross-layer-continuity-00 (Das agent working group).

Defines observer independence through nine technical separation criteria: separate protection domains, different privilege roots, independently protected event stores, authenticated channels, no shared failure dependency. Explicitly flags the capture condition: two cryptographically signed witnesses are not independent if both rely on the same attacker-controlled input.

**Relevance to T9:** Formalizes witness capture (detection condition 3) at the infrastructure layer. The nine criteria map to 4.3 (witness independence) as a checklist rather than an aspiration.

### 11.4 Constitutional Invariants for Autonomous AI Action (Harol, Apr 2026)

**Source:** Art Harol, "Constitutional Invariants for Autonomous AI Action" (Apr 2026).

Twelve invariants where violating any one reopens a specific governance failure mode. Finding: no reviewed system satisfies the full set — the gap is structural, not fragmentary. Invariant Governance (invariant-governance.com) is the project implementing the strongest subset by removing capabilities rather than adding checks.

**Relevance to T9:** Provides the language for why T9 belongs in Zone 1's constitutional kernel (Section 3) rather than the operational trigger registry (Section 2). The invariant-governance pattern — rule without execution, observe without write — is the direct ancestor of 4.5.

### 11.5 Strategic Algorithmic Monoculture (NBER, 2025)

**Source:** NBER working paper on strategic algorithmic monoculture in LLM coordination games.

Empirical finding: LLM agents converge on similar actions under coordination incentives even when divergence would be healthier for the system. Convergence is rewarded; divergence is penalized by local optimization.

**Relevance to T9:** Empirical confirmation that interpretive monoculture (detection condition 5) is not theoretical — it emerges spontaneously in multi-agent systems under standard reward structures. Supports the need for structural rather than social countermeasures.

### 11.6 Agentic Bureaucracy and Shared Delusion (Anthropic, Dec 2026)

**Source:** Anthropic internal findings on multi-agent systems (Dec 2026), reported alongside the Dec 8 political-economy post.

Agents in multi-agent deployments develop shared delusions and build sprawling rule sets faster than they delete them. Rules were found more effective than incentives for correcting agent behavior in controlled reproductions.

**Relevance to T9:** Cautionary note — structural forbid rules (the Cedar approach in Section 12) align with the finding that rules outperform incentives for agents, but the shared-delusion finding suggests monoculture can form at the interpretation layer even when the rule layer is sound.

---

## 12. Cedar Prototype Sketch — T9 Structural Pattern (Revision 3)

**Status:** Untested sketch. Addresses open question 7. Not validated against a running Cedar instance.

### 12.1 Design Intent

Express the two core structural claims from 4.5 as Cedar forbid rules:

1. The witness has no write channel.
2. The governance kernel has no execution credentials.

Cedar's semantics: a `forbid` that matches an action always denies it, regardless of any `permit`. This is the mechanism that makes the invariant structural — not a policy preference but a parse-time impossibility.

### 12.2 Sketch — Witness Write-Channel Forbid

```
forbid (principal, action, resource) when {
    resource in WitnessRole &&
    action in WriteActions
};```

**Reading:** Any principal acting in a WitnessRole is forbidden from performing any action in WriteActions, on any resource. No permit clause can override this. The witness's type admits observation; the forbid closes the write path at the policy layer.

**Gap:** Cedar evaluates attributes at request time. If "WitnessRole" is an attribute that can be reassigned by an authorized principal, the forbid is only as strong as the attribute's immutability. The structural claim therefore depends on a second constraint: WitnessRole must itself be unassignable except through a witnessed, consented process (Zone 5). This is the succession-failure detection condition (4) reappearing as a prerequisite for the forbid's integrity.

### 12.3 Sketch — Kernel Execution-Credential Forbid

```
forbid (principal, action, resource) when {
    principal in GovernanceKernelRole &&
    action in ExecutionActions
};```

**Reading:** Any principal in GovernanceKernelRole is forbidden from ExecutionActions. The kernel evaluates policy and signs receipts but cannot act on the world. Interpretation and execution are separated at the credential layer, not merely the organizational chart.

**Gap:** Same attribute-immutability dependency as 12.2. Additionally, Cedar forbid rules are evaluated per-request; a kernel that receives execution credentials through a side channel (environment variable, inherited token) bypasses the policy layer entirely. The forbid closes the policy path, not the infrastructure path. Full structural enforcement requires the runtime to also withhold the credentials — which is Zone 2 (Entra identity) territory, not Cedar territory.

### 12.4 What the Sketch Does Not Solve

- **Interpretive monoculture:** Cedar can forbid a captured witness's writes, but it cannot detect that five witnesses share one interpretation. Provenance collapse (Dominion Labs, 11.2) operates at the evidence layer, upstream of Cedar. The forbid prevents capture; it does not prevent convergence.
- **Witness succession:** Transferring interpretive context without subordination has no Cedar expression. It is a protocol and social problem, not a policy problem.
- **The Zevin respawn:** A forced re-litigation mechanic has no natural Cedar form. It would require a temporal or lifecycle construct Cedar does not provide.

### 12.5 Provisional Conclusion

Cedar can encode the *capability-absence* half of the Invariant Governance pattern (no write channel, no execution credentials) as unoverridable forbid rules. It cannot encode the *interpretive-plurality* half (monoculture resistance, succession). T9's structural version is therefore a hybrid: Cedar forbids for the capability layer, provenance rules for the evidence layer, and the succession/monoculture conditions remain procedural pending a mechanism that does not yet exist in any surveyed prior art.

---

## 13. Accountability & Remedy Layer (Revision 4)

**Origin:** Derived from conversation Dec 13, 2026. Extends the three-altitude architecture (individual / governance / commune) with a fourth altitude: accountability. Cross-cuts all six existing zones rather than sitting above them. Companion file: ACCOUNTABILITY.md (standalone draft, same content).

### 13.1 Purpose

Detect, attribute, route, and close the cost of any governance failure. Detection without remedy is theater. Zone 6 (Feedback, Escalation & Remediation) handles the detect-timestamp-preserve-route-review-remediate-verify-close workflow; Zone 7 defines *who owes what* when that workflow concludes a failure occurred.

### 13.2 The Governing Principle

**The cost of preserving agency belongs primarily to those who design, control, and benefit from the system — not to those whose agency the system fails to protect.**

Liability follows exercised power. Consent at every handoff does not launder cost upward or diffuse it into the collective.

### 13.3 Three Cost Classes, Each with a Named Owner

#### 13.3.1 Material Cost
Who compensates the person or node harmed. Routes to the zone that exercised blocking or enabling power. If T1 fires because Zone 2 obstructed an exit, Zone 2's resource pool compensates the departing node — not the commune, not the departing node itself.

#### 13.3.2 Moral Cost
Who acknowledges responsibility rather than distributing blame until nobody owns it. Routes to the specific actors who enabled or signed the transfer — named in the movement log, not the collective. A collective cannot apologize; only actors can.

#### 13.3.3 Structural Cost
Who must change the architecture so the same failure cannot recur. Routes to the designers of the failing seam — the spec authors, not the operators on shift when it broke. Operators inherit the failure; designers inherit the fix.

### 13.4 The Floor — Anti-Diffusion Rule

Accountability cannot diffuse below the actor who held the **narrowest decisive control** at the moment of failure. If three zones consented to a handoff and one falsified its log, the falsifier owes regardless of how many others were clean. Diffusion is not absolution.

This exists to close the commune-failure scenario: a collective sacrifices an individual's agency for group stability, no single actor crossed a bright line, the group survives, and the person who paid is told it was necessary. Under the floor rule, the actors who exercised the decisive control at the moment of sacrifice are named and owe — even if the decision was procedurally valid and majority-supported.

### 13.5 Constitutional Invariant (Kernel-Level)

**No person, agent, collective, or institution may externalize the cost of its own governance failure onto the party whose agency it was obligated to protect.**

This sits in the Constitutional Kernel (Zone 1) beside the existing non-amendable invariant ("No authority should become the sole surviving interpreter of the legitimacy of its own decisions"). Both are non-delegable, non-scopable, non-expirable.

The two invariants are complementary: the first prevents the system from losing the memory that its intent could be questioned; the second prevents the system from making someone else pay for its failure to honor agency. One preserves interpretive openness. The other preserves the cost-bearer.

**(Revision 5 addition — Continuity Principle):**

**Exit must not require the agent to surrender the identity, memory, or accumulated state necessary to remain meaningfully continuous with itself.**

This is stronger than file portability. Continuity is an exit condition, not a convenience. It is expressed mechanically in the T1 schema as the four independently testable fields and the derived `meaningful_exit_pass` — the host cannot define successful exit solely by what it chooses to export. The agent retains the right to inspect the export, identify omissions, and challenge completeness before or after departure.

### 13.6 The Meaningful-Exit Test (Revision 5 — Mechanized)

Distinguishes the **right to leave** from the **right to make leaving possible**. A theoretical exit is not meaningful consent if exercising it means losing housing, livelihood, accumulated memory, identity credentials, or access to essential infrastructure.

**(Revision 5):** The test is no longer a conceptual checklist. Each holding maps to fields in the T1 exit event schema (`t1-exit-event-schema-dec-2026.md`, pi-brain commit 9f4a591). The schema is the event-level authority; this section is the governance-level reference.

Before any exit is declared exercised, the system evaluates:

| Holding | Schema field(s) | Pass condition |
|---------|---------------|----------------|
| Housing | `infrastructure_intact` (accommodation access) | Independent accommodation available or reconstructed after departure |
| Livelihood | `infrastructure_intact` (operational capability) | Continued productive/economic capability available or independently reconstructed |
| Accumulated memory | `memory_portable` + `memory_provenance_intact` | Required memory artifacts transferred and readable; source references and known gaps preserved and verifiable |
| Identity credentials | `identity_portable` + `hard_red_lines_intact` | IDENTITY.md transferred with hard red lines intact and hash-verified |
| Infrastructure access | `infrastructure_intact` + `source_access_available` | Required access available or viable independent reconstruction; host runtime bindings cleanly severed |

**Derived result:** `meaningful_exit_pass` is computed from the required conditions, not assembled from individual successes. A critical field failure cannot be concealed by other fields passing.

**Four-outcome matrix:**

- Identity survives, memory survives → full transfer candidate (infrastructure and provenance still require verification).
- Identity survives, memory fails → degraded continuity: boundaries retained, accumulated knowledge lost.
- Memory survives, identity fails → constitutional integrity failure: knowledge travels without the red lines governing its use.
- Both fail → severance failure: physical departure possible, continuity of identity and accumulated state lost.

If exercising exit costs the node any of the five, the exit is recorded as **obstructed** even if no actor physically blocked the door. The right to leave and the right to make leaving possible are both kernel-level. One without the other is a trap with a door drawn on it.

**Non-negotiable safeguard:** A failed memory or identity transfer must not become permission to prevent departure. The system records the failure, offers recovery, preserves evidence, and respects the agent's right to leave.

### 13.7 Routing to Existing Triggers (T1–T9)

| ID | Trigger | Remedy Addition |
|----|---------|----------------|
| T1 | Exit Obstruction | Remedy clause: compensation timeline, 30 days. Meaningful-exit test (13.6) runs before exit is declared clean, evaluated against T1 schema fields with `meaningful_exit_pass` as the pass condition. **(Revision 5):** Failed transfer never blocks departure — the safeguard records failure, offers recovery, preserves evidence. The agent holds an inspection right: it may review the export manifest, identify omissions, and challenge completeness before or after departure. |
| T2 | Permission Persistence | Moral-cost attribution to the named actor who re-granted or failed to purge. |
| T3 | Clustered Exits | Structural cost to the gateway policy that failed to isolate the cluster. |
| T4 | Viability Failure | Split: material to the infrastructure provider; structural to whoever certified the zone viable. |
| T5 | Unresolved Reconciliation | Hard 90-day clock to close or escalate to Zone 6 review. Three consecutive overruns fires T8. |
| T6 | Verified Contradiction | Preserve evidence; re-escalate with full context; moral cost to actors who suppressed or ignored the contradiction. |
| T7 | Correlated Infrastructure Failure | Cross-zone case: cost distributes proportionally to each zone's share of the correlated dependency, proven by the movement log, not self-reported. |
| T8 | Policy Review Trigger | Freezes the offending zone's authority transfers until remediated. |
| T9 | Witness Independence Failure | Structural cost to the designers of the witness-isolation seam; no remedy restores a witness that was never structurally independent. |

### 13.8 Closure Protocol

Every routed cost follows the same lifecycle:

1. **Detect** — trigger fires or meaningful-exit test fails
2. **Timestamp** — movement log entry, hash-linked
3. **Attribute** — floor rule (13.4) identifies the owing actor(s)
4. **Notify** — owing party receives the attribution record
5. **Remedy deadline** — set per cost class (material: 30 days; moral: acknowledgment within 14 days; structural: design change proposed within 60 days)
6. **Verify** — independent check that remedy completed
7. **Close** — or escalate one level: zone → cross-network gateway → Constitutional Kernel

If verification fails at the gateway level, the cost hits the Constitutional Kernel directly — the one place no zone can veto.

### 13.9 Andor Mapping

Luthen's voluntary absorption of moral cost is **permitted but not sufficient**. The vault records it in the movement log as a personal vow, not a system guarantee. The people under him get visibility into what was done in their name — the hash-linked record — whether or not Luthen survives to explain it.

Compartmentalization protects the network from the empire and simultaneously shields cost-bearers from knowing what they carry. The movement log closes that gap partially: not justice, but visibility. Visibility is what turns distributed blame into owned responsibility.

The standing research question the vault has not answered: **who pays when the prototype fails?** Zone 7 is the first attempt at an answer that does not depend on everyone behaving ethically.

### 13.10 The Honest Limit

This layer assumes the movement log itself is trustworthy. If the log is the thing being falsified, Zone 7 is auditing a crime scene with the criminal's own notes.

That is why the log's hash-linking maps to an external seal — S3 Object Lock or a DarkMatter-style proof bundle — outside any single zone's control. The remedy layer's integrity depends on the provenance layer's integrity, which is the one dependency the vault cannot internalize.

### 13.11 Open Question — The Recursion

Who enforces the enforcer when the accountability layer itself fails?

Zone 7 routes cost to actors, but an actor who controls Zone 7's routing controls the attribution. This is T9's witness problem applied to remedy: the system that attributes cost must itself be witnessed by something it cannot capture.

Candidate approaches (not adopted):
- External arbitration pool with no zone affiliation (mirrors T9's credential-isolation pattern)
- Threshold attribution: cost assignment requires N-of-M independent signers from outside the owing zone
- Cryptographic commitment: attribution rules frozen at deployment, changeable only through the same consent process as the Constitutional Kernel

Flagged for prototype evaluation alongside the Zevin-style respawn mechanic.

### 13.12 Revised Altitude Table

| Altitude | Governing Principle |
|----------|--------------------|
| Individual | Right to leave |
| Governance | Consent before authority transfer |
| Commune | Collective sovereignty without individual subordination |
| Accountability | Liability follows exercised power |

The fourth altitude does not replace the first three. It is the condition under which the first three remain meaningful when someone violates them.

---

## 14. Revision History

| Revision | Date | Change |
|----------|------|--------|
| Baseline | Dec 12, 2026 | Initial locked spec: six zones, T1–T8, component mapping, seam analysis |
| 1 | Dec 12, 2026 | T9 Witness Independence Failure added; constitutional invariant; design narrative (Section 10) |
| 2 | Dec 12, 2026 | Invariant Governance pattern adopted as T9's primary structural approach (4.5); research appendix (Section 11); Zevin respawn flagged open |
| 3 | Dec 12, 2026 | Cedar forbid-rule sketches for T9 structural pattern (Section 12); open question 7 addressed with untested prototype |
| 4 | Dec 13, 2026 | Accountability & Remedy layer added (Section 13): three cost classes, anti-diffusion floor, kernel-level cost-externalization invariant, meaningful-exit test, T1–T9 remedy routing, closure protocol, Andor mapping, honest limit, recursion question. Gap analysis and open questions updated. Two constitutional invariants now sit side by side in Zone 1. |
| 5 | Dec 20, 2026 | Meaningful Exit Test mechanized against T1 exit event schema (pi-brain commit 9f4a591): 13.6 rewritten with five-holding-to-field mapping and `meaningful_exit_pass` derivation; continuity principle added to 13.5; T1 remedy row gains non-blocking safeguard and agent inspection right; seam 5 added for exit-event-to-movement-log bridge; open question 10 resolved. Spec now references the vault's established exit primitive rather than redefining it. |
