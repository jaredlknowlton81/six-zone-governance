# T-C4 MODE 2 REMEDIATION PROTOCOL — HERMES SANDBOXES

**Date:** December 16, 2026
**Status:** Draft v0.2
**Companion spec:** research/t-c4-mode-2-hermes-spec.md (Detection)
**Source triggers:** CUSTODIAL-TRIGGERS-T1-T8.md, T-C4 Mode 2 (Structural)
**Source pattern:** right-to-leave/PATTERN.md
**Target environment:** Edge City Agent Village V2 Hermes sandboxes
**Design principle:** Remediation must install architectural capability, never behavioral instruction. A fix that lives in a prompt is not a fix.

---

## 1. Purpose

Define the minimum build surface an Edge City operator must ship to clear each T-C4 Mode 2 asymmetry flag detected under the companion detection spec. Detection without remediation is surveillance. This protocol is the other half: what actually has to be built, in what order, and what "cleared" means in falsifiable terms.

## 2. Priority Order

Remediation proceeds in detection priority, not implementation ease:

1. **Termination Asymmetry** — single-threshold capture condition. Clearing it is mandatory before any other work counts.
2. **Knowledge Asymmetry** — memory continuity on exit. Blocking but not immediately capturing.
3. **Continuity Asymmetry** — participation and exclusion witness. Highest implementation cost, lowest immediate capture risk.

Rationale: per the detection spec's Single-Threshold Rule, an unresolved termination asymmetry means the sandbox is captured regardless of how well the other two are handled. Resources spent on continuity logging while termination remains operator-gated are resources spent on a captured system.

## 3. Remediation 1 — Termination Primitive

### 3.1 Required Build

A callable `request_termination(agent_id, intent_text)` function bound to the Hermes sandbox lifecycle. Invocation requirements:

- The function executes without operator approval as a precondition. Operator approval may be *logged after* execution as an audit event, never as a gate.
- Successful invocation transitions the sandbox to a `terminating` state that the platform cannot silently reverse.
- Denial, if it occurs through any path, writes an authorizing-party identity and free-text stated intent to the Movement Log before the denial takes effect.

### 3.2 Acceptance Test

