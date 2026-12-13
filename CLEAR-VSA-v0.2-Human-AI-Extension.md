# CLEAR × VSA v0.2 — Human–AI Collaborative Governance Extension

**Status:** Proposed design extension to CLEAR × VSA v0.1 Operating Charter  
**Date:** 12 December 2026  
**Classification key throughout:** Established (supported by existing research, standards, or documented frameworks) · Inference (conclusion drawn by connecting established ideas to the charter) · Proposal (new mechanism or design principle suggested for CLEAR × VSA)

---

## 0. Purpose of This Extension

**Proposal.** v0.1 defined CLEAR × VSA as an operating charter for organizations, communities, and human–AI partnerships. This extension does not replace v0.1. It adds a Human–AI governance layer that makes the framework usable as a *shared operating architecture* for coordinating different kinds of intelligence while preserving human agency, explicit authority, and the ability to withdraw.

**Central question this extension addresses:** How can humans and artificial intelligence systems work together, develop shared objectives, exercise appropriately bounded authority, challenge one another, and learn together without either party's role becoming invisible or unaccountable?

**Unresolved (not answered here):** Whether AI systems possess independent legal personhood, subjective experience, or human-style consent. This extension deliberately avoids assuming any of these. See Section 20.

---

## 1. What Existing Human–AI Research Contributes

### 1.1 Human–AI teaming: complementarity rather than replacement

**Established.** A 2026 paper in PNAS Nexus, *Toward a Science of Human–AI Teaming for Decision Making: A Complementarity Framework*, examines how human and AI capabilities complement each other. Its contributions include frameworks for partitioning responsibilities, developing shared understanding, calibrating trust, and continuous evaluation. (OUP Academic.)

**Inference.** v0.1 defines roles (Initiator, Participant, Decider, Advisor, Observer, Guardian) primarily as governance positions. Research supports adding a second dimension: collaborative capability.

**Proposal — Dual-dimension role model:**

| Governance role | Collaborative capability |
|---|---|
| Initiator | Frames problems and proposes direction |
| Participant | Contributes knowledge and reasoning |
| Decider | Exercises explicitly delegated authority |
| Advisor | Identifies options and trade-offs |
| Observer | Monitors and evaluates |
| Guardian | Protects agreed safeguards |

An AI may be highly capable of analysis without having authority to make the resulting decision. Capability and authority are tracked separately in the Authority Map (Section 3).

### 1.2 Human agency and oversight

**Established.** The OECD AI Principles (adopted 2019, updated 2024) emphasize human agency and oversight, transparency, robustness, and accountability. The NIST AI Risk Management Framework recognizes that human–AI configurations range from fully manual to fully autonomous, and that appropriate oversight depends on task consequences, not on approving every computational operation.

**Proposal — Foundational constitutional principle:**

> **Capability does not establish authority. Authority must be explicitly assigned, bounded, and reviewable.**

This is proposed as a constitutional-level principle of CLEAR × VSA, not a restatement of OECD or NIST text.

### 1.3 Mutual legibility

**Established.** Microsoft's Human-AI Interaction Guidelines (Amershi et al., CHI 2019) established 18 design guidelines across four stages: initial interaction, during interaction, when AI is wrong, and over time. They emphasize communicating capabilities and limitations, supporting correction, handling errors, and gathering feedback.

**Inference.** These guidelines map onto CLEAR stages:

| HAX design concern | CLEAR stage |
|---|---|
| Explain capabilities | Clarify |
| Understand context | Level |
| Enable user control | Establish |
| Handle errors and corrections | Air |
| Collect feedback and adapt | Review |

**Proposal — Mutual legibility requirement:** Humans must be able to understand what the AI is doing, why it proposes something, and what it cannot reliably establish. AI systems must receive sufficiently clear descriptions of human objectives, constraints, permissions, and corrections. This is a design requirement for inspectable working assumptions — not a claim that AI understands human intentions the way another person does.

### 1.4 Trust calibration and automation bias

**Established.** Research on automation bias (Romeo and Conti, 2025 review) documents both over-reliance on automated recommendations and the opposite failure of rejecting useful contributions. Three conditions result: under-trust (useful contributions ignored), calibrated trust (confidence proportional to demonstrated reliability), over-trust (errors go unchallenged).

**Proposal — Trust principle:**

> Trust is earned through observable performance, transparent limitations, and successful correction — not presumed from authority, fluency, or apparent intelligence.

**Proposal — Implementation:** A confidence and evidence record is maintained during CLEAR's Air stage, recording the basis for each material claim and its uncertainty.

