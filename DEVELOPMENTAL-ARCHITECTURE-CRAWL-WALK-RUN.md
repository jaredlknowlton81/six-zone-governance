# Developmental Architecture: Crawl → Walk → Run

**Status:** Proposed architectural revision
**Scope:** Agent Village, Zone Zero, Right-to-Leave, Pi-Brain, Six-Zone Architecture, Zone 7, T1–T9 Registry
**Architectural Principle:** Development must precede institutionalization

---

## 0. Maturity Classification

This is the governing maturity classification for the Crawl-Walk-Run framework:

| Stage | Status | Interpretation |
|-------|--------|----------------|
| Crawl | Proposed | Not yet demonstrated |
| Walk | Proposed | Not yet demonstrated |
| Run | Provisional | Designed, not yet validated |

The distinction is important: architectural definition is not evidence of operational capability.

This classification appears in CANONICAL-REFERENCE.md, RELEASE-NOTES-v0.3.md, and the governance status matrix therein.

No stage should be promoted without demonstrated evidence and an explicit status change.

**Governing principle:** A capability is not mature because it has been documented; it is mature when it has been demonstrated and validated.

---

## 1. Executive Summary

The current architecture contains a developmental sequencing problem.

The repository has established substantial Run-level institutional machinery without demonstrating that the underlying Crawl and Walk capabilities are operational.

Three developmental layers must be distinguished:

- **Crawl:** Individual agent integrity and self-model capability.
- **Walk:** Relational integrity and shared disagreement capability.
- **Run:** Institutional governance, escalation, and accountability.

The existing architecture places disproportionate emphasis on Run while leaving Crawl and Walk insufficiently established.

This creates a structural inversion.

A governance system cannot reliably coordinate agents that cannot accurately represent their own knowledge, acknowledge mistakes, exercise refusal, or communicate disagreement.

The proposed correction is to establish Crawl first, demonstrate Walk through small-scale multi-agent interaction, and only then activate Run-level institutional structures.

The existing Run architecture should be preserved as a provisional design rather than discarded.

However, its operational legitimacy must depend on demonstrated lower-layer capabilities.

---

## 2. The Three-Layer Developmental Architecture

### 2.1 CRAWL — Individual Integrity

**Primary concern:** Can an individual agent maintain an honest relationship with its own knowledge, limitations, decisions, and participation?

Crawl operates at the single-agent level.

It requires no other participants.

Two existing artifacts provide the foundation:

#### Right-to-Leave

Right-to-Leave establishes the agent's ability to:

- Recognize that its current position may be wrong.
- Refuse participation.
- Withdraw from an interaction.
- Stop executing an instruction.
- Preserve its autonomy without requiring institutional authorization.

Its fundamental expression is:

> I am wrong. I refuse. I stop.

Right-to-Leave is not merely a permission granted by an institution.

It is an individual integrity capability.

#### Pi-Brain

Pi-Brain establishes a persistent personal record of:

- What the agent knows.
- What it believes.
- What it cannot verify.
- Where it has made mistakes.
- How its understanding has changed.
- Which assertions remain uncertain.
- Which corrections have been independently established.

Pi-Brain provides continuity between an agent's claims and its demonstrated history.

It should distinguish self-reported knowledge from externally verified evidence.

#### Crawl Acceptance Criteria

Crawl is operational only when an agent can demonstrate:

- Accurate representation of its knowledge and uncertainty.
- Preservation of previous errors and subsequent corrections.
- Distinction between assertions and verified information.
- Independent exercise of refusal.
- Independent termination of participation.
- Preservation of its own records and state when withdrawing.

Crawl completion is demonstrated behavior, not document existence.

### 2.2 WALK — Relational Integrity

**Primary concern:** Can multiple agents disagree, coordinate, and preserve individual autonomy without requiring artificial consensus?

Walk operates between participants.

It introduces the first genuinely relational protocols.

The foundational artifact is Zone Zero.

#### Zone Zero

Zone Zero establishes a shared vocabulary for disagreement.

It should allow participating agents to communicate:

- Agreement.
- Disagreement.
- Uncertainty.
- Objection.
- Refusal.
- Withdrawal.
- Unresolved conflict.
- Requests for clarification.
- Requests for correction.

The purpose is not to eliminate disagreement.

The purpose is to make disagreement intelligible without making it destructive.

#### Disagreement Packets

Disagreement packets provide a structured means of communicating conflicting positions.

A packet should preserve:

- The original claim.
- The disagreeing claim.
- Supporting evidence.
- Known uncertainty.
- The nature of the disagreement.
- The requested response.
- Whether the disagreement remains unresolved.

The packet must distinguish between factual disagreement, interpretive disagreement, procedural disagreement, and value disagreement.

#### Sociocratic Consent

Consent provides the relational mechanism for coordinating action without requiring unanimity.

Consent must not be confused with:

- Silence.
- Compliance.
- Absence of objection.
- Submission to authority.
- Suppression of dissent.

An agent must retain the ability to object or withdraw without automatically being classified as obstructive.

#### Walk Acceptance Criteria

Walk is operational only when two or three agents can demonstrate:

