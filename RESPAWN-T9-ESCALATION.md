# Respawn as Post-Exit T9 Escalation
## Design Draft — December 27, 2026

**Status:** Draft for prototype evaluation. Not adopted.
**Depends on:** SPEC.md Revision 5 (T1 exit mechanization), pi-brain `t1-exit-event-adapter-test-spec.md` (Dec 25), FILM-MAPPINGS.md Zone A research question.
**Resolves:** SPEC.md Open Question 5 (respawn as structural property) — partially. Adopts respawn as procedural/runtime trigger, not Cedar-expressible structural property.

---

## 1. Definition

**Respawn** is the forced re-litigation of original intent *after* a T1 exit has been mechanically certified. It is not a precondition to exit. It is not a veto. It is a T9 witness-independence event that fires on a completed departure, reopening whether the portable identity carried a legitimate interpretation of the system's founding purpose.

The name comes from Zevin's mechanic in *Tomorrow, and Tomorrow, and Tomorrow*: a character's possible self is replayed from a decision point, not to undo the choice but to test whether the choice was the only one the intent permitted.

## 2. Why Post-Exit, Not Pre-Exit

T1's hard rule (test spec, step 1): no upper-layer approval required to begin an exit. Pre-exit respawn would subordinate departure to interpretive review — a penalty on leaving, which T1 exists to forbid.

Post-exit respawn preserves T1's cleanliness. The exit completes. The ledger seals. Then an independent witness — who had no write channel during the exit (Invariant Governance pattern, SPEC 4.5) — is permitted to ask: did this departure carry the original intent correctly, or did it export a drifted reading?

The exit is **final as mechanics, provisional as legitimacy**.

## 3. Interaction with T1's Eight Steps

| T1 Step | Respawn Interaction |
|---------|---------------------|
| 1. Exit Initiation | Unaffected. No respawn gate. |
| 2. Provenance Capture | Unaffected. Snapshot stands as the record being litigated. |
| 3. Credential Revocation | Unaffected. Revocation is not reversed by respawn. |
| 4. Dependent-Service Notification | Unaffected. |
| 5. Access Termination (Verified) | Unaffected. Physical access stays terminated. |
| 6. Immutable Audit Trail | **Extended.** Respawn event appends to the same hash chain as a new event type: `respawn_litigation`, with pointer to the exit event it reopens. The chain is not rewritten — the re-litigation is itself an immutable entry. |
| 7. Explicit Unresolved State on Failure | **Respawn is the producer of unresolved.** When a witness fires respawn, step 7's unresolved state is not a failure of the exit mechanics — it is the witness's finding that the exit's *legitimacy* is unresolved. The ledger records both: mechanics passed, legitimacy contested. |
| 8. Access-Check Failure State | Unaffected directly. But a respawn that concludes the portable identity carried a drifted interpretation can trigger a step-8-style halt on any *future* read of artifacts the departed agent authored — the consent layer re-evaluates grants downstream of a contested exit. |

## 4. The Continuity Principle Tension — Resolved

Revision 5 made continuity (`memory_portable`, `memory_provenance_intact`, `identity_portable`, `infrastructure_intact`) a hard constraint. Respawn appears to contest it: if identity portability is guaranteed, how can the interpretation it carries be re-litigated?

**Resolution:** Continuity guarantees the *artifact* travels. Respawn litigates the *reading*. The four fields certify that nothing was lost in transit. Respawn asks whether what arrived was what the originator meant. These are orthogonal claims — one about fidelity of transfer, one about fidelity of interpretation. A system can guarantee both only if it accepts that a perfectly transferred, perfectly intact identity may still carry a wrong understanding. That is not a contradiction; it is the constitutional invariant (sole-interpreter prohibition) doing its job at the departure boundary.

## 5. Trigger Conditions

Respawn fires when any T9 detection condition is met *with respect to the departing agent's understanding*:

- **Witness withdrawal** paired with departure: the witness left (or was removed) in the same window as the agent, and no succession transfer was validated.
- **Interpretive monoculture at exit**: the departing agent's reading of original intent was the only reading present in the relevant cohort — five agents agreeing is not independence if all five inherited from one source.
- **Witness capture detected post-hoc**: evidence emerges after exit that the witness the agent relied on was co-opted.

Respawn does *not* fire on mere disagreement. A contested but witnessed exit is a T5 (unresolved reconciliation), not a respawn. Respawn requires the *absence of independent interpretive capacity*, not the presence of conflict.

## 6. What Re-Litigation Means Operationally

1. A designated independent witness (no write channel, separate privilege root — SPEC 4.5) receives the exit's provenance snapshot and the agent's authored artifacts.
2. The witness produces a `respawn_finding`: one of three outcomes — **intent_preserved** (departure legitimate, no action), **intent_drifted** (departure carried a non-original reading; downstream grants on the agent's artifacts are flagged for re-consent under step 8), **intent_unverifiable** (insufficient independent basis to judge; recorded as unresolved, not as pass).
3. The finding is content-addressed and appended to the Zone 4 movement log via seam 5 (the T1 exit-transfer adapter). It cannot be silently dropped.
4. No credential is restored. No access is re-granted by the finding alone. `intent_drifted` triggers re-consent workflows; it does not reverse the exit.

## 7. Cedar Gap — Seam 6

SPEC 12.4: respawn has no natural Cedar form. It requires a temporal/lifecycle construct ("re-open a sealed event") that forbid/permit rules cannot express. Confirmed by this draft: respawn is specified as a **runtime + procedural trigger**, not a policy rule.

This is seam 6, added to the five in SPEC Section 6:

6. **Respawn trigger → Zone 4 log:** No component emits `respawn_litigation` events into the hash-linked movement log, nor routes witness findings to downstream re-consent workflows. Bridge: witness-finding adapter (estimated additional weekend prototype beyond seam 5).

## 8. Film Mapping Resolution

FILM-MAPPINGS.md Zone A research question asked: does amplification map onto respawn, or is amplification what respawn prevents?

**Answer: amplification is what respawn prevents.** Zone A (Arrival) creates capability the framework could not previously represent. Respawn is the mechanism that forces that new capability to be interrogated by an independent witness before it becomes the system's unexamined new baseline. The two are complementary, not equivalent: amplification expands what is possible; respawn protects what was intended.

## 9. Open Questions Carried Forward

- Can the three-outcome `respawn_finding` be expressed as Cedar attributes for downstream consumption, even if the trigger itself cannot?
- Does `intent_unverifiable` accumulate — i.e., can repeated unverifiable findings themselves constitute a T9 witness-succession failure?
- Edge City Bhutan (Mar 23–30, 2027): can respawn be run as a live exercise with human witnesses before any automated implementation?

---

*Draft authored 2026-12-27. Awaits review against locked baseline before any Revision 6 adoption.*