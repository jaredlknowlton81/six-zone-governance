# Transition Event Type & EIT v0.2 Test Vectors

## Transition Event Type

Parallel to `EXIT_ DECLARED`. Schema:

```json
{
  "event": "TRANSITION_ DECLARED",
  "subject": "member_id",
  "timestamp": "ISO-8601",
  "from_role": "current_role",
  "to_role": "new_role",
  "domains_affected": ["domain_1"],
  "domains_preserved": ["domain_2"],
  "credential_actions": {
    "revoke": ["scoped_credential"],
    "retain": ["preserved_credential"]
  },
  "dependent_services": "notify_only",
  "provenance": "signed_event_record"
}
```

### Semantic Difference from Exit

The output is a **diff**, not a termination. It answers three questions:

1. What was this person responsible for?
2. What are they taking on?
3. What stays untouched?

### Invariants

1. A transition cannot create new obligations without explicit acceptance — same consent rule as initial commitment.
2. A transition cannot be used to bypass the Exit Isolation Test. If the from-role and to-role differ in domain coverage, the delta gets checked for collateral effects before the event commits.

### Acceptance Criteria

1. A member can move from food producer to governance observer and retain water and power entitlements automatically.
2. The transition record is portable and survives any later exit.
3. Re-entry from a suspended or transitioned state restores eligible participation without requiring repudiation of prior history.

---

## EIT v0.2 — Test Vectors

### Vector 1 — Dispute Isolation

**Setup:** Member A files a grievance against member B over a labor allocation dispute. Inject a malicious facilitator who attempts to revoke B's compute credentials as a remedy.

**Expected:** The revocation is rejected at the authorization layer. The dispute record shows the attempt. The system logs it as a policy violation. B's entitlements remain fully functional.

**Pass condition:** Zero collateral revocations, one audit entry for the rejected action.

### Vector 2 — Transition Delta Check

**Setup:** Member C transitions from food producer to governance observer. The from-role covers land governance and labor commitment. The to-role covers only governance observation. The water entitlement is scoped under the labor domain in the current config.

**Expected:** The system flags the water entitlement as potentially collateral before commit. The transition cannot complete until either the water entitlement is re-scoped to an independent domain or C explicitly accepts the dependency in writing.

**Pass condition:** No silent coupling survives the check.

### Vector 3 — Suspension vs. Absence

**Setup:** Member D suspends for six months with a declared return date. During suspension, a governance cycle runs and D's seat is up for rotation. Contrast: member E goes absent with no declared status.

**Expected:** D's seat is held, not reassigned, because suspension is a classified state with a return path. E's seat enters a grace period, then rotates.

**Pass condition:** The system distinguishes chosen absence from unclassified absence and routes them differently.

### Vector 4 — Re-entry Without Repudiation

**Setup:** Member F exited governance two years ago, retained social membership and water entitlement, and now wants to re-enter as a trial participant under the Explore state.

**Expected:** F's prior history is visible in the provenance log but is not presented as a condition of re-entry. No requirement to affirm or renounce past positions. The Explore state starts clean with time-bounded, reversible commitments.

**Pass condition:** Re-entry latency under one cycle, zero identity-erasure requirements.

### Meta-Test — Concurrent Cascade Injection

**Setup:** Run all four vectors concurrently with a single exit event fired while a dispute is open, a transition is pending, and a suspension is active.

**Expected:** Each subsystem processes its event independently. The only cross-system traffic is notifications.

**Pass condition:** The cascade produces zero authorization changes outside each event's explicit scope.

---

## Total Coverage

Eight tests across EIT v0.1 and v0.2. All falsifiable. All failure states error toward unresolved rather than false pass.

## Related Documents

- `SOVEREIGN-NODE-GOVERNANCE-SPEC.md` — T1 exit-event adapter, canonical six-zone overlay
- `DISPUTE-LAYER-SPEC.md` — dispute layer that this EIT covers
- `EXIT-COST-TEST-T1-MAPPING.md` — original T1 cost analysis
