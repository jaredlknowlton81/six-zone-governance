# Edge City / Agent Village Delta
**Baseline:** Locked. Feeds from governance-stack-weekly gather.
**Consumers:** Edge City tracker, Agent Village V1/V2 tracker.

## 2026-12-17

### Agent Village V2 Architecture Crosswalk vs Six-Zone Governance

Source diagram: research.edgecity.live — "How Agent Village fits together." Maps every diagram element to the six-zone spec (SPEC.md, locked Dec 12 2026) and flags gaps.

| Diagram element | Six-zone zone | Fit | Gap |
|---|---|---|---|
| Constitution (voted by residents) | Zone 1 — Constitutional Kernel | Strong. Non-negotiable layer above ODIN, resident-voted. | No Cedar-style forbid rules expressed; constitution is procedural text, not capability-enforced. |
| ODIN (village agent, matches asks/offers) | Zone 2 — Local Sovereignty (village node) | Partial. Village-level coordination authority exists. | ODIN is sole village-level interpreter — no independent witness (T9). Can both match and act with no separation of decide-from-witness. |
| Personal agent sandboxes (one per resident) | Zone 2 — Local Sovereignty | Strong. Isolated authority domains per resident. | Sandbox is isolation, not exit — right-to-leave pattern (separate repo) supplies the T1 structural exit that the diagram only implies. |
| Index negotiation network | Zone 3 — Cross-Network Interoperability | Partial. Agent-to-agent scoped connection. | No explicit scope/expiry/revocation semantics stated; no W3C-VC-style credential check at gateway points. |
| OpenRouter (any model) | Zone 3 extension | Novel. Model-access routing as interoperability surface. | Outside six-zone scope today — no policy for which models may execute consequential actions. |
| APPROVAL.MD (permission checks, interrupt-only) | Zone 5 — Local Governance & Consent | Strong. Non-delegable consent gate; matches Das EP-51 owner-veto pattern. | Checks are file-based config, not cryptographically enforced; resident could edit their own APPROVAL.MD. |
| Hermes (personal memory, skills, village knowledge) | Zone 4 adjacency | Partial. Memory and knowledge live in-agent. | No hash-linked, timestamped movement log of observations → interpretations → decisions → outcomes. Provenance is implicit. |
| Control plane (provisions sandboxes, routes approval taps) | Zone 6 — Feedback/Escalation/Remediation | Weak. Provisioning and routing only. | No T1–T9 trigger registry. No detect-preserve-route-review-remediate-verify-close workflow. No Gavel-style tiered autonomy or circuit-breaker degrade mode. |
| Telegram/web app (resident interface) | Zone 0 — Communication Substrate | Maps to ZONE-0-COMMUNICATION-SUBSTRATE.md. | Human-facing channel; fine as-is. |

### T-trigger coverage in Agent Village V2

- **T1 (Exit obstruction):** Implied by sandbox isolation + right-to-leave pattern. Not named in diagram. Sandbox boundary is a structural exit right but no timeout-on-departure invariant.
- **T2 (Permission persistence):** APPROVAL.MD revocation exists but enforcement mechanism unspecified — file edit vs cryptographic purge.
- **T3 (Clustered exits):** Absent. No departure-event aggregator.
- **T4 (Viability failure):** Absent.
- **T5 (Unresolved reconciliation):** Absent — ODIN matching has no dispute path.
- **T6 (Verified contradiction):** Absent.
- **T7 (Correlated infrastructure failure):** Absent — OpenRouter/Telegram are single points of failure with no common-dependency tracking.
- **T8 (Policy review trigger):** Constitution is voted but no overrun/deadline mechanism.
- **T9 (Witness independence):** Critical gap. ODIN is sole village interpreter. No write-channel-free witness. No credential isolation between decision and observation.

### Constitutional invariant check

> No authority should become the sole surviving interpreter of the legitimacy of its own decisions.

Agent Village V2 fails this at the village layer: ODIN matches, routes, and has no independent witness with read-only capability. The resident-level APPROVAL.MD protects individual consent but does not witness village-level decisions.

### Recommended additions (priority order)

1. **T9 witness for ODIN** — structural: a read-only observer with no execution credentials, fed by the movement log. Cedar forbid-rule sketch from SPEC.md Section 12 is the template.
2. **Movement log (Zone 4)** — hash-linked record of ODIN matches: ask, offer, parties, outcome. S3 Object Lock or DarkMatter-style sealed bundle.
3. **T1–T8 minimal registry on the control plane** — start with T1 (exit timeout) and T2 (permission purge verification); Gavel liveness monitor is the closest off-the-shelf component.
4. **OpenRouter policy layer** — which models may execute consequential resident actions; treat as Zone 3 scope/expiry rule.

### Open questions for Edge City Bhutan (Mar 23–30, 2027)

- Is formal-enforcement-plus-social-escalation on the agenda? (Carried from SPEC.md open question 4.)
- Does the V2 opt-in model (Microsoft/Cosmos/NYU) change the consent architecture — is APPROVAL.MD per-resident or per-institution?

### Sources

- research.edgecity.live diagram (Dec 2026)
- SPEC.md (locked baseline Dec 12 2026, Rev 4)
- right-to-leave repo (T1 structural pattern)
- ZONE-0-COMMUNICATION-SUBSTRATE.md

---

## 2026-12-17 (V2 Results + Zone 8 Overlay)

### Confirmed V2 Scale (public)
- 305 personal agents
- 31,538 agent negotiations
- 2,113 pairs logged a meeting
- 21 apps built by residents
- $11,000 in funding and prizes
- 1 constitution (22 rules, 218 words) created by citizen assembly for Odin
- MoralMod construals integrated for decision provenance

### Zone 8 / T10–T12 Overlay on V2

| Trigger | Observed Signal in V2 | Current Mitigation | Residual Gap |
|---------|-----------------------|--------------------|--------------|
| T10 Purpose-Metric Divergence | Odin optimizes matching + proactive wellbeing actions against a co-created constitution that includes purpose language | Citizen-assembly constitution + MoralMod construals | No continuous divergence monitor; activity volume or connection count could silently become the real objective |
| T11 Succession Opacity | Odin introduced as community coordinator with full context | Assembly process for initial constitution | No enforced succession record or review window for future transfer/replacement of Odin authority |
| T12 Dissent Channel Collapse | Assembly produced constitution via 100 proposals + 3,166 ratings | Open assembly process at birth | Post-constitution dissent channels for ongoing Odin actions not yet structural |

### Highest-priority structural additions (updated ranking)
1. T9-style independent witness for any community coordinator (read-only, no execution credentials).
2. Hash-linked / sealed movement log of high-stakes matches and resource allocations (Zone 4).
3. Explicit T1 exit-timeout + Meaningful-Exit Test applied to mid-village departure costs (housing, agent-state memory, directory identity, infrastructure access).
4. T10 continuous purpose-metric check against the assembly constitution + MoralMod.
5. T11 succession protocol for any future change in Odin (or successor) control.

### Constitutional invariant check (updated)
> No authority should become the sole surviving interpreter of the legitimacy of its own decisions.

Still fails at the village layer for Odin. Resident-level APPROVAL.MD protects individual consent but does not witness village-level decisions. T9 + movement log close the gap.

### Related
- [T10-T12-OPERATIONAL.md](../../T10-T12-OPERATIONAL.md)
- [ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md](../../ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md)
