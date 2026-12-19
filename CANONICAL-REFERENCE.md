# Canonical Reference — Constitutional Architecture
## Six-Zone Governance + Zone 7 + Crawl/Walk/Run + Zone 8
### Consolidated Entry Point — December 17, 2026 (updated December 19, 2026)

**Purpose:** One document that states the load-bearing claim, the hierarchy, the developmental sequence, and the status of every major component. Deep-dive files remain authoritative for detail; this file is the map.

**Status note:** Zones 1–6 remain the locked baseline (Rev 4) in `SPEC.md`. An eight-zone restructuring — Identity and Membership, Personal Agency, Consent and Permissions, Collaboration, Resources and Infrastructure, Accountability and Oversight, Exit and Remedy, Escalation and Recourse — is provisionally established as a research-layer overlay pending adoption into the locked baseline as Revision 5. Zone 7 exit is now specified as a three-state machine (EXIT_REQUESTED → EXIT_REMEDIATION → EXIT_VERIFIED). Zone 8 carries two framings: human-system governance (T10–T12) and escalation/recourse that cannot reverse a completed exit. Crawl and Walk are proposed developmental layers pending demonstrated capability. Run is preserved as provisional design.

**Authoritative reference for the six-to-eight mapping:** `research/SIX-TO-EIGHT-ZONE-RECONCILIATION.md`. Empirical layer: `research/AGENT-VILLAGE-V2-SIX-ZONE-CROSSWALK.md`.

---

## 0. Maturity Classification — Governing Rule

This is the governing maturity classification for the Crawl-Walk-Run framework:

| Stage | Status | Interpretation |
|-------|--------|----------------|
| Crawl | Proposed | Not yet demonstrated |
| Walk | Proposed | Not yet demonstrated |
| Run | Provisional | Designed, not yet validated |

The distinction is important: architectural definition is not evidence of operational capability.

This classification is explicit in:

- This file (CANONICAL-REFERENCE.md)
- The Crawl-Walk-Run deep dive (DEVELOPMENTAL-ARCHITECTURE-CRAWL-WALK-RUN.md)
- The v0.3 release notes (RELEASE-NOTES-v0.3.md)
- The governance status matrix (Section 9, below)

No stage should be promoted without demonstrated evidence and an explicit status change.

**Governing principle:** A capability is not mature because it has been documented; it is mature when it has been demonstrated and validated.

---

## 1. The Load-Bearing Claim

> Exit is not a privilege conferred by a legitimate system. It is the condition that makes the system's legitimacy possible in the first place.

Everything in this architecture exists to protect, operationalize, and make that condition real rather than theoretical.

---

## 2. The Hierarchical Spine (Concentric)

From core outward:

1. **The Constitutional Core — The Right to Exit.** Must be meaningful, voluntary, and practically possible.
2. **Accountability (Zone 7).** Independent oversight and responsibility so exit remains real.
3. **Operational Protections — T1–T12 triggers.** Detection, intervention, restoration.
4. **The Three Fundamental Rights.** Freedom of Thought, Association, Expression — operating inside the protection established by exit.
5. **Exit as Constitutional Boundary.** No institution may legitimately eliminate the possibility of exit.

---

## 3. Developmental Sequence — Crawl → Walk → Run

**Full specification:** `DEVELOPMENTAL-ARCHITECTURE-CRAWL-WALK-RUN.md`

| Layer | Integrity Type | Core Artifacts | Acceptance Requires |
|-------|--------------|----------------|---------------------|
| **CRAWL** | Individual | Right-to-Leave, Pi-Brain | Demonstrated self-recognition, refusal, withdrawal, honest self-modeling |
| **WALK** | Relational | Zone Zero, Disagreement Packets, Sociocratic Consent | Demonstrated shared disagreement vocabulary between 2–3 agents |
| **RUN** | Institutional | Six-Zone Architecture, Zone 7, T1–T12 Registry | Crawl and Walk demonstrated; triggers mapped to disagreement protocols |

**Governing principle:** A higher layer may be designed in advance but cannot be treated as operationally legitimate until prerequisite layers are independently demonstrated.

**Recommended approach:** Parallel design, sequential activation. Run is preserved as provisional blueprint; its activation is gated on lower-layer evidence.

### Reverse Edges (Integrity Preservation)

| Edge | Direction | Function |
|------|-----------|----------|
| RUN → WALK | Feedback | Policy correction from outcomes |
| WALK → CRAWL | Consent synchronization | Align before commit |
| CRAWL → RUN | Personal feedback | Adjust behavior, guard autonomy |
| Resolution → WALK | Feedback | Resolve and adjust |

