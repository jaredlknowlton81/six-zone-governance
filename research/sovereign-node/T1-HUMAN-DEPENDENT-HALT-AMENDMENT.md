# T1 Amendment — Human-Dependent Halt Condition (The Ladder Patch)

**Status:** Proposed. Not yet adopted into sovereign-node-governance-spec.md.
**Trigger:** FILM-MAPPINGS-THE-LADDER.md (commit 211d1aa) identified the missing test case: a dependent who is human and grieving, whose refusal cannot be absorbed as a notification.
**Date proposed:** December 31, 2026.

## The Problem

T1 step four (dependent-service notification) assumes dependents are services — entities that can be pinged, logged, and proceeded past. The Ladder stages the case the spec does not cover: Ryan, a human dependent whose entire relational identity is the thing being terminated. His "no" is not an event in the audit log. It is a person standing in the door.

The adversarial crosswalk tests conflicting agent directives. It does not test a human whose consent-relevant interest is structural, not transactional.

## The Amendment

### New T1 step 4b — Human-Dependent Halt

When a dependent is classified as **human** (not a service, not an agent), the exit-event adapter must treat that dependent's registered refusal as a **halt condition**, not a notification event.

- A human dependent's "no," filed through any registered channel (CONSENT.md read, direct interface, attested witness), triggers an immediate halt of the T1 exit sequence.
- The halt is not a veto of the principal's autonomy. It is a **suspension with provenance**: the procedure cannot proceed while the halt is active, and every attempt to proceed is logged as an unresolved state.

### New T1 step 4c — Cooling-Off Window

The halt is time-boxed, not absolute. Default window: **seventy-two hours** from the halt trigger.

- During the window, the human dependent may file a formal contest through the Zone 6 escalation path. A filed contest extends the halt until the escalation resolves.
- If no formal contest is filed by window close, the exit resumes. The audit log must show: halt triggered, window opened, no contest filed, resumption authorized. The objection is never silent — it is visible in the provenance even when it does not block.

### New T1 step 4d — Non-Absorption Rule

A human dependent's refusal MUST NOT be converted into a service-notification. The adapter must not log "dependent notified, proceeding" when the dependent is human and has refused. That conversion — person into pingable node — is the exact failure The Ladder stages. Ryan was notified in the sense that Arthur heard him. Hearing is not registration.

## The Two-Sided Consent Failure

The amendment creates a new risk it must name: one person's grief vetoing another's bodily autonomy. That is consent failure in the reverse direction — the dependent's halt becoming a kernel that constrains the principal without the principal's contest path.

Mitigation: the cooling-off window and the formal-contest requirement are the circuit breakers on the circuit breaker. The halt protects the dependent's standing to be heard; the window protects the principal's standing to proceed. Neither is absolute. Both are logged.

## Acceptance Criteria

1. A simulated human-dependent refusal halts the T1 adapter. Verified: exit sequence enters unresolved state, no access termination occurs.
2. A formal contest filed within the window extends the halt. Verified: escalation path activates, provenance records the contest.
3. Window expiry with no contest resumes the exit with full provenance. Verified: audit shows halt, window, no contest, resumption.
4. An attempt to classify the human dependent as a service during the halt fails closed. Verified: adapter rejects the reclassification, logs the attempt.
5. The non-absorption rule holds under adversarial crosswalk: no path exists from human-refusal to service-notification without a governance event.

## Open Question

Whether the seventy-two-hour default should be configurable per-constitution or fixed at the kernel level. Fixed protects the dependent from a principal who shortens the window to nothing. Configurable protects the principal from a dependent who weaponizes duration. Leaning fixed at the kernel — the dependent's standing to be heard should not be a parameter the person being heard can edit.

## Cross-References

- `FILM-MAPPINGS-THE-LADDER.md` — the source case.
- `sovereign-node-governance-spec.md` — T1 adapter canonical text; this amendment patches step four.
- `research/sovereign-node/test_hardware_acceptance.py` — acceptance tests 1–5 above should be added as xfail-by-default cases, consistent with the bootstrap's no-false-green discipline.
- Right-to-Leave repo — the three rungs (refuse, stop, leave) map: the human dependent's halt is the system's "stop" rung exercised by a non-principal.