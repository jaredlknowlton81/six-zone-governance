# Plumia DNV Invariants Graft Diff

**Date:** 2026-12-24
**Source:** Plumia Digital Nomad Visa (DNV) Policy Paper (April 2024 PDF) — co-written with former trade envoy
**Target:** Six-zone governance invariants I1 (Human Dignity), I2 (Non-Reversibility), I3 (Systemic Non-Abandonment)
**Method:** Graft revised clauses onto the draft standard's existing skeleton. Skeleton is Plumia's; force is the six-zone invariants.

---

## Gap Summary (Original Paper vs. Invariants)

| Invariant | Original Paper | Direction of Force |
|---|---|---|
| I1 Human Dignity | Preamble gestures at "adequate safeguards" framed around state concerns (sovereignty, tax evasion, money laundering). No dignity floor for the person. | State → border |
| I2 Non-Reversibility | Clause 4.4 allows any Authority to cancel a DNV with cascading cancellation and undefined "resolved" state. Clause 7.3 allows Authority withdrawal with 2–6 months' notice. Reversibility is a feature for states. | State permission to reverse |
| I3 Systemic Non-Abandonment | Clause 6.4 routes disputes to consultation/mediation at FCA after 60 days. No insolvency provision, no fallback if insurer stops functioning. Insurance is a checkbox ("documentary proof"), not a surviving obligation. | Assumes someone else catches them |

**Structural difference:** The six-zone invariants are *constraints on the system*. Plumia's clauses are *permissions for states*. Same vocabulary — exit, cancellation, safeguards — opposite direction of force.

---

## Revised Clause Set

### Clause 1 — Dignity Floor (replaces preamble safeguards list)

Every DNV holder is entitled to:
- Emergency medical access in the host country
- Safe housing standards meeting documented minimums
- A documented grievance channel, independent of the issuing Authority

These entitlements hold **regardless of visa status or any cancellation proceeding in progress**. The border serves the person, not the reverse.

*Original gap:* Clause 4.2.1 lists only work, multiple entry, and renting as entitlements. No minimum standard of treatment if a host country mistreats a holder.

### Clause 2 — Non-Reversibility with Cause (revises Clause 4.4)

Cancellation under 4.4 requires:
1. A written, timestamped rationale published to the holder within 72 hours
2. An appeal window of no less than 30 days before effect
3. An immutable public record of every cancellation, including cause and outcome

Cascading cancellation across Authorities is **prohibited** unless each Authority independently documents its own cause.

The undefined "resolved" state receives a hard definition: *resolved* means the holder's status is restored **or** a final appeal ruling is logged — never silent.

Authority withdrawal under 7.3 is subject to Clause 3 (Abandonment Protocol) before taking effect.

*Original gap:* "Ideally without affecting visas already issued" in the triple-wins section is aspirational, not binding.

### Clause 3 — Abandonment Protocol (revises Clause 7.3 + Clause 6.4)

Before any Authority can withdraw:
1. Fund a transition escrow covering all active holders for a minimum of 180 days
2. Designate a successor Authority in writing
3. Publish the handoff record to all affected holders

Insurance requirements upgrade from documentary proof to a **surviving obligation**: the insurer must maintain a secondary reserve node or equivalent, and proof of that reserve is a condition of recognition — not a checkbox.

Dispute resolution under 6.4 must include an explicit unresolved state: if consultation and mediation fail to produce a ruling within 90 days, the dispute is logged as *unresolved* with full provenance, never dismissed.

*Original gap:* No insolvency provision. If SafetyWing or an Authority folds, the member becomes an unsecured creditor in bankruptcy. No secondary node, no immutable audit trail.

### Clause 4 — Exit Ramps, Flipped Direction (revises triple-wins section)

The four exit ramps survive — raise concerns, refuse individual issuance, policy exemptions, six-month withdrawal — but each now triggers:
1. Mandatory notice to all affected holders
2. A public log entry with timestamp and rationale

The opt-out menu for governments becomes **visible to the people it governs**.

---

## Crosswalk to Six-Zone Artifacts

| Revised Clause | Six-Zone Counterpart | Mapping |
|---|---|---|
| Clause 1 Dignity Floor | I1 Human Dignity | Direct graft |
| Clause 2 Non-Reversibility | I2 Non-Reversibility | Direct graft; adds appeal window absent from T1 adapter |
| Clause 3 Abandonment Protocol | I3 Systemic Non-Abandonment + T1 Exit-Event Adapter | Graft + extension: escrow and successor designation are new requirements not yet in sovereign-node-governance-spec.md |
| Clause 4 Exit Ramps | Right-to-Leave repo (refuse/stop/leave rungs) | Direction flip: from government opt-out to holder-visible log |

## Open Questions

1. **Escrow funding source:** Who capitalizes the 180-day transition escrow — the withdrawing Authority, a pooled fund across Authorities, or the insurer? The paper is silent; the six-zone spec has no equivalent funding mechanism.
2. **Immutable public record jurisdiction:** Where does the cancellation log live if Authorities span multiple legal systems? The T1 adapter uses hash-linked provenance on a secondary node — a legal-layer equivalent would need a comparable neutral substrate.
3. **Dignity floor enforcement:** Clause 1 creates entitlements but no enforcement mechanism if a host country ignores them. The six-zone T10–T12 escalation maps to energy states on a physical node; the legal equivalent would need an escalation path that doesn't depend on the offending Authority's cooperation.

## Related Files

- `docs/SOVEREIGN-NODE-GOVERNANCE-SPEC.md` — canonical six-zone overlay; T1 exit-event adapter flagged as first build task
- `docs/BASELINE-DECLARATION-TEMPLATE.md` — template used for locked baseline declarations
- `docs/EXIT-COST-TEST-REVISION-DIFF.md` — prior exit-cost revision for comparison of diff methodology
- `right-to-leave` repo — consent-as-continuous-practice pattern; refuse/stop/leave rungs