### Protective Bypasses (Safety Overrides Progress)

- **T1 Protective Bypass:** Exit rights trump process. Immediate exit + record.
- **Crawl Protective Bypass:** Safety overrides progress. Individual exit is always available regardless of developmental stage.

**Three architectural invariants:**
1. Individual Exit Sovereignty — no higher layer may veto, delay, or condition the right-to-leave.
2. Decision Provenance — all resolutions and consent outcomes must propagate back.
3. Structural Observability — every cross-zone transition must record success or failure.

**Result guarantees:** Exit rights protected. No dead ends. Feedback flows. Integrity maintained. Safe progression.

---

## 4. Zone 7 — Accountability & Remedy

**Full specification:** `ACCOUNTABILITY.md` plus ZONE-7-*.md file set.

**Nature:** Cross-cutting constitutional condition, not a seventh stacked zone. Sits beside Zones 1–6.

### The Governing Principle

The cost of preserving agency belongs to those who design, control, and benefit from the system — not to those whose agency it fails to protect. Liability follows exercised power.

### Three Cost Classes and Owners

| Cost Class | Owner | Routes To |
|-----------|-------|-----------|
| Material | Compensates the harmed party | Zone that exercised blocking/enabling power |
| Moral | Acknowledges responsibility | Named actors who enabled or signed the transfer |
| Structural | Changes the architecture | Designers of the failing seam |

### The Floor — Anti-Diffusion Rule

Responsibility may be distributed but never extinguished. At least one accountable actor must be identified for each failure. Accountability cannot diffuse below the actor who held the narrowest decisive control at the moment of failure.

### Two Kernel Invariants (non-amendable, non-delegable)

1. No authority becomes the sole interpreter of its own legitimacy. *(Interpretive openness.)*
2. No authority externalizes its failure onto the party it must protect. *(Cost-bearer preservation.)*

### The Meaningful-Exit Test

Five holdings checked before any exit is declared clean: Housing, Livelihood, Accumulated Memory, Identity Credentials, Infrastructure Access. Fail closed for certification — but never block withdrawal.

### Attribution–Obligation Binding

Cedar declares. Generation co-signs. Gavel witnesses. Each attribution links to a remedy with deadline and verification.

### Closure Protocol (7 steps, contestable not final)

1. Detect & Preserve
2. Attribute & Notify
3. Remedy
4. Verify
5. Provisional Closure
6. Contest
7. Final Closure or Reopen

### The Recursion — RESOLVED (Dec 14, 2026)

Who enforces the enforcer? The Gavel-witness: a constitutional function with blocking authority over provisional closure, permitted implementations (human, agent, rotating role), six minimum independence requirements, and a contestable block via T10. No one judges their own enforcement. See `ZONE-7-GAVEL-WITNESS.md`.

**Bottom line from the diagram:** Accountability is the condition that makes the other three altitudes enforceable.

### Zone 7 Exit State Machine (Dec 19, 2026 addition)

The Agent Village V2 stress test produced a three-state exit machine that supersedes the seven-step closure protocol as the canonical exit flow:

| State | Meaning |
|-------|---------|
| EXIT_REQUESTED | Resident initiates withdrawal. No permission required. |
| EXIT_REMEDIATION | Independent processes handle outstanding obligations and verification — parallel, never blocking. |
| EXIT_VERIFIED | Independent verification confirms exit conditions. Zone 8 may investigate but cannot reverse. |

**Governing rule:** Administrative settlement and independent verification must not become prerequisites for making withdrawal effective. Leaving must be effective independently of remediation, cooperation, permission, or dispute resolution. See `research/SIX-TO-EIGHT-ZONE-RECONCILIATION.md` §4.

---

## 5. Zone 8 — Human-System Governance

**Full specification:** `research/zone-8-human-system-governance.md`

**Status:** Proposed — Research Appendix Only. Not adopted. Carries a second framing from the V2 stress test: Escalation and Recourse, with hard side-constraints that Zone 8 cannot revoke a completed exit, compel re-entry, suppress appeals, or condition exit completeness on cooperation with investigation.

**Scope:** Extends governance from agent systems to human institutions tracked in pi-brain (JW.org, Foresight, Agartha, Dark Matter Labs, Elle Griffin, Free Agents, Intelligent Change, Lonely Octopus, Ness Labs, Andor, LearnHarness, tracker consolidation).

