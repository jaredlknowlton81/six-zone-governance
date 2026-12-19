# LIOS Architecture Analysis

**Source:** LIOS poster — "Personal Agentic Intermediary & Distributed Intelligence Architecture" (v0.1)
**Date:** 2026-12-19
**Status:** Snapshot analysis, not normative. LIOS is treated as v0.1 candidate; six-zone repo remains the normative spec it must earn compliance with.

---

## Top-Row Flow (Perception to Participation)

1. **HUMAN** — provides intent: "Help me figure this out."
2. **PERSONAL AGENTIC INTERMEDIARY** (Local Intelligence Node & Interface) — local specialized agents, local models, local memory, local maps, sensors, evaluation, capability discovery. Translates human intent into governed capability.
3. **LIOS NODE** — access to a governed capability ecosystem: ATLAS, LINT, STAIR-G, other LIOS nodes, research systems, distributed intelligence. The intermediary connects you to the right capabilities.
4. **DISTRIBUTED INTELLIGENCE** — many nodes, shared learning, new capability space. Local A/B/C learning nodes feed a LIOS network.
5. **EXPERIENCE — LEARNING → NEW CAPABILITY SPACE** — action, experience, outcome feed a continuous loop of growth.

## The Seven-Layer Intelligence Architecture

From perception to participation — with governance at every layer.

### Layer 1 — Intelligence
- **Question:** Can it think?
- **Candidate capabilities:** Multiplicity, Epistemic Stack, Tool AI, Aviary / Agent Laboratory, Bounded Agents
- **Function:** Multiple models and specialized agents can reason, use tools, evaluate evidence, and operate within explicit boundaries.
- **Pipeline:** Question → Multiplicity → Multi-Model Reasoning → Epistemic Evaluation → Tool Use → Bounded Agent Action

### Layer 2 — Evaluation
- **Question:** Can it determine whether it is working?
- **Candidate capabilities:** Evals for Evals, Capability Discovery
- **Function:** The system does not automatically improve itself. Instead: Observation → Proposal → Validation → Adaptation.
- **Pipeline:** Question → Action → Outcome → Evaluation → Evaluation of Evaluation → Capability Discovery → Experiment

### Layer 3 — Memory / Knowledge
- **Question:** Can it remember, understand, and maintain continuity over time?
- **Candidate capabilities:** ATLAS Knowledge Graph, Learning Observatories, Cognition Ledger
- **Function:** Persistent memory supports understanding, context, and continuity (not truth or authority).
- **Contents:** Experience, Observation, Capability, ATLAS (Knowledge, Relationships, Evidence, Provenance, State), Cognition Ledger
- **Pipeline:** Experience → Observation → Capability → Continuity → Cognition Ledger

### Layer 4 — Distributed Intelligence
- **Question:** Can intelligence exist across nodes?
- **Candidate capabilities:** Global Learning, Community Mesh, Decentralized AI
- **Function:** Separates what the system can do from what it may do, and what it will pursue.
- **Structure:** LIOS Network (Node A/B/C Local Learning) → Shared Learning → New Capability Space
- **Each node maintains explicit:** Authority, Boundaries, Evidence, Local state
- **Distributed intelligence does not require centralized intelligence.**

### Layer 5 — Agency / Authority
- **Question:** Who is responsible? What can it do? What may it do?
- **Candidate capabilities:** Key Vault, Identity & Access, Policy & Governance, Delegation
- **Function:** Grounds intelligence in the actual world — people, places, objects, events, and conditions.
- **Identity → Authority → Capability → Commitment → Action**
- Intelligence + Authority = Capability + Permission. Commitment = what you pursue.

### Layer 6 — Context / Environment
- **Question:** What is happening now? What matters?
- **Candidate capabilities:** Sensors & Field, Local Context, World Models, Real-time Signals
- **Function:** Context is not the same as knowledge. It is the present that shapes the next step.
- **Sensors/Field → Context Model → Local + Global State → Relevance → Action**

### Layer 7 — Experiences & Outcomes
- **Question:** Did it help? What did we learn? What should we do next?
- **Candidate capabilities:** Personalization, Feedback Loops, Growth & Adaptation, Long-term Memory
- **Function:** Turns experience into learning, strengthens memory, and expands what's possible.
- **Experience → Feedback → Learning → Adaptation → New Capability Space**

## Footer Principles

Safety (Prevents harm) · Privacy (Protects people) · Transparency (Builds trust) · Accountability (Enables responsibility) · Equity (Ensures access) · Human Agency (Always central)

Tagline: "Not just more intelligence. More meaningful participation."

---

## Apple Watch — Hardware Acquisition Placement

**Decision:** The Apple Watch belongs in **Layer 1 (Intelligence)** as the sensor and local-compute substrate, and secondarily informs **Layer 6 (Context / Environment)**.

### Why Layer 1

Hardware acquisition is the provisioning step that makes Layer 1 real. The watch is drawn in the Personal Agentic Intermediary box with "Sensors" listed among its capabilities. You cannot run multiplicity, tool use, or bounded agents without a physical device collecting signals at the edge. The acquisition decision is upstream: it determines what perceptual hardware the intelligence stack is allowed to depend on.

### Why It Also Touches Layer 6

The watch's always-on sensing is what builds the local context model — real-time signals, local state, relevance. But Layer 6 *consumes* the hardware; Layer 1 *provisions* it.

### Governance Angle (Layer 5)

Acquiring the watch should be a deliberate **commitment** in Layer 5, not an impulse buy. You are granting the system a new sensing boundary, which is an authority decision. Identity → Authority → Capability → Commitment → Action applies directly: the commitment to a new hardware boundary is the step between capability and action.

### Crosswalk to Six-Zone

| LIOS Concept | Six-Zone Equivalent |
|---|---|
| Personal Agentic Intermediary | Zone 0 / Constitutional Kernel (local node) |
| LIOS Node + Distributed Intelligence | Cross-Network Interoperability (Zone 3) |
| Layer 5 Agency/Authority | Constitutional Kernel + Right-to-Leave (T1 exit) |
| Layer 3 Memory/Knowledge | Pi-Brain vault (PARA structure) |
| Footer: Human Agency | ETHICS.md — intelligence never requires surrendering agency |
| Footer: Accountability | ACCOUNTABILITY.md |
| Footer: Safety/Privacy/Transparency | Three Invariants |

---

## Design Posture

LIOS is a **reference implementation candidate**, not the spec. The six-zone repo stays normative. LIOS v0.1 must earn compliance with the framework rather than define it. Risk to watch: the architecture optimizing for its own diagram instead of the principles underneath it.

**Next step:** Prototype Layer 1 (intelligence + sensor substrate) before expanding Layers 2–7. Version the poster as LIOS-0.1; freeze six-zone as the compliance target.
