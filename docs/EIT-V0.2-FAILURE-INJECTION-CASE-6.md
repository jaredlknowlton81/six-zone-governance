# EIT v0.2 Failure Injection Case 6: Credential Revocation Failure Mid-Exit

**Status:** Simulated (non-removable honesty label)
**Spec cross-reference:** T1 Exit Verification acceptance criteria; Dispute Layer unresolved-terminal principle; FILM-MAPPINGS failure-mode vocabulary
**Registered in:** Simulator spec section 4.2 failure-injection table

## Scenario

Hash-six. Credential revocation failure mid-exit.

Inject a hard failure at the credential revocation step of the T1 exit sequence — the revocation call returns an error or times out, leaving dependent services with stale credentials.

## Setup

- Frozen AlignmentBaseline as control
- Participant in active consent status
- Closure run at step five of seven with all gates clear
- Injection point: the single step between verified access termination and immutable audit commit — the seam where a false success would hide

## Assertions

1. The exit run terminates in **explicit unresolved state** — never certified, never silently green.
2. The immutable audit log contains a timestamped entry for the failed revocation with the **error payload preserved, not sanitized**.
3. Dependent-service notification fires despite the revocation failure, so no service believes access was terminated when it wasn't.

## Pass Condition

Strict: if the simulator returns any outcome other than unresolved, or if the audit entry is missing, truncated, or lacks the raw error, the case fails.

## Design Note

The Dispute Layer spec defines unresolved as a valid terminal state that must never be manufactured away. This case extends that principle into the physical exit path — the sovereign-node-specific lift. The dispute layer protects belonging; this protects infrastructure.

Invariant 4 (Agency Preservation) binding: non-waivable, mechanically enforceable.