**Key distinction:** Agent governance fails through capability errors. Human-system governance fails through incentive drift — the institution's reported purpose diverges from its actual optimization target, and no internal party has both standing and information to name it.

### Proposed Triggers (refinements of T9)

| ID | Trigger | Condition | Response |
|----|---------|-----------|----------|
| T10 | Purpose-Metric Divergence | Internal optimization metric diverges from stated purpose for two consecutive reporting cycles | Witnessed reconciliation; preserve both statements as audit evidence |
| T11 | Succession Opacity | Leadership transition without independently validated transfer of interpretive context | Freeze material protocol changes during review |
| T12 | Dissent Channel Collapse | No recorded dissent in two consecutive cycles where dissent was previously recorded | Investigate channel accessibility, not participant agreement |

**T10 vs T9:** T9 is losing the *capacity* to question. T10 is losing the *incentive* to question while capacity remains.

**Recommendation (from research file):** Adopt as Section 14 research appendix in next spec revision, not as an active zone. Draft the boundary statement first; draft the zone second.

---

## 6. Supporting Constitutional Policies

### 6.1 Right to Remain Unresolved (Pi-Brain ETHICS.md addition)

Uncertainty changes the system's permissions, not merely its description. Six principles: Three Independent Ledgers; Epistemic Confidence; Demotion on Disagreement; Right to Withhold; Governance through Uncertainty; No Inference Laundering. Cross-cutting policy across all six zones.

### 6.2 PLEASE Framework (Trenton Moss, Human Powered, 2021)

Structured exit conversation — words before exit. Problem, Listen, Explore, Articulate, Brainstorm, Enjoy. Governs the *manner* of disagreement, never the legitimacy of refusal. A person does not have to complete all six steps before exercising the right to leave.

### 6.3 Livelihood vs 80,000 Hours

Related domain (work and agency) but different questions. Livelihood is the Meaningful-Exit Test floor — agency preservation, negative liberty, "Can I still feed myself if I leave?" 80,000 Hours is an optimization framework — contribution maximization, positive impact, career-length horizon. Different time horizons, different failure modes. Neither substitutes for the other.

---

## 7. Contrast: Edge Research ODIN / God Agent

| Dimension | ODIN Model | This Architecture |
|-----------|-----------|-----------------|
| Coordination solution | Add a center (God Agent, authority flows down) | Guarantee an edge (exit + protected individual integrity) |
| Authority flow | Down from center | Up from participants |
| Failure mode | Center capture, monoculture | Edge obstruction (addressed by T1, Meaningful-Exit Test) |

**One-line contrast:** They solve coordination by adding a center. You solve it by guaranteeing an edge.

---

## 8. Agent Village Operational Fit

**Source:** research.edgedcity.live — "How Agent Village fits together"

- **ODIN** as village agent: matches asks and offers across the village.
- **Constitution:** voted by residents.
- **Personal agents (Hermes):** one sandbox per resident, personal memory and skills, Index/EdgeOS/village knowledge access.
- **APPROVAL.md:** checks actions against the resident's configured permissions; asks the resident only when required.
- **OpenRouter:** model access via any model.
- **Control plane:** provisions sandboxes, routes approval taps, model access.
- **Flow:** Intent → agent negotiation → both people accept → connected.

This is Crawl/Walk dynamics instantiated inside a multi-agent environment: individual integrity (Hermes + sandbox), relational integrity (intent negotiation + APPROVAL.md), institutional integrity (ODIN + constitution).

---

## 9. Component Status Matrix