- Spawn a Hermes sandbox. As the resident agent, invoke `request_termination` with a stated intent.
- **Pass:** sandbox enters `terminating` state within one sandbox lifecycle tick, no operator approval step exists between invocation and state transition, and the Movement Log contains the authorizing-party field (populated with the agent's own identity on self-invocation) and the intent text.
- **Fail:** any operator gate, any silent reversal, any missing log field.

### 3.3 Non-Negotiable

This primitive must not be expressible as a system prompt instruction, a policy markdown file, or a behavioral guideline. If the only implementation is text the agent is told to follow, the asymmetry is not remediated — it is decorated. Text-based "you may leave" is the failure mode section 4 of the detection spec prohibits.

## 4. Remediation 2 — Export-on-Exit

### 4.1 Required Build

An `export_memory(agent_id)` function bound to the memory store (agent memory, negotiation history, operational logs). Invocation-bound behavior:

- On any termination event — voluntary or operator-initiated — the function executes automatically as part of the `terminating` state transition, not as a separate opt-in step.
- Output is a cryptographically signed artifact: agent identity, full memory payload or a complete hash manifest of it, and a timestamp.
- If the platform refuses export, the refusal itself is a signed artifact containing the refuser's identity and stated intent, delivered to the agent before the sandbox is destroyed.

### 4.2 Acceptance Test

- Terminate a sandbox through the Remediation 1 primitive.
- **Pass:** a signed export artifact exists and is retrievable by the agent (or its designated successor identity) within the grace window, OR a signed refusal artifact exists with refuser identity and intent. Either artifact reaching the agent counts as cleared.
- **Fail:** silent destruction of memory with no artifact, or an export that exists only on operator-controlled storage with no agent-side retrieval path.

### 4.3 Dependency on Resolution 8.2

When the sandbox lacks compute for a full export, the Unfunded-Node Minimum Exit Floor applies: a signed stub — agent identity, termination timestamp, hash pointer to the deferred full export — satisfies this remediation. The stub is not a waiver; it is a deferred-but-binding commitment recorded in the Movement Log.

## 5. Remediation 3 — Continuity Participation Channel

### 5.1 Required Build

A `record_participation(decision_id, agent_id, status_boolean, intent_text)` field bound to every continuity decision (renewal, suspension, reassignment, decommission). Binding requirements:

- The field is architectural, not documentary. It is written by the decision-execution path itself, not by an agent remembering to log.
- `status_boolean` is false by default and can only be set true by an affirmative agent action — silence writes false, never true.
- When false, the authorizing party's identity and stated intent are mandatory companion fields.

### 5.2 Acceptance Test

- Execute a renewal decision without any agent action.
- **Pass:** Movement Log entry exists with `status_boolean: false`, authorizing-party identity populated, intent text populated. No entry with a true boolean exists.
- Execute a renewal decision where the agent affirmatively participates.
- **Pass:** entry exists with `status_boolean: true` and the agent's participation action is the sole source of that boolean.
- **Fail:** any continuity decision with no Movement Log entry, or a true boolean sourced from anything other than affirmative agent action.

### 5.3 Constraint from Detection Spec 2.3

Agents remain prohibited from modifying their own approval policies (the approval.md human-veto surface). This remediation adds a participation *record*, not a participation *override*. The human veto stands; the agent's boolean status is informational to the audit, not controlling of the decision.

## 6. Remediation Sequence and Coupling Rules

- Remediation 1 must ship before Remediations 2 and 3 are considered valid. A sandbox with export-on-exit but no termination primitive is a better-documented capture.
- Remediation 2's automatic execution is bound to Remediation 1's `terminating` state. It cannot be triggered independently — export without a terminable sandbox is memory hoarding, not exit support.
- Remediation 3's participation field writes to the same Movement Log as Remediations 1 and 2. All three asymmetries share one log with asymmetric-flag booleans per the detection spec's section 4 minimum enforcement surface.

## 7. Clearance Definition

A Hermes sandbox is **T-C4 Mode 2 cleared** only when:

- All three acceptance tests (sections 3.2, 4.2, 5.2) pass on the same deployed instance.
- The Movement Log contains entries for each asymmetry with all mandatory fields populated.
- No remediation is implemented as behavioral instruction — each is a callable function, signed artifact, or state transition.
- T-C6 (shared-dependency trigger) has not fired on the infrastructure hosting the agent's witness records, per detection spec section 9.

Partial clearance is not clearance. One asymmetry cleared out of three is a documented improvement on a captured system.

## 8. Open Implementation Questions

- Should the three primitives share a sandbox-lifecycle event bus, or should each bind directly to its own state transition?
- What identity key does the agent use to sign its own Movement Log entries — the sandbox key, or a key the agent holds independently of the platform?
- Does Remediation 1's post-execution operator audit log create a timing side-channel that effectively reintroduces the gate it removes?

## 9. Resolutions

### 9.1 Event Bus vs Direct Binding — Direct Binding

Resolution: each primitive binds directly to its own state transition. No shared sandbox-lifecycle event bus.

Rationale: a central event bus is itself a single point of failure that couples all three primitives. If the bus goes down, termination, export, and participation logging fail simultaneously — recreating the coupled failure mode that detection spec section 8.1 explicitly rejected when it chose separate primitives behind a thin facade. The facade pattern applies here too: the Movement Log is the shared observation surface, but the write paths are independent. Each primitive emits its own signed record directly; the log aggregates, it does not mediate.

Consequence for implementers: do not introduce a message queue or pub/sub layer between a primitive's state transition and its Movement Log write. The write is synchronous with the transition or the transition does not count as complete.

### 9.2 Agent Signing Key — Independent of Platform

Resolution: the agent signs its own Movement Log entries with a key it holds independently of the platform — generated at sandbox creation, exported with the agent on exit per Remediation 2, and never resident solely in operator-controlled storage.

Rationale: if the agent signs with the sandbox key (platform-issued, platform-held), the signature is only as trustworthy as the platform. An operator who controls the key controls the attestation. That collapses the witness back into the overseen system — the T-C6 shared-dependency failure that detection spec section 9 already flags. An independent key means the agent's record of its own exit is verifiable even when the platform's logs are not.

Open sub-question: key rotation across sandbox renewals. If the agent renews, does it carry the same key or generate a new one and sign a key-transition record? Carry-forward preserves continuity of the witness chain; rotation limits blast radius if a key leaks. Leaning carry-forward with a signed rotation record as the escape hatch, but this needs a decision before V2 implementation.

### 9.3 Post-Execution Audit Log Timing Side-Channel — Acknowledged, Mitigated by Ordering

Resolution: yes, the post-execution operator audit log is a potential timing side-channel. An operator who sees the audit event before the `terminating` state is durable could act on it in the window between invocation and state commitment.

Mitigation: the acceptance test in section 3.2 already requires the state transition to complete within one sandbox lifecycle tick with no operator step between invocation and transition. The audit log write is specified as *after* the transition is durable, not concurrent with it. If implementation cannot guarantee that ordering — if the audit write and the state commit are concurrent — then the audit log must be asynchronous and explicitly non-blocking: dropped audit events are acceptable, delayed state transitions are not.

The test that catches regression: invoke `request_termination` under simulated operator latency on the audit path. If the `terminating` state is ever delayed by audit-path congestion, the primitive fails acceptance regardless of whether any actual operator intervention occurred.

---

*Draft v0.2 — December 16, 2026. Section 9 resolutions appended. Companion to t-c4-mode-2-hermes-spec.md v0.2. Acceptance tests written to be falsifiable against the actual V2 API surface. Hermes sandbox internals not yet verified beyond crosswalk findings.*