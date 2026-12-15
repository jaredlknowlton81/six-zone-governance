# Custodial Failure Triggers (T1–T10 Formal Definitions)
**Date:** December 15, 2026
**Status:** Draft — extends CUSTODIAL-TRIGGERS-T1-T8.md with T9 and T10. Supersedes T1-T8 file.
**Related:** CUSTODIAL-AGENCY-SUBLAYER.md, SPEC.md (Zone 6), right-to-leave repo, ZONE-7-GAVEL-WITNESS.md, ACCOUNTABILITY.md

## Design Rule
Each custodial requirement produces one or more machine-readable trigger definitions. A trigger fires when a boolean condition on the custodial arrangement evaluates to true. Firing produces: (1) an event logged to the Movement Log (Zone 4), (2) an escalation to the defined remediation path (Zone 6), (3) invocation of the right-to-leave transfer protocol where applicable.

## Trigger Definitions

### T1 — Exit Obstruction
Participant cannot leave freely or without penalty. Remedy: compensation timeline (30 days), Meaningful-Exit Test runs before exit declared clean. Unfunded nodes: Minimum Exit Floor (UNFUNDED-NODE-EXIT-PROTOCOL.md).

### T2 — Permission Persistence
Moral-cost attribution to the named actor who re-granted or failed to purge.

### T3 — Clustered Exits
Structural cost to the gateway policy that failed to isolate the cluster.

### T4 — Viability Failure
Split: material to the infrastructure provider; structural to whoever certified the zone viable.

### T5 — Unresolved Reconciliation
Hard 90-day clock to close or escalate to Zone 6 review. Three consecutive overruns fires T8.

### T6 — Verified Contradiction
Preserve evidence; re-escalate with full context; moral cost to actors who suppressed or ignored the contradiction.

### T7 — Correlated Infrastructure Failure
Cross-zone case: cost distributes proportionally to each zone's share of the correlated dependency, proven by the movement log.

### T8 — Policy Review Trigger
Freezes the offending zone's authority transfers until remediated. Also fires on frivolous Tier 2 re-contestation (ZONE-7-RE-CONTESTATION.md).

### T9 — Witness Independence Failure
Structural cost to the designers of the witness-isolation seam; no remedy restores a witness that was never structurally independent. Auto-escalation target for Tier 3 re-contestation (continuing harm).

### T10 — Witness Overreach (New, Dec 15, 2026)
- **Fires when:** The Gavel-witness blocks provisional closure and the block is disputed by the hosting community or the protected party.
- **Severity:** High
- **Remediation:** Substitution protocol activates (ZONE-7-GAVEL-WITNESS.md Section 6). A new eligible witness reviews the disputed block. The original block stands pending review.
- **Design rule:** The witness can stop closure but cannot be the final word on whether its stop was justified. Both sides of the gate are accountable to something outside themselves.

## Cross-Trigger Chains
- T-C2 (repeated) → T-C3: valuation failure erodes the veto's information base.
- T-C3 (second firing) → T-C4: veto override is exit obstruction.
- T-C1 → T-C4: title-control blur with no remediation path collapses to terminal.
- T10 + any T1–T3 firing in the same term: witness dispute during active failure compounds severity.
- Tier 3 re-contestation → T9: continuing harm freezes the owing zone.

## Machine-Readability Notes
Each trigger: condition (boolean over custodial state), severity enum, remediation action enum, optional transfer-protocol flag. T10 adds: block_disputed flag, substitution_pending flag, original_witness_id.

## Open Questions
1. Should T10 require a supermajority to overturn a witness block, or does single dispute suffice?
2. Does T10's substitution window differ for digital vs. physical custodians?
3. Should Tier 1's 30-day window be configurable per arrangement class?