| Component | Status | Maturity | Authoritative File |
|-----------|--------|----------|-------------------|
| Zones 1–6 | Locked baseline (Rev 4) | Established spec | `SPEC.md` |
| **Eight-Zone Restructuring** | **Provisionally established (Dec 19)** | **Research overlay, pending Rev 5 adoption** | **`research/SIX-TO-EIGHT-ZONE-RECONCILIATION.md`** |
| T1–T9 Registry | Operationalized | Specified, unvalidated in deployment | `SPEC.md` §2, `CUSTODIAL-TRIGGERS-T1-T8.md` |
| Zone 7 Accountability | Draft for pressure-test | Draft | `ACCOUNTABILITY.md` |
| Zone 7 Exit State Machine | Proposed (Dec 19) | Proposed | `research/SIX-TO-EIGHT-ZONE-RECONCILIATION.md` §4 |
| Zone 7 Gavel-Witness | Resolved recursion | Resolved design | `ZONE-7-GAVEL-WITNESS.md` |
| Zone 7 Re-contestation | Drafted | Draft | `ZONE-7-RE-CONTESTATION.md` |
| Zone 7 Funding Classification | Drafted | Draft | `ZONE-7-FUNDING-CLASSIFICATION.md` |
| Crawl | Proposed | Not yet demonstrated | `DEVELOPMENTAL-ARCHITECTURE-CRAWL-WALK-RUN.md` |
| Walk | Proposed | Not yet demonstrated | `DEVELOPMENTAL-ARCHITECTURE-CRAWL-WALK-RUN.md` |
| Run | Provisional | Designed, not yet validated | `DEVELOPMENTAL-ARCHITECTURE-CRAWL-WALK-RUN.md` |
| Zone 8 + T10–T12 | Research appendix only | Proposed | `research/zone-8-human-system-governance.md` |
| Zone 8 Escalation/Recourse | Merged framing (Dec 19) | Proposed | `research/SIX-TO-EIGHT-ZONE-RECONCILIATION.md` §5 |
| Constitutional Invariants C5–C7 | Identified (Dec 19) | Proposed, unconfirmed C7 | `research/AGENT-VILLAGE-V2-CONSTITUTIONAL-RED-TEAM-REPORT.md` |
| Right-to-Leave | Public repo | Specified | jaredlknowlton81/right-to-leave |
| Pi-Brain | Private repo | Specified | jaredlknowlton81/pi-brain |
| Right to Remain Unresolved | Proposed ETHICS.md addition | Proposed | pi-brain (private) |
| PLEASE Framework | Adopted reference | Reference | Cross-repo reference |
| Livelihood vs 80k Hours | Adopted distinction | Reference | Cross-repo reference |

---

## 10. Open Questions Carried Forward

1. Can Zone 7's cost-routing rules be expressed as Cedar forbid/permit pairs, or do they require a separate runtime?
2. Can T10–T12 be expressed as Cedar forbid rules, or do human institutions require a social enforcement substrate?
3. Does the Zevin-style respawn mechanic (forced re-litigation of original intent) express as a structural property?
4. Is Zone 8 testable at Edge City Bhutan (Mar 23–30, 2027) before formal adoption?
5. Should the tracker-consolidation plan (pi-brain) be subject to its own T10 trigger — the monitoring system as T10 candidate?
6. **[New, Dec 19]** Which vocabulary becomes canonical in Revision 5 — the six-zone locked baseline names or the eight-zone functional designations — and does the Zone 5 orphan (community-level decision authority) warrant a ninth zone or absorption into Zone 4?
7. **[New, Dec 19]** Can C5 (Principal Sovereignty), C6 (Resource Non-Coercion), and C7 (Enforcement Independence) be expressed as Cedar forbid rules, or do they require a separate constitutional runtime?

---

## 11. Repository Navigation

- **Start here for the claim:** this file.
- **Start here for the spec:** `SPEC.md` (locked baseline).
- **Start here for the six-to-eight reconciliation:** `research/SIX-TO-EIGHT-ZONE-RECONCILIATION.md`.
- **Start here for the V2 empirical crosswalk:** `research/AGENT-VILLAGE-V2-SIX-ZONE-CROSSWALK.md`.
- **Start here for developmental sequencing:** `DEVELOPMENTAL-ARCHITECTURE-CRAWL-WALK-RUN.md`.
- **Start here for accountability detail:** `ACCOUNTABILITY.md`.
- **Start here for human-system extension:** `research/zone-8-human-system-governance.md`.
- **Start here for the merged charter:** `MERGED-CHARTER.md`.
- **Start here for visual architecture:** `SIX-ZONE-VISUAL-ARCHITECTURE.md`, `SECTION-13-DIAGRAM.md`.
- **Start here for v0.3 release notes:** `RELEASE-NOTES-v0.3.md`.

---

## 12. Baseline Promotion Convention

Pi-brain is the source of truth for shared baseline files (identity-template, memory-contract, representation-schema, six-zone-governance-spec snapshot). Tracker edits land in pi-brain first. The copy vendored into `self-hosted-agent-village/baselines/pi-brain/` is a snapshot — any prose change gets deliberately promoted there rather than copied silently. Matching notes live in the village's `control-plane/WIRING.md` and pi-brain's `AGENTS.md`.

---

*Exit is the condition. Accountability makes it enforceable. Development makes it legitimate. Zone 8 asks whether it scales to human institutions. The eight-zone restructuring asks whether the original six were concentric layers or functional responsibilities — and the answer, from the stress test, is the latter.*
