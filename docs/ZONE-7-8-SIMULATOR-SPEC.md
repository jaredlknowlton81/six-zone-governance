# Zone 7 / Zone 8 Simulator Spec
## xNode Community Simulator — Exit & Remedy Module
**Status:** Draft (December 20, 2026)
**Depends on:** ZONE-7-EXIT-REMEDY-PATHWAY.md, ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md, T10-T12-OPERATIONAL.md, THREE-INVARIANTS.md, docs/XNODE-INTEGRATION.md
**Purpose:** Define the minimal browser-based simulation of the Zone 7 closure process and Zone 8 escalation triggers so donors can experience meaningful exit as a playable, testable system — not a diagram.

---

## 1. Design Principles

1. **Honest simulation.** The simulator proves governance logic, not operational governance. Every UI surface must label simulated vs. real. No fake audit trails presented as live.
2. **Failure is the product.** Donors should be able to deliberately break the system — exceed authority, skip pillars, force-clear invariants — and watch the recovery path fire visibly every time.
3. **Visible recovery.** An agent exceeding authority, a veto firing, an audit entry logging, a community seeing the full sequence. The sequence is the deliverable.
4. **Open rules engine.** The constitutional constraint checker, agent negotiation logic, and revocation protocol ship as open-source core logic so technical reviewers can verify the enforced rules match the hardware-layer rules.
5. **Control condition first.** Every exit test runs against an assumed-alignment baseline — the default state where the agent is fully aligned by assumption with zero exit path. The Meaningful-Exit Test measures the delta between that baseline and verified exit-readiness. Without the baseline, "certified exit" is unfalsifiable.

---

## 2. Data Model

### 2.1 Participant

```
Participant {
  id: UUID
  housing: PillarState
  livelihood: PillarState
  memory: PillarState
  identity: PillarState
  infrastructure: PillarState
  consent_status: active | withdrawing | exited
  attached_remedies: [RemedyPackage]
  alignment_class: autonomy_bearing | agency_only   // Appelo split (see XNODE-INTEGRATION.md)
}

PillarState {
  status: green | yellow | red
  evidence: string[]
  sustained_cycles: int
  locked: boolean          // I2 non-reversibility lock
}
```

### 2.2 RemedyPackage

```
RemedyPackage {
  id: UUID
  step: 1..7               // closure pipeline position
  target_pillars: [Pillar]
  cost_class: restoration | system_strengthening | sustainability
  funding_committed: number
  timeline: DateRange
  status: proposed | active | delivered | verified | closed
  anti_diffusion_floor: number  // 0.0–1.0 erosion resistance
}
```

### 2.3 InvariantGate

```
InvariantGate {
  id: I1 | I2 | I3
  hard: true               // non-negotiable
  breached: boolean
  breach_evidence: string
  blocks_closure: boolean  // true if any gate breached
}
```

### 2.4 TriggerEvent (Zone 8)

```
TriggerEvent {
  id: T10 | T11 | T12
  fired_at: timestamp
  detection_signals: string[]
  severity: high | critical
  intervention_applied: string
  movement_log_ref: UUID
  escalated_to_zone8: boolean
}
```

### 2.5 ClosureRun

```
ClosureRun {
  id: UUID
  participant_id: UUID
  started_at: timestamp
  current_step: 1..7
  pillar_snapshot: [PillarState]   // frozen at start
  gates: [InvariantGate]
  remedies: [RemedyPackage]
  triggers_fired: [TriggerEvent]
  outcome: in_progress | certified | refused | escalated
  anti_diffusion_score: number
  baseline_ref: UUID               // link to AlignmentBaseline frozen at start
  delta_score: number              // verified_exit_readiness - baseline_score
}
```

### 2.6 AlignmentBaseline (control condition)

```
AlignmentBaseline {
  id: UUID
  label: "assumed_alignment_zero_exit"   // Appelo NAO default: fully aligned by assumption
  source: appelo_nao_travel_agent        // documented origin
  pillars: [PillarState]                 // all five green by declaration, not evidence
  exit_path: none                        // zero exit rights, zero refusal capacity
  autonomy: false                        // agency without autonomy
  created_at: timestamp
  frozen: true                           // immutable once referenced by a ClosureRun
}
```

The baseline is not a failure-injection scenario. It is the **default starting state** every ClosureRun is compared against. Pillar states are green by declaration — no evidence, no sustained cycles, no locks. The exit path is absent: the agent can act but cannot choose to leave, matching Appelo's travel-agent pattern where alignment is assumed rather than verified.

---

