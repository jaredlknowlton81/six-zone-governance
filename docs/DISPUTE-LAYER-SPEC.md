# Dispute Layer Spec — v0.1

## Purpose

Give conflict a container that cannot cascade into authorization changes. The dispute layer sits between the coordination layer (governance, labor, resource allocation) and the belonging layer (relationships, rituals, identity, shared culture).

## Core Rule

A dispute process has **zero power** to revoke, suspend, or modify any entitlement. It can recommend, mediate, and document. Nothing else.

## Structure

Three phases with hard time limits:

### Phase 1 — Intake

- Any member files a grievance in writing.
- The system timestamps it and assigns a neutral facilitator.
- The facilitator is not a party to the dispute and holds no governance credentials in the affected domain.

### Phase 2 — Hearing

- Both parties present.
- The facilitator documents positions and any proposed remedies.
- Maximum fourteen days.

### Phase 3 — Resolution

Three outcomes only:

1. Agreement reached
2. No agreement reached
3. Escalated to an external mediator

No fourth option of imposed outcome.

## Failure State

If the fourteen-day window closes without resolution, the system errors toward **unresolved**. Unresolved is a valid terminal state. The system must never manufacture a resolution to clear its own queue.

An unresolved dispute:

- Preserves all entitlements for both parties
- Does not appear in any credential or authorization record

## Acceptance Criteria

1. A losing party retains every entitlement.
2. A facilitator cannot be removed by either party without cause documented in the audit log.
3. No dispute record can be used as input to an exit-scope decision.
4. The dispute process itself is subject to the Exit Isolation Test.

## Design Rationale

A coercive system routes belonging-layer conflict into the coordination layer, where it can become a governance crisis. The dispute layer gives conflict a home that cannot cascade. Losing an argument must never cost water, power, or housing.

## Related Documents

- `SOVEREIGN-NODE-GOVERNANCE-SPEC.md` — T1 exit-event adapter
- `TRANSITION-EVENT-AND-EIT-V2-TEST-VECTORS.md` — EIT coverage for dispute isolation
