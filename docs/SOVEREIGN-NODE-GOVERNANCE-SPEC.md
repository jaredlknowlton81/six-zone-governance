# Sovereign Node Governance Spec — v0.1
## Draft — December 21, 2026
## Amended — December 24, 2026

**Source:** Homestead Sovereign Compute Node proposal (Dec 21, 2026) mapped onto the locked Six-Zone Native Dialogue & Governance Architecture (SPEC.md, Locked Baseline Dec 12, 2026, Revision 5).
**Status:** Draft. Zone definitions pulled from canonical SPEC.md. Homestead placeholder zones (Z1–Z6 physical layers) retained as infrastructure substrate, not governance authority.
**Companion repos:** right-to-leave (public), pi-brain (private, T1 exit event schema).
**First build task:** sovereign-node-t1-exit-adapter-spec.md (drafted Dec 24, 2026) — T1 exit-event adapter specification, completing seam 5.

---

## 1. The Core Correction

The homestead proposal defined six placeholder zones by physical function:

| Placeholder | Function |
|-------------|----------|
| Z1 | Physical infrastructure |
| Z2 | Energy and resource management |
| Z3 | Compute and workloads |
| Z4 | Data and privacy |
| Z5 | Human participation and consent |
| Z6 | Governance, audit, and dispute resolution |

These describe **where things sit**, not **who holds authority**. The canonical six zones describe governance functions that cut across every physical layer. The homestead node does not replace the canonical model with physical zones — it overlays canonical governance onto physical substrate.

**Rule:** Physical layers are infrastructure. Canonical zones are authority. A solar array is not Zone 1; it is infrastructure that Zone 1's constitutional guarantees protect and Zone 2's local sovereignty governs.

---

## 2. Canonical Zone Map Applied to the Homestead

### Zone 1 — Constitutional Kernel

Non-negotiable guarantees. Protect autonomy and technical effectiveness. Prevent unauthorized overrides of foundational rights. Implemented via Cedar-style forbid rules that no permit can override.

**Homestead application:**
- The right-to-leave is a constitutional guarantee, not a policy setting. No energy state, no workload priority, no operator override can suspend exit rights. This is the Unfunded-Node Exit Protocol from the right-to-leave repo applied to hardware: a node that loses solar or battery retains its exit path.
- The governance controller must not depend on the GPU it governs. This is the constitutional separation of interpretation from action — the kernel can rule but cannot execute. The independent low-power controller with hardware-level emergency shutdown is the physical expression of this invariant.
- Cedar forbid rules for the homestead: no workload may execute without an authorized compute-zone permit; no permit may override the energy-preservation floor; no credential may persist after revocation.

### Zone 2 — Local Sovereignty

Community decision-making authority and infrastructure. Permission-committed bridges (L1–L4) between local nodes. Explicitly authorized handoffs only.

**Homestead application:**
- The homestead operator holds local sovereignty over the node. External parties (Foresight xNode network, collaborators) interact through explicitly authorized bridges only.
- Microsoft Entra-style agent identities map to: one identity per autonomous agent (irrigation controller, inference scheduler, monitoring daemon), with 60-day inactivity auto-disable. An agent that goes silent loses its credentials.
- Load-shedding policy (abundant → limited → low → critical) is a local sovereignty decision. The energy management layer executes it; it does not originate it.

### Zone 3 — Cross-Network Interoperability

Explicit scope, expiry, revocation of permissions. Prevent silent authority transfer.