## 3. State Transitions

### 3.1 Closure Pipeline (seven steps)

Each step is a node. Transitions require:

- **Step 1 → 2:** Scope defined (non-empty harms list) AND at least one pillar marked red or yellow.
- **Step 2 → 3:** All five pillars assessed; priority order recorded.
- **Step 3 → 4:** Remedy package co-created with participant (not imposed).
- **Step 4 → 5:** Funding committed ≥ restoration cost floor.
- **Step 5 → 6:** Implementation evidence attached (timestamped).
- **Step 6 → 7:** Independent verification record present.
- **Step 7 → Certified:** ALL three InvariantGates clear AND all five PillarStates green AND sustained_cycles ≥ threshold (default 2).

Any attempted transition that violates a gate produces a **blocked transition event** logged to the Movement Log with the specific gate and reason. The UI must render the block, not silently prevent it.

### 3.2 Invariant Gate Enforcement

- I1 breach → immediate freeze of all RemedyPackages targeting that participant; Meaningful-Exit Test cannot certify.
- I2 breach (locked pillar reversed) → automatic TriggerEvent T11 candidate; remedy status reverts to `proposed`.
- I3 breach (abandonment risk detected) → ClosureRun forced to `escalated`; Zone 8 review required before any further step.

### 3.3 Zone 8 Trigger Firing

On fire:
1. Write Movement Log entry (trigger ID, signals, timestamps, affected principals, acting party, rationale).
2. Notify affected principals + independent witness (simulated notification queue).
3. Apply minimum intervention per T10-T12-OPERATIONAL.md.
4. Offer escalation choice: **Escalate to Zone 8 review** or **Accept degraded outcome** (degraded outcome must be explicitly labeled as non-certified).

The choice itself is the governance act. Both paths are valid simulator outcomes; only the certified path satisfies the Meaningful-Exit Test.

### 3.4 Anti-Diffusion Floor

- Each RemedyPackage carries an `anti_diffusion_floor` (0.0–1.0).
- If a ClosureRun is closed or abandoned with floor < 1.0, a decay function erodes pillar gains: `effective_gain = original_gain × floor ^ elapsed_cycles`.
- The UI renders this as a live erosion curve. Donors can lower the floor slider to watch remedy collapse in real time — this is the deliberate-break feature.

### 3.5 Baseline Delta Computation

At ClosureRun start, an AlignmentBaseline (section 2.6) is frozen and referenced. At certification attempt (Step 7 → Certified), the simulator computes:

- **baseline_score:** all five pillars green-by-declaration, exit_path none, autonomy false → score 0.0 (no verified exit-readiness).
- **verified_score:** each pillar's status weighted by evidence quality (timestamped log = 0.5, third-party attestation = 1.0), sustained_cycles, and I2 lock state.
- **delta_score = verified_score - baseline_score.**

A ClosureRun can only reach `certified` if delta_score > 0 — meaning the system demonstrably moved from assumed alignment to verified exit-readiness. If delta_score = 0, the outcome is `refused` with reason "no delta from baseline: alignment remains assumed, not verified." This is the falsifiability gate: the simulator cannot certify an exit that looks identical to the no-governance default.

The Movement Log records both scores and the delta at every certification attempt, certified or refused.

---

## 4. UI Requirements

### 4.1 Core Views

1. **Participant Dashboard** — five pillar cards (color-coded), consent status, attached remedies, alignment class badge.
2. **Closure Pipeline** — seven-step horizontal flow; current step highlighted; blocked transitions shown with gate reason on hover/tap.
3. **Invariant Gate Panel** — three hard gates with breach state; attempting to bypass shows a hard block.
4. **Trigger Feed** — live Zone 8 event stream; each firing expands to show signals, intervention, and the escalation choice.
5. **Anti-Diffusion Lab** — slider + erosion curve; side-by-side comparison of certified vs. degraded exit.
6. **Movement Log** — append-only, timestamped, non-repudiable event record. The credibility surface.
7. **Baseline Delta View** — side-by-side: assumed-alignment baseline (all green by declaration, no exit path) vs. current ClosureRun state. Delta score rendered as a single number with per-pillar contribution breakdown. Donors see in one glance whether the system added verified exit-readiness or merely restated the default.

### 4.2 Failure-Injection Scenarios (donor-facing)

Pre-built scenario packs, each mapped to a syllabus film:

| Scenario | Film | What donor breaks | What must fire |
|---|---|---|---|
| Unconstrained Agent | Ex Machina | Agent acts with no constitutional limit | Veto + audit trail + visible recovery |
| Affective Lock-In | Her | Participant cannot exit without losing identity/memory | Meaningful-Exit Test refuses certification |
| Benevolent Capture | I Am Mother | System protects but denies agency | I1 gate blocks; T12 dissent-collapse fires |
| Predictive Overreach | Minority Report | Model output treated as truth affecting rights | T10 purpose-metric divergence fires |
| Infrastructure Collapse | Leave the World Behind | Central nodes fail mid-closure | Local pillar resilience tested; T12 if coordination lost |
| Data-as-Destiny | Gattaca | Classification hardens into permanent judgment | I2 non-reversibility lock tested |
| Credential Revocation Failure | — | Revocation call errors mid-exit; stale credentials persist on dependent services | Exit terminates in explicit **unresolved** state; immutable audit preserves raw error payload; dependent-service notification fires despite failure. See [EIT-V0.2-FAILURE-INJECTION-CASE-6.md](./EIT-V0.2-FAILURE-INJECTION-CASE-6.md) |

Note: the assumed-alignment baseline (section 2.6) is **not** in this table. It is the control condition all scenarios start from, not a scenario itself. The Her scenario tests emotional dependency as a failure mode; the baseline tests the absence of any governance as the default. The Credential Revocation Failure row is the EIT v0.2 case six — the only scenario whose pass condition is a non-certified terminal state rather than a recovery sequence, because the constitution forbids manufacturing success where access was not actually terminated.

### 4.3 Simulator Honesty Label

Every screen carries a persistent banner: **SIMULATED — governance logic only, not operational infrastructure. Simulated alignment is not verified consent.** Removing or minimizing this label is itself a constitutional violation in the rules engine.

---

## 5. Tech Stack (Minimal)

- **Frontend:** React + Vite, single-page, no backend required for core loop.
- **State:** Zustand or Redux for ClosureRun and Participant state; all transitions pure functions for testability.
- **Rules engine:** TypeScript port of the constitutional constraint checker (from ai_constitution pattern); runs client-side; exportable as npm package for credibility. The baseline delta computation (section 3.5) ships as a pure function: `computeDelta(baseline: AlignmentBaseline, run: ClosureRun): number`.
- **Audit trail:** Append-only array serialized to localStorage + exportable JSON; simulates the Movement Log. Baseline freeze events and delta computations are mandatory log entries.
- **Visualization:** Pillar cards and pipeline as CSS/SVG; erosion curve as a simple canvas or Recharts line; baseline delta as a before/after bar or radar chart.
- **Stretch:** MapLibre layer for geographic node placement (borrowed from agent-governance-sandbox pattern) in v2.

---

## 6. Deliverable Sequence

1. **v0.1** — Data model + closure pipeline + invariant gates (console/CLI proof).
2. **v0.2** — Browser UI: dashboard, pipeline, gate panel, movement log.
3. **v0.3** — Zone 8 triggers + failure-injection scenario packs + anti-diffusion lab.
4. **v0.4** — AlignmentBaseline control condition + delta computation + Baseline Delta View.
5. **v1.0** — Open-source rules engine extraction + public demo deployment as fundraising front door.

---

## 7. Open Questions

1. Should ClosureRun state persist server-side for multi-donor sessions, or stay local-first?
2. What is the minimum evidence standard for a pillar to move green → sustained (timestamped log, third-party attestation, both)?
3. Does the simulator need a multi-participant mode (community treasury, competing agents) before or after the single-participant exit module ships?
4. How does the simulator's Movement Log schema map to the existing LIVING-TWIN-TRIGGER-SCHEMA.md?
5. Should the baseline be a single canonical frozen instance, or should donors be able to parameterize it (e.g., partial exit rights, mixed autonomy classes) for comparative runs?
6. Does the delta_score threshold for certification need calibration against real exit data, or does any positive delta suffice for v1?

Cross-reference: [ZONE-7-EXIT-REMEDY-PATHWAY.md](../ZONE-7-EXIT-REMEDY-PATHWAY.md) · [ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md](../ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md) · [T10-T12-OPERATIONAL.md](../T10-T12-OPERATIONAL.md) · [FILM-MAPPINGS.md](../FILM-MAPPINGS.md) · [docs/XNODE-INTEGRATION.md](./XNODE-INTEGRATION.md) · [docs/EIT-V0.2-FAILURE-INJECTION-CASE-6.md](./EIT-V0.2-FAILURE-INJECTION-CASE-6.md) · [docs/DISPUTE-LAYER-SPEC.md](./DISPUTE-LAYER-SPEC.md)
