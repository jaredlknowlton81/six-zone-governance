# xNode Simulator Integration Note

**Date:** 2026-12-20  
**Status:** Scaffold forked, integration pending  
**Sibling repo:** https://github.com/jaredlknowlton81/dao_simulator

## Purpose

The DAO Simulator fork (imgntn's original, TypeScript/Next.js) is the interactive demonstrator for the six-zone governance architecture. This note maps each zone and Zone 7/8 extension to the simulator's existing components so implementation work starts from real code rather than greenfield.

Recent external analysis of Networked Agentic Organizations (NAOs) clarifies two distinctions the simulator must surface: (1) autonomy (freedom to choose) versus agency (capacity to act), and (2) assumed alignment versus verified consent. These distinctions modify the Constitutional Kernel, Zone 3 interoperability, Zone 7 exit module, and the honesty banner below.

## Architecture Mapping

### Constitutional Kernel → Governance Plugins + Constraint Checker

The simulator ships 15 governance plugins and a headless engine. The Constitutional Kernel maps to:

- Plugin slot 0 (or a new dedicated plugin): the rules engine that validates every agent action against the constitution before execution.
- The 27 agent archetypes become the population of local AI operators whose behavior the kernel constrains.
- Fraud-proof pattern (from Seanrugg's ai_constitution Optimistic Constitutional Protocol) can be layered on as an audit-trail plugin: every rule violation produces a verifiable proof rather than a silent rejection.

**Autonomy vs Agency split (required):**  
The agent population is not homogeneous. Autonomy-bearing agents (those with meaningful exit rights and the capacity to refuse) must receive consent gates *before* constraint is applied. Agency-only agents (those that can act but cannot choose to leave) receive post-hoc audit. Dialogue is not authorization. Kernel veto rules must differ by class so the simulator can demonstrate the difference between an agent hierarchy with AI sprinkled on top and an actual networked agentic organization.

### Zone 3 → Cross-Network Interoperability + Outbound Handshake

Zone 3 currently covers inbound permission scope, expiry, and revocation. It must also cover the outbound case: when a local agent initiates coordination with another person's (or organization's) agent across a boundary.

- Credential check fires at two gateway points: before the coordination starts, and before every subsequent tool call.
- The simulator's Interoperability zone treats this handshake as a first-class event (not a config toggle). Failure or timeout of either check is logged and can trigger Zone 6 escalation or Zone 7 exit evaluation.
- This mirrors the tipping point of an NAO: agents collaborating with other people's agents across organizational boundaries.

### Right-to-Leave / Zone 7 → Exit + Five-Pillar Threshold

Zone 7's meaningful-exit test is not native to the DAO Simulator. It requires a new module:

- **Data model:** A `Participant` type with five pillar states (housing, livelihood, memory, identity, infrastructure), each holding a status enum: `SECURE`, `AT_RISK`, `FAILED`.
- **Invariant gates:** Three hard gates (I1 Human Dignity, I2 Non-Reversibility, I3 Systemic Non-Abandonment) implemented as pre-commit checks. An exit transaction cannot finalize unless all three pass.
- **Seven-step closure pipeline:** Scope & Diagnose → Assess & Prioritize → Design Remedies → Resource & Commit → Implement & Integrate → Monitor & Verify → Close & Handover. Each step is a state in the pipeline; transitions are blocked until the step's acceptance criteria are met.
- **Anti-diffusion floor:** A decay function applied to remedy gains. Skipping or rushing steps increases the erosion rate. Donors can lower the floor slider to watch gains evaporate.

**Assumed-alignment control condition (new):**  
Ship a default baseline state in which agents are treated as "fully aligned by assumption" with zero exit path (the travel-agent pattern). The five-pillar test and T1 exit are then compared against this baseline so donors can see the delta between assumed alignment and verified exit-readiness in a single view. This is the control condition against which all other exit scenarios are measured.

### Zone 8 → Failure-Injection Events

The simulator's existing black-swan / parameter-injection mid-run capability is the natural home for T10–T12:

- **T10 Persistent Pillar Failure:** Scripted event — a pillar stays `FAILED` across three remedy cycles. Pauses the pipeline.
- **T11 Invariant Breach:** Scripted event — an invariant checkbox is force-cleared. Pauses the pipeline.
- **T12 External Shock / System Capture:** Scripted event — an external shock card drawn mid-process that undermines the remedy pathway.

Each trigger forces the donor-facing choice: escalate to Zone 8 higher-authority review, or accept the degraded outcome. That choice is logged to the audit trail.

> **Open question:** The Zone 8 proposal file lists T10 as Purpose-Metric Divergence, T11 as Succession Opacity, T12 as Dissent Channel Collapse. The operational diagram and T10-T12-OPERATIONAL file use Persistent Pillar Failure, Invariant Breach, External Shock. Two taxonomies coexist. The simulator must bind to one — recommend the operational set (pillar/invariant/shock) since it aligns with Zone 7's pillar model, and file an issue to reconcile or retire the proposal-file versions.

## Scenario Packs (Syllabus-Mapped)

Seven donor-facing failure-injection packs, each named for a syllabus film:

1. **Ex Machina** — Agent with no constitutional limits. Donor watches an unconstrained agent accumulate authority; the kernel's veto is the only brake.
2. **Her** — No-exit-without-losing-your-life mode. Emotional dependency blocks the T1 exit; the five-pillar test refuses to certify.
3. **The Martian** — Human initiative plus distributed collaborative system. The person originates the survival questions while using external infrastructure to extend capability beyond what the local environment provides. Donor watches autonomy-bearing agency produce verified exit-readiness where the assumed-alignment baseline cannot.
4. **I Am Mother** — Benevolent control. A protective agent denies agency; donor must find the external check that doesn't exist inside the facility.
5. **Minority Report** — Predictive authority. A model's output crosses into rights; the cross-network handoff has no governance protocol.
6. **Leave the World Behind** — Node-failure cascade. Central connectivity drops; donor inspects what the local zone retains.
7. **Gattaca** — Data-as-destiny. A classification hardens into permanent judgment; donor attempts to reverse it and hits the non-reversibility wall.

## Honesty Banner Requirement

The simulator UI must display a persistent banner:

> *This is a simulated governance system. Simulated governance is not operational governance. Simulated alignment is not verified consent.*

No scenario may present simulated outcomes as real-world results. Agents that are "aligned by assumption" must be visibly marked as such so the epistemic failure mode is never hidden. This is non-negotiable for donor trust and for the project's epistemic integrity.

## Stack

- **Frontend:** React + Vite (browser-based, zero install for donors)
- **Engine:** Headless TypeScript governance core (forked from DAO Simulator)
- **Map layer:** MapLibre for geographic node placement (from agent-governance-sandbox pattern)
- **Rules engine:** Python constitutional library (Cognitive Thought Engine) wrapped via thin API for the open-source credibility layer
- **Audit trail:** Content-addressed external publication (Storacha) mandatory; local hash-chain permitted only as a non-authoritative mirror. Alternate destination required for ESCALATED fallback.

## Sequencing

1. Month 1: Ship browser simulator with Zone 7 exit module + one scenario pack (Ex Machina).
2. Month 2: Add remaining six scenario packs + Zone 8 triggers.
3. Month 3: Open-source the rules engine; use simulator as the public fundraising front door for the $50K hardware demonstrator.

## Related Docs

- `docs/ZONE-7-8-SIMULATOR-SPEC.md` — full data model and state machine
- Zone 7 closure process definition
- Zone 8 escalation triggers (T10–T12 operational)
- Film-to-zone mapping crosswalk
- Right-to-Leave T1 exit specification