**Homestead application:**
- W3C Verifiable Credentials checked at two gateway points: before a workload starts, and before every tool call that crosses a zone boundary (e.g., writing to shared storage, accessing another participant's dataset).
- The credential-to-Cedar attribute translation bridge (SPEC.md seam 1) is required: Cedar does not natively evaluate VC presentations.
- Scope and expiry are mandatory on every inter-node permission. A collaborator's access to the replication layer expires by default unless renewed.

### Zone 4 — Movement Log & Evidence Provenance

Timestamped, hash-linked record of every observation, interpretation, decision, outcome, closure.

**Homestead application:**
- This is the research dataset. Every watt-hour, every workload start/stop, every governance decision, every T10–T12 firing is a movement-log entry.
- S3 Object Lock in compliance mode or DarkMatter sealed proof bundles, stored independently of the compute node. The log must survive the node it describes.
- SPEC.md seam 5 (T1 exit-transfer event → Zone 4 log) applies directly: the meaningful-exit test's four verifiable fields (`memory_portable`, `memory_provenance_intact`, `identity_portable`, `infrastructure_intact`) and derived `meaningful_exit_pass` must be emitted as hash-linked entries, not self-reported. The adapter specification for this seam is now drafted — see sovereign-node-t1-exit-adapter-spec.md.

### Zone 5 — Local Governance & Consent

Every inter-zone handoff requires consent. Material protocol changes require explicit authorization from consenting parties.

**Homestead application:**
- Das EP-51 non-delegable owner veto: the homestead operator's consent cannot be delegated for material changes (firmware updates to the governance controller, changes to energy policy, addition of new participants).
- AgentCore separation-of-duties: the agent that authors a workload configuration is not the agent that approves it.
- The right-to-leave's consent rung: participation is voluntary at every step, not just at onboarding.

### Zone 6 — Feedback, Escalation & Remediation

Detect-timestamp-preserve-route-review-remediate-verify-close workflow. T1–T9 trigger registry.

**Homestead application:**
- Gavel tiered autonomy 0–3 + liveness monitor for runtime escalation.
- Agentic Circuit Breaker for the degrade path: autonomy drops before hard failure (maps to energy states 2–3).
- T1–T9 registry carries over unchanged. T9 (witness independence) is the highest-stakes trigger for a homestead node: if the only person who understands why the energy policy exists stops participating, the system retains procedural memory but loses interpretive memory.

---

## 3. Right-to-Leave: Technical Mapping

From the right-to-leave repo, three rungs transfer directly:

| Rung | Homestead implementation |
|------|-------------------------|
| Refuse | Policy engine rejects unauthorized workloads before execution |
| Stop | Credential revocation is immediate; Entra-style 60-day auto-disable for silent agents |
| Leave | Unfunded-Node Exit Protocol: exit rights survive loss of solar, battery, or network |

Hardening rules that apply:
- **No steering-in-costume:** A governance prompt that frames exit as disloyalty is a Zone 1 violation.
- **Meaningful-Exit Test:** All five holdings evaluated against the T1 schema's four independently verifiable fields. `meaningful_exit_pass` computed, not asserted.
- **No silent override:** No administrator credential path can block an exit event from reaching the Zone 4 log.

---

## 4. T10–T12 Erosion Triggers on Energy States

The homestead's four operating states are the observable surface. T10–T12 fire as graduated alarms over that surface:

| Trigger | Energy-state condition | Response |
|---------|----------------------|----------|
| T10 | GPU optimizes for throughput while homestead purpose is resilience (purpose-metric divergence in abundant or limited solar) | Record and notify; log to Zone 4 |
| T11 | Discretionary compute not suspended in low-battery state (succession opacity: energy policy bypassed without review) | Suspend affected permissions; require independent review |
| T12 | Critical reserve breached without graceful shutdown (dissent channel collapse: safety floor overridden) | Halt affected operations; initiate recovery and governance review |

These are operational mappings proposed for this spec. The original T10–T12 definitions in the Zone 7/8 baseline declaration govern; these are homestead-specific instances, labeled as such.

---

## 5. Experiments A–D as Maturity Gate

From the canonical reference: a capability is mature when demonstrated and validated, not when documented. The four experiments are the demonstration layer:

| Experiment | Demonstrates | Canonical zone proven |
|------------|-------------|----------------------|
| A — Energy sovereignty | Node follows energy policy without cloud | Zone 2 (local sovereignty executes) |
| B — Compute sovereignty | Authorized inference survives internet loss | Zone 1 (constitutional guarantee holds offline) |
| C — Governance enforcement | Unauthorized workload blocked; revocation completes; T10–T12 respond | Zones 3, 5, 6 (permissions, consent, escalation) |
| D — Integrated resilience | All three coherent under simultaneous stress | Full stack; Zone 4 provenance intact throughout |

**Rule:** No zone is declared operational until its experiment passes. Documentation of the zone is not evidence of the zone.

---

## 6. Open Items Carried from SPEC.md

1. Seam 1 (Cedar ↔ W3C VC bridge) — required for Zone 3. Weekend prototype.
2. Seam 5 (T1 exit-event → Zone 4 log) — **adapter specification drafted Dec 24, 2026** (sovereign-node-t1-exit-adapter-spec.md). Implementation of the seven-step loop with physical-substrate extensions remains the build task.
3. T9 structural isolation (no-write witness, no-execution kernel) — the independent controller design satisfies this if the emergency shutdown path is hardware-level, not software-mediated.
4. Who operates the independent witness for Zone 4 provenance in a non-DarkMatter deployment? Open for homestead context.

---

## 7. Next Step

The T1 exit-event adapter specification is drafted (sovereign-node-t1-exit-adapter-spec.md, Dec 24, 2026). Next: implement the seven-step loop against the frozen t1-exit-verification-spec.md revision 2, beginning with the initiate and stamp-provenance steps, then credential revocation across all six boundary categories. Seam 1 (Cedar ↔ VC bridge) remains the parallel weekend prototype.

---

*End of v0.1 (amended Dec 24, 2026). Zone definitions sourced from SPEC.md Locked Baseline Dec 12, 2026. Homestead placeholders demoted to infrastructure substrate per Section 1. T1 adapter spec referenced as completed first build task.*