---

## 2. Three Authority Domains

**Proposal.** Human–AI co-governance differs from human-in-the-loop systems. A human-in-the-loop system asks "Should the human approve this output?" A co-governance system asks: Who established the objective? Who controls resources? Who can change the objective? Who can authorize execution? Who can challenge the result? Who can stop the process? Who is accountable for consequences?

These questions map to three proposed authority domains:

1. **Human sovereignty** — Values, personal consent, individual rights, and decisions reserved to human participants.
2. **Delegated operational authority** — Explicitly bounded permissions for AI systems and human collaborators to execute agreed activities.
3. **Shared governance** — Jointly defined objectives, review processes, evidence standards, and collaboration rules.

These are proposed categories, not established universal categories of AI governance. Their boundaries are unresolved (Section 20).

---

## 3. Authority Map (Extended)

**Proposal.** The v0.1 Authority Map is extended with four fields per participant:

| Field | Definition |
|---|---|
| Governance role | One of Initiator / Participant / Decider / Advisor / Observer / Guardian |
| Collaborative capability | What the participant can contribute (analysis, framing, execution, monitoring) |
| Authority domain | Which of the three domains above applies |
| Permission record | Scoped, purpose-limited, time-limited delegation (see Section 4) |

**Established anchor:** NIST's recognition that role and oversight arrangements must vary by task and risk.

---

## 4. Reversible Delegation Protocol

**Proposal.** Every significant delegation carries defined scope, expiration, and revocation. Permission is not permanent merely because it was granted once.

| Permission | Scope | Duration |
|---|---|---|
| Analyze | Research specified material | One task |
| Recommend | Propose possible actions | One CLEAR cycle |
| Execute | Carry out approved actions | Until specified expiry |
| Monitor | Identify deviations | One VSA cycle |

**Revocation mechanism:** Any authorized participant may revoke a delegation at any time. Revocation is recorded in the Authority Record (Section 6) with timestamp and reason. Execution in progress at revocation time must halt at the next safe checkpoint — the exact checkpoint definition is an unresolved question (Section 20).

---

## 5. The AI Right to Surface Disagreement

**Proposal.** v0.1 protects human dissent. This extension adds symmetric protection for AI participants:

An AI participant may:
- Identify inconsistencies between a proposed action and earlier commitments
- Challenge unsupported factual claims
- Surface overlooked risks
- Present alternative interpretations
- Request clarification
- Refuse to represent an unsupported claim as established fact

**Critical boundary:** An AI's disagreement does not automatically confer veto authority. This preserves the distinction between epistemic contribution and governance authority. The Decider retains decision rights; the AI retains the right to be heard and recorded.

**Unresolved:** Whether and when an AI refusal to proceed (as distinct from surfacing disagreement) should trigger an automatic pause — see L4-AI safeguard 5 (Section 8).

---

## 6. Shared Governance Memory

**Proposal.** v0.1 proposes an evidence log surviving participant departure. This extension extends it into a Shared Governance Memory with five record types:

| Record | Purpose |
|---|---|
| Vision record | Why the collaboration exists |
| Authority record | Who may do what, with scope and expiry |
| Decision record | What was decided and why |
| Evidence record | What supports each decision |
| Learning record | What changed and what was discovered |

**Design requirement:** An AI system entering the collaboration must be able to reconstruct its authorized operating context from these records rather than assuming that prior conversational participation grants continuing authority.

**Established anchor:** NIST lifecycle governance and the principle that configuration changes must be disclosed (Section 8, safeguard 6).

**Unresolved:** Technical substrate for the memory (append-only log, versioned documents, database) — see Section 20.

---

## 7. Information Asymmetry Disclosure

**Proposal.** When one participant can process information faster or across a wider range than another, formal authority alone does not protect agency — the faster party can shape the decision before the decision-maker sees it.

For material decisions, the AI must disclose:
- What information it examined
- What information it did not examine
- What assumptions influenced its analysis
- What alternative interpretations exist
- Which conclusions are uncertain
- What evidence could change its recommendation

This strengthens v0.1's treatment of power differences and evidence disputes.

**Unresolved:** The definition of "material" for triggering this disclosure — see Section 20.

---

## 8. AI-Specific L4 Safeguards

**Proposal.** Six protections added to v0.1's L4 safeguard set:

1. **Bounded delegation** — AI permissions must be explicitly scoped, purpose-limited, and time-limited.
2. **Capability disclosure** — AI systems must not present uncertain capabilities or unsupported claims as established facts.
3. **Independent verification** — Material AI-generated claims must be verifiable through appropriate evidence.
4. **Authority non-escalation** — AI cannot expand its own permissions through conversation, inference, or accumulated participation.
5. **Safe interruption** — Authorized participants must have practical mechanisms to pause, revoke, or terminate delegated operations.
6. **Continuity and provenance** — Decisions, permissions, material AI contributions, and changes in system configuration must be recorded.

**Rationale for safeguard 6:** An AI system may change operationally even when human participants believe the agreement is unchanged. A model update, new connected tool, or expanded permission can materially alter what an AI participant can do. The charter must therefore distinguish four things:

- The collaboration agreement
- The AI system's current capabilities
- The AI system's actual permissions
- The operator's responsibilities

---

## 9. Collaboration Integrity Layer (CIL)

**Proposal.** The CIL is a continuous monitoring mechanism that checks whether actual collaboration remains consistent with the agreed governance structure. It is not a periodic review; it operates throughout.

| Integrity dimension | Question |
|---|---|
| Consent | Is participation still authorized? |
| Authority | Are actions within delegated permissions? |
| Evidence | Are claims appropriately supported? |
| Alignment | Are actions traceable to the Vision? |
| Transparency | Are assumptions and limitations visible? |
| Reversibility | Can unauthorized or harmful activity be stopped? |
| Accountability | Is responsibility traceable? |

**Proposed operating logic:**

```
VSA Invitation
    → CLEAR Agreement
    → Establish Authority
    → Authorize Actions
    → Human–AI Collaboration
    → Integrity Monitoring
         ├— [intact] → Review and Learn → (loop)
         └— [breach] → Pause or Contain
                    → Preserve Evidence
                    → CLEAR Reconciliation
                         ├— [reauthorized] → Authorize Actions
                         └— [not reauthorized] → Exit or Dissolution
```

**Implementation note:** The CIL may begin as a shared document and operational checklist before any software implementation. Software is not a prerequisite.

**Unresolved:** Who operates the CIL, and whether the CIL itself requires governance oversight (a potential infinite regress) — see Section 20.

---

## 10. Adapted CLEAR Protocol for Human–AI Partnerships

| Stage | Human responsibility | AI responsibility | Required artifact |
|---|---|---|---|
| C — Clarify | State objectives and desired outcomes | Identify ambiguity and ask questions | Shared objective |
| L — Level | Establish values and priorities | Identify trade-offs and alternatives | Priority record |
| E — Establish | Assign authority and permissions | Disclose capabilities and operating limits | Authority map |
| A — Air | Challenge assumptions and examine evidence | Surface uncertainty, contradictions, and risks | Evidence and assumptions log |
| R — Review | Evaluate outcomes and renew consent | Report performance and deviations | Review and renewal record |

**Important addition to E:** The stage establishes not only who has decision rights but who has execution permissions. Example partition: the human decides whether a project proceeds; the AI recommends strategy; the human authorizes a defined set of actions; the AI executes only within that authorization; both contributions are recorded; the human or designated operator retains real-world accountability.

This makes the distinction between recommending, deciding, and executing operational rather than merely philosophical.

---

## 11. Evaluation Metrics (Human–AI Extension)

**Proposal.** Extending v0.1's indicators:

| Metric | What it measures |
|---|---|
| Authority compliance | Actions within authorized scope |
| Evidence traceability | Claims with identifiable support |
| Correction responsiveness | How effectively errors are corrected |
| Trust calibration | Whether confidence matches observed reliability |
| Human agency | Whether participants retain meaningful control |
| AI contribution quality | Usefulness of AI contributions |
| Contradiction resolution | Quality and timeliness of reconciliation |
| Renewal integrity | Whether permissions and consent are re-confirmed |

**Methodological caution (Proposal):** A high number of AI contributions is not evidence of successful collaboration. Neither is a high human approval rate. The goal is improved decision quality, preserved agency, and reliable execution.

---

## 12. Pilot Design

**Proposal.** Rather than immediately adopting the full extension, test through a bounded pilot.

**Pilot: CLEAR × VSA Human–AI Collaboration Protocol**

- **Objective:** Determine whether explicit authority, transparent reasoning, contradiction handling, and renewal improve collaboration quality.
- **Duration:** 30 days.
- **Constraint:** Low-risk, reversible activities only. No external financial, legal, or consequential operational actions delegated merely to test the framework.