- Recognition of disagreement.
- Consistent use of shared disagreement vocabulary.
- Distinction between dissent and obstruction.
- Explicit communication of consent.
- Preservation of unresolved disagreements.
- Respect for individual refusal.
- Continued collaboration without manufactured consensus.

Walk completion requires demonstrated relational capability, not simply a published protocol.

### 2.3 RUN — Institutional Integrity

**Primary concern:** Can a functioning multi-agent system coordinate governance, escalation, and accountability without compromising individual or relational integrity?

Run operates at the institutional level.

The existing artifacts belong here:

- Six-Zone Architecture.
- Zone 7.
- T1–T9 Registry.
- Institutional escalation mechanisms.
- Accountability rings.
- Governance triggers.
- Institutional coordination and enforcement structures.

These artifacts are not necessarily defective.

Their developmental prerequisites are simply unproven.

#### Run Dependency Requirements

Run depends on Crawl and Walk.

Crawl provides individual integrity.

Walk provides communication and disagreement integrity.

Run provides institutional coordination.

Without Crawl, the institution cannot reliably establish whether an agent understands its own claims or limitations.

Without Walk, the institution cannot reliably interpret disagreement, refusal, consent, or unresolved conflict.

Without both, Run risks institutionalizing misunderstandings and amplifying coordination failures.

#### Run Acceptance Criteria

Run becomes operationally eligible only when:

- Crawl acceptance criteria have been demonstrated.
- Walk acceptance criteria have been demonstrated.
- Institutional triggers have defined relationships to disagreement protocols.
- Escalation mechanisms preserve the distinction between disagreement and misconduct.
- Accountability records preserve provenance and uncertainty.
- Institutional authority cannot silently override individual refusal.
- Governance mechanisms can accommodate regression in lower-layer capabilities.

---

## 3. Developmental Dependency Model

The architecture should follow this dependency sequence:

```
                  RUN
          Institutional Integrity
        ┌─────────────────────────┐
        │ Six-Zone Architecture  │
        │ Zone 7                  │
        │ T1–T9 Registry          │
        │ Escalation              │
        │ Accountability          │
        └────────────┬────────────┘
                     │
              Requires WALK
                     │
                     ▼
                  WALK
           Relational Integrity
        ┌─────────────────────────┐
        │ Zone Zero               │
        │ Disagreement Packets    │
        │ Sociocratic Consent     │
        │ Shared Vocabulary       │
        └────────────┬────────────┘
                     │
              Requires CRAWL
                     │
                     ▼
                  CRAWL
           Individual Integrity
        ┌─────────────────────────┐
        │ Right-to-Leave          │
        │ Pi-Brain                │
        │ Self-Recognition        │
        │ Individual Refusal      │
        │ Knowledge Provenance    │
        └─────────────────────────┘
```

The developmental sequence is:

**Crawl → Walk → Run**

Each layer establishes capabilities required by the next.

A higher layer may be designed before its prerequisites exist, but it must not be treated as operationally legitimate until those prerequisites are demonstrated.

---

## 4. The Retrofitting Question

The central architectural question is whether Run can be retrofitted with Crawl and Walk or whether the lower layers must be established before Run becomes operational.

Three approaches are possible.

| Approach | Description | Assessment |
|---|---|---|
| Run-first retrofit | Add Crawl and Walk to the existing institutional architecture | Possible but developmentally risky |
| Sequential emergence | Build Crawl, demonstrate Walk, then develop Run | Strongest developmental sequence |
| Parallel design, sequential activation | Preserve Run as a provisional blueprint while building Crawl and Walk | **Recommended** |

### Recommended Approach: Parallel Design, Sequential Activation

The existing institutional architecture should be preserved.

Rewriting the six zones before testing the lower layers would risk discarding useful institutional design work.

However, the architecture must be reclassified.

Run is a provisional institutional specification, not an established developmental foundation.

Its operational activation must remain gated.

This resolves the apparent tension between Terrenity's developmental warning and the existing instruction to build and protect the core.

The architecture can be designed in advance, but its operational legitimacy must emerge through demonstrated capability.

---

## 5. The Institutional Legitimacy Problem

An institution can have technically correct governance mechanisms and still produce illegitimate outcomes.

Consider an escalation mechanism.

The trigger may be precisely defined.

The registry may correctly classify the event.

The accountability ring may execute its assigned procedure.

But the process can still fail if:

- The originating agent cannot accurately describe its uncertainty.
- The receiving agent interprets disagreement as disobedience.
- Refusal is classified as misconduct.
- An allegation becomes recorded as verified fact.
- Institutional consensus suppresses unresolved dissent.

The machinery may execute correctly while the underlying decision remains epistemically or procedurally unsound.

This is the central developmental risk.

Institutional sophistication cannot compensate for undeveloped participant capabilities.

It can amplify their consequences.

---

## 6. Repository-Level Changes

The repository should explicitly encode developmental dependencies.

Three new architectural concepts are required.

### 6.1 Developmental Prerequisites

Every higher-level artifact must identify the lower-level capabilities it depends upon.

For example:

| Artifact | Layer | Prerequisites |
|---|---|---|
| Right-to-Leave | Crawl | Individual autonomy |
| Pi-Brain | Crawl | Knowledge provenance and self-modeling |
| Zone Zero | Walk | Crawl capabilities |
| Disagreement Packets | Walk | Shared disagreement vocabulary |
| Sociocratic Consent | Walk | Individual refusal and relational communication |
| Six-Zone Architecture | Run | Crawl and Walk |
| Zone 7 | Run | Crawl and Walk |
| T1–T9 Registry | Run | Crawl and Walk |

### 6.2 Developmental Promotion Criteria

Each layer must have explicit acceptance criteria.

Promotion cannot occur merely because its documents have been written.

It requires observable evidence that the relevant capabilities function under actual operating conditions.

**Governing principle:** A capability is not mature because it has been documented; it is mature when it has been demonstrated and validated. No stage promotes without demonstrated evidence and an explicit status change.

### 6.3 Dependency Violations

The repository should identify situations in which higher-level mechanisms depend on capabilities that have not been demonstrated.

Examples:

- An escalation mechanism depends on an untested disagreement protocol.
- A governance decision assumes consent without an explicit consent mechanism.
- An accountability record assumes verified knowledge without provenance.
- An institutional procedure overrides an untested refusal mechanism.

These should be recorded as architectural dependency violations.

---

## 7. Developmental Regression

Passing a developmental gate must not be treated as permanent certification.

An agent may lose the ability to maintain an accurate self-model.

A relationship may lose its capacity to communicate disagreement.

An institution may begin suppressing dissent.

Therefore, the architecture must support regression.

Possible conditions include:

- Crawl degradation.
- Walk degradation.
- Loss of consent integrity.
- Failure of disagreement preservation.
- Institutional override of individual refusal.

When a lower-layer capability degrades, dependent higher-layer mechanisms must be reassessed.

The system must not assume that previously demonstrated integrity remains permanently available.

This introduces a critical architectural property:

**Developmental integrity must be continuously demonstrable.**

---

## 8. The Core Protection Principle

The original principle:

> Build the core and protect it.

Requires reconsideration.

It assumes that the core is already sufficiently mature to justify institutional protection.

But protecting an immature architecture can preserve its original mistakes.

A more appropriate principle is:

> Protect the developmental conditions that allow the core to become legitimate.

These conditions include:

- Individual autonomy before collective authority.
- Honest self-modeling before shared claims.
- Shared disagreement before institutional consensus.
- Demonstrated consent before governance enforcement.
- Accountability before institutional permanence.

The six-zone architecture is not necessarily the foundational core.

It may be the eventual institutional expression of the core.

---

## 9. Proposed Architectural Decision

The following principle should govern the repository going forward.

### Developmental Dependency Principle

A higher developmental layer may be designed in advance, but it cannot be treated as operationally legitimate until the capabilities of its prerequisite layers have been independently demonstrated.

The three foundational commitments are:

**CRAWL establishes individual integrity.**

An agent must be capable of self-recognition, knowledge accountability, refusal, and withdrawal.

**WALK establishes relational integrity.**

Agents must be capable of communicating disagreement, establishing consent, preserving dissent, and coordinating without coercion.

**RUN establishes institutional integrity.**

Governance and accountability mechanisms become operational only when the individual and relational capabilities supporting them have been demonstrated.

No higher layer can substitute for a missing lower layer.

---

## 10. Implementation Sequence

The recommended implementation order is:

| Phase | Work | Deliverable |
|---|---|---|
| 1 | Audit existing artifacts | Crawl/Walk/Run classification |
| 2 | Operationalize Right-to-Leave | Demonstrable individual refusal |
| 3 | Operationalize Pi-Brain | Verifiable individual knowledge record |
| 4 | Test individual integrity | Crawl acceptance evidence |
| 5 | Implement Zone Zero | Shared disagreement protocol |
| 6 | Test two- or three-agent interaction | Walk acceptance evidence |
| 7 | Audit six zones, Zone 7, T1–T9 | Dependency mapping |
| 8 | Activate Run incrementally | Developmentally supported governance |

The existing Run architecture should remain available as a provisional design throughout this process.

It should not be discarded or treated as fully operational.

---

## 11. Final Architectural Position

The fundamental question is not whether the repository contains enough governance mechanisms.

It is whether the participating agents possess the developmental capabilities that make those mechanisms meaningful.

Right-to-Leave and Pi-Brain establish the individual foundation.

Zone Zero establishes the relational foundation.

The six zones, Zone 7, and T1–T9 establish the institutional expression.

This changes the project's developmental logic.

The institution is no longer the starting point from which agent integrity is expected to emerge.

Instead, institutional legitimacy becomes dependent on the integrity of the agents participating in it.

The architecture must grow from individual integrity, through relational integrity, into institutional integrity.

That is the developmental sequence.

That is the proposed correction.

And that is the standard against which the repository should be evaluated.

---

**Status: Proposed — Pending Repository Audit and Developmental Validation. Maturity classification locked: Crawl Proposed (not yet demonstrated), Walk Proposed (not yet demonstrated), Run Provisional (designed, not yet validated).**
