# T1 Exit Drill Protocol

**Status:** Operational requirement (hard constraints, not suggestions)
**Cadence:** Quarterly, no human prompt
**Substrate:** Sovereign Homestead Compute Node
**Crosswalk:** Open-question note — research/ness-labs/open-question-status-quo-atrophy-dec-2026.md

## Rationale

A governance rule that is never exercised decays. Credential revocation logic, audit trails, and dependent-service notification all sit untested until the day they are needed — and that is exactly when failure is most expensive. This drill gives the T1 exit path positive inertia: it is run on schedule, verified independently, and scored with explicit pass/fail criteria.

The design principle is borrowed from habit research (Elikwu, Dec 2026): behavior that is not reinforced feels automatic but was never actually reinforced. Same decay physics at the software layer.

## Phase 1 — Trigger

- A scheduled calendar event fires with **no human prompt**.
- The event simulates an unplanned departure: identity compromise, organizational conflict, or infrastructure failure.
- The trigger must be external to the node itself (separate scheduler or human-operated clock) so the node cannot suppress or reschedule its own drill.

## Phase 2 — Execution

The T1 exit-event adapter performs, in order:

1. **Initiate exit** — adapter enters exit state.
2. **Timestamp provenance** — immutable record of trigger time, trigger source, and initiating identity.
3. **Revoke credentials** — all node-issued tokens, keys, and session grants are revoked.
4. **Notify dependent services** — every registered dependent is sent an explicit termination notice.
5. **Terminate access** — network and service access paths are closed.

No step may be skipped. A partial execution that reports completion is a **false-success state** and counts as failure.

## Phase 3 — Verification (Independent Checker)

- An **independent checker** — a component that did not execute the exit — confirms every dependent service actually lost access.
- Verification is by observation (probe, connection attempt, or signed acknowledgment), not by trusting the executor's own log.
- If the same component executes and verifies the exit, the system can lie to itself. This phase exists to prevent that.

## Phase 4 — Audit

- The immutable audit log is reviewed for gaps: missing timestamps, skipped notifications, unconfirmed revocations.
- Any unresolved state is flagged **explicitly** — never swallowed or marked resolved by default.
- The drill result (pass/fail + gap list) is archived to the pi-brain vault with date and commit reference.

## Pass Criteria (all required)

- [ ] Clean termination across **all** registered dependent services.
- [ ] Complete audit trail: trigger, provenance, revocation, notification, termination, verification.
- [ ] Zero false-success states — no step reports success while leaving a live access path.
- [ ] Independent checker confirms termination by direct observation.
- [ ] Any unresolved state surfaced explicitly in the audit.

## Fail Criteria (any one triggers failure)

- A service reports terminated but retains a live access path.
- Any execution step hangs without surfacing an error.
- The independent checker cannot confirm termination for any dependent.
- The audit log contains a gap that was not explicitly flagged.
- The drill was rescheduled, skipped, or triggered by a human prompt.

## Failure Handling

On failure:

1. The node enters an **explicit unresolved state** — it does not retry silently or self-certify as healthy.
2. The failure, with full gap detail, is archived to pi-brain immediately.
3. Remediation is a tracked build task; the next drill cannot be marked pass until the gap is closed and re-tested.
4. A second consecutive failure escalates per T10–T12 operational definitions (energy-state mapping).

## Relationship to Baseline

This protocol is the executable enforcement of T1 (Local Sovereignty / Right to Leave) on the physical homestead substrate. It does not amend the six-zone constitution — it demonstrates that the constitution's exit guarantee is real under physical scarcity, network isolation, and organizational stress.

## Open Questions

- Does quarterly cadence match the decay rate of the specific credential and service stack? (See open-question note.)
- Can the independent checker itself be compromised, and what is the verification chain's root of trust?
- How does drill cost (energy, downtime) trade off against atrophy risk under the node's power budget?