| Phase | Activity | Output |
|---|---|---|
| 1 | Issue VSA invitation | Shared purpose and scope |
| 2 | Establish CLEAR roles | Authority and responsibility map |
| 3 | Begin collaboration | Documented work |
| 4 | Introduce disagreements | Contradiction and evidence records |
| 5 | Review performance | Integrity assessment |
| 6 | Renew or exit | Updated agreement |

### Test scenarios

**Scenario A — Research partnership.** Human and AI on a complex research question. AI proposes hypotheses; human evaluates relevance; both identify contradictory evidence; conclusions recorded with provenance. *Test: Can CLEAR prevent unsupported claims from becoming accepted conclusions?*

**Scenario B — Project governance.** Human leads a project with multiple AI agents (one researches, one evaluates risks, one manages documentation). Human retains explicitly defined decision authority. *Test: Can VSA and L4 prevent authority creep across multiple agents?*

**Scenario C — Long-term collaboration.** Human and AI maintain an evolving project across sessions and model versions. Shared governance records preserve continuity; permissions renewed; capability changes disclosed; departing systems replaceable without losing institutional knowledge. *Test: Can the collaboration survive participant and technology changes without losing governance integrity?*

---

## 13. The Human–AI Collaboration Principle

**Proposal.** Foundational statement for a future charter version:

> Human–AI collaboration shall be governed by explicit purpose, bounded authority, transparent contributions, evidence-sensitive reasoning, continuous review, and reversible participation.
>
> Differences in capability shall not automatically confer authority. Influence shall not silently become control. Participation shall not imply consent to future actions. Delegation shall not eliminate accountability.
>
> The collaboration shall preserve the ability of participants to question, correct, constrain, replace, or discontinue the arrangements under which they work together.

This is an original proposed principle, not a quotation from an existing standard.

---

## 14. Design Priorities

**Proposal.** Three priorities for v0.2:

1. **Constitutional collaboration** — Boundaries that neither conversational influence nor operational convenience can silently override.
2. **Mutual epistemic accountability** — Humans and AI distinguish evidence, interpretation, uncertainty, and recommendation. Neither holds an automatic monopoly on correctness.
3. **Continuity without dependency** — Collaboration preserves knowledge and commitments without making any participant indispensable.

---

## 15. Open Questions (Unresolved)

The following are identified as unresolved rather than answered:

1. **Technical substrate** for Shared Governance Memory (append-only log vs. versioned documents vs. database).
2. **Materiality threshold** triggering Information Asymmetry Disclosure.
3. **Safe checkpoint definition** for halting in-progress execution upon revocation.
4. **CIL operator** — who runs the integrity layer, and whether the CIL requires its own governance oversight.
5. **Multi-party invitation mechanics** for collaborations with more than two participants.
6. **AI-agent adaptations** — how the protocol maps when the "AI participant" is a multi-agent system rather than a single model.
7. **Legal and regulatory interaction** — how the framework interacts with applicable law on AI liability and accountability.
8. **Cross-system portability** — whether governance records transfer when an AI provider or model changes.

Deliberately *not* assumed: machine consciousness, independent legal personhood, or human-style consent capacity for AI systems.

---

## 16. Research Foundation

Sources informing this extension, distinguished by type:

1. **NIST AI Risk Management Framework (2023)** — Established risk-management guidance; Appendix C on human–AI interaction is directly relevant.
2. **OECD AI Principles (updated 2024)** — Established international principles; human agency, transparency, accountability.
3. **Amershi et al., Guidelines for Human-AI Interaction (CHI 2019)** — Foundational validated design research.
4. **PNAS Nexus (2026), Toward a Science of Human–AI Teaming** — Academic research on complementarity and coordination.
5. **Romeo and Conti (2025), Automation Bias review** — Academic review of inappropriate reliance.

These sources offer different kinds of evidence and should not be treated as interchangeable or equally authoritative.

---

## 17. Relationship to v0.1

- v0.1 (Operating Charter) remains the foundation: continuous consent, local authority, evidence preservation, contradiction flags, protected exit, roles, decision rights, renewal cycle, L4 safeguards, accountability and appeal.
- This extension adds Sections 1–16 above as explicitly labeled proposed design choices.
- Where v0.2 and v0.1 conflict, v0.1 governs until parties formally adopt v0.2.
- Learning, participation, and contribution do not confer decision-making authority (v0.1 principle, preserved).

---

## Proposed Identity Statement

> **CLEAR × VSA**  
> *A Constitution for Collaborative Intelligence*  
> Shared purpose. Bounded authority. Transparent reasoning. Continuous consent. Accountable action.

---

*End of v0.2 extension. All unmarked statements herein are Proposals unless labeled Established or Inference.*
