# Accountability & Remedy Layer — Proposed Zone 7
## Amendment to Six-Zone Governance Spec (Locked Baseline Dec 12, 2026)
## Status: Draft for pressure-test. Not yet adopted into baseline.

**Origin:** Derived from conversation Dec 13, 2026. Extends the three-altitude architecture (individual / governance / commune) with a fourth altitude: accountability. Cross-cuts all six existing zones rather than sitting above them.

---

## 1. Purpose

Detect, attribute, route, and close the cost of any governance failure. Detection without remedy is theater. Zone 6 (Feedback, Escalation & Remediation) handles the detect-timestamp-preserve-route-review-remediate-verify-close workflow; Zone 7 defines *who owes what* when that workflow concludes a failure occurred.

---

## 2. The Governing Principle

**The cost of preserving agency belongs primarily to those who design, control, and benefit from the system — not to those whose agency the system fails to protect.**

Liability follows exercised power. Consent at every handoff does not launder cost upward or diffuse it into the collective.

---

## 3. Three Cost Classes, Each with a Named Owner

### 3.1 Material Cost
Who compensates the person or node harmed. Routes to the zone that exercised blocking or enabling power. If T1 fires because Zone 2 obstructed an exit, Zone 2's resource pool compensates the departing node — not the commune, not the departing node itself.

### 3.2 Moral Cost
Who acknowledges responsibility rather than distributing blame until nobody owns it. Routes to the specific actors who enabled or signed the transfer — named in the movement log, not the collective. A collective cannot apologize; only actors can.

### 3.3 Structural Cost
Who must change the architecture so the same failure cannot recur. Routes to the designers of the failing seam — the spec authors, not the operators on shift when it broke. Operators inherit the failure; designers inherit the fix.

---

## 4. The Floor — Anti-Diffusion Rule

Accountability cannot diffuse below the actor who held the **narrowest decisive control** at the moment of failure. If three zones consented to a handoff and one falsified its log, the falsifier owes regardless of how many others were clean. Diffusion is not absolution.

This exists to close the commune-failure scenario: a collective sacrifices an individual's agency for group stability, no single actor crossed a bright line, the group survives, and the person who paid is told it was necessary. Under the floor rule, the actors who exercised the decisive control at the moment of sacrifice are named and owe — even if the decision was procedurally valid and majority-supported.

---

## 5. Constitutional Invariant (Kernel-Level)

**No person, agent, collective, or institution may externalize the cost of its own governance failure onto the party whose agency it was obligated to protect.**

This sits in the Constitutional Kernel (Zone 1) beside the existing non-amendable invariant ("No authority should become the sole surviving interpreter of the legitimacy of its own decisions"). Both are non-delegable, non-scopable, non-expirable.

The two invariants are complementary: the first prevents the system from losing the memory that its intent could be questioned; the second prevents the system from making someone else pay for its failure to honor agency. One preserves interpretive openness. The other preserves the cost-bearer.

---

## 6. The Meaningful-Exit Test

Distinguishes the **right to leave** from the **right to make leaving possible**. A theoretical exit is not meaningful consent if exercising it means losing housing, livelihood, accumulated memory, identity credentials, or access to essential infrastructure.

Before any exit is declared exercised, the system checks five holdings:

1. Housing
2. Livelihood
3. Accumulated memory (vault, history, provenance)
4. Identity credentials
5. Infrastructure access

If exercising exit costs the node any of the five, the exit is recorded as **obstructed** even if no actor physically blocked the door. The right to leave and the right to make leaving possible are both kernel-level. One without the other is a trap with a door drawn on it.

---

## 7. Routing to Existing Triggers (T1–T10)

| ID | Trigger | Remedy Addition |
|----|---------|----------------|
| T1 | Exit Obstruction | Remedy clause: compensation timeline, 30 days. Meaningful-exit test (Section 6) runs before exit is declared clean. |
| T2 | Permission Persistence | Moral-cost attribution to the named actor who re-granted or failed to purge. |
| T3 | Clustered Exits | Structural cost to the gateway policy that failed to isolate the cluster. |
| T4 | Viability Failure | Split: material to the infrastructure provider; structural to whoever certified the zone viable. |
| T5 | Unresolved Reconciliation | Hard 90-day clock to close or escalate to Zone 6 review. Three consecutive overruns fires T8. |
| T6 | Verified Contradiction | Preserve evidence; re-escalate with full context; moral cost to actors who suppressed or ignored the contradiction. |
| T7 | Correlated Infrastructure Failure | Cross-zone case: cost distributes proportionally to each zone's share of the correlated dependency, proven by the movement log, not self-reported. |
| T8 | Policy Review Trigger | Freezes the offending zone's authority transfers until remediated. |
| T9 | Witness Independence Failure | Structural cost to the designers of the witness-isolation seam; no remedy restores a witness that was never structurally independent. |
| T10 | Witness Overreach | Block contested through independent review; witness substitution mandatory if overreach is verified. The Gavel-witness's block is itself subject to the contest step it enforces. |

---

## 8. Closure Protocol

Every routed cost follows the same lifecycle:

1. **Detect** — trigger fires or meaningful-exit test fails
2. **Timestamp** — movement log entry, hash-linked
3. **Attribute** — floor rule (Section 4) identifies the owing actor(s)
4. **Notify** — owing party receives the attribution record
5. **Remedy deadline** — set per cost class (material: 30 days; moral: acknowledgment within 14 days; structural: design change proposed within 60 days)
6. **Verify** — independent check that remedy completed
7. **Close** — or escalate one level: zone → cross-network gateway → Constitutional Kernel

If verification fails at the gateway level, the cost hits the Constitutional Kernel directly — the one place no zone can veto.

---

## 9. Andor Mapping

Luthen's voluntary absorption of moral cost is **permitted but not sufficient**. The vault records it in the movement log as a personal vow, not a system guarantee. The people under him get visibility into what was done in their name — the hash-linked record — whether or not Luthen survives to explain it.

Compartmentalization protects the network from the empire and simultaneously shields cost-bearers from knowing what they carry. The movement log closes that gap partially: not justice, but visibility. Visibility is what turns distributed blame into owned responsibility.

The standing research question the vault has not answered: **who pays when the prototype fails?** Zone 7 is the first attempt at an answer that does not depend on everyone behaving ethically.

---

## 10. The Honest Limit

This layer assumes the movement log itself is trustworthy. If the log is the thing being falsified, Zone 7 is auditing a crime scene with the criminal's own notes.

That is why the log's hash-linking maps to an external seal — S3 Object Lock or a DarkMatter-style proof bundle — outside any single zone's control. The remedy layer's integrity depends on the provenance layer's integrity, which is the one dependency the vault cannot internalize.

---

## 11. Resolved — The Recursion

**Status: RESOLVED (Dec 14, 2026).** Who enforces the enforcer when the accountability layer itself fails? Answer: the Gavel-witness — a constitutional function with blocking authority over provisional closure, permitted implementations (human, agent, rotating role), six minimum independence requirements, and a contestable block via T10. See ZONE-7-GAVEL-WITNESS.md.

The prior candidate approaches (external arbitration pool, threshold attribution, cryptographic commitment) are superseded. The witness does not own final judgment — it owns the power to prevent an unsupported judgment from becoming provisionally closed. Its block is itself contestable, so the gate cannot become a throne. Substitution is mandatory if independence is compromised.

---

## 12. Zone 7 File Index

| File | Role |
|------|------|
| ZONE-7-GAVEL-WITNESS.md | Constitutional witness function: independence, blocking authority, substitution, attestation format |
| ZONE-7-FUNDING-CLASSIFICATION.md | Actual-access threshold, independent disposal, reassessment triggers |
| ZONE-7-RE-CONTESTATION.md | Three-tier reopening: bounded ordinary, anytime for new evidence, no expiration for continuing harm |
| ZONE-7-VISUAL-RENDERING.md | LIOS-readable visual cross-section directive using the Zone 7 diagram as template |
| ZONE-7-EVIDENCE-DECISION-REPORT.md | Evidence and decision record for the Zone 7 design pass |

Cross-repo: the Unfunded-Node Exit Protocol lives in jaredlknowlton81/right-to-leave as UNFUNDED-NODE-EXIT-PROTOCOL.md — the Minimum Exit Floor implementation of the Meaningful-Exit Test for nodes the experiment starved.

---

## 13. Revised Altitude Table

| Altitude | Governing Principle |
|----------|--------------------|
| Individual | Right to leave |
| Governance | Consent before authority transfer |
| Commune | Collective sovereignty without individual subordination |
| Accountability | Liability follows exercised power |

The fourth altitude does not replace the first three. It is the condition under which the first three remain meaningful when someone violates them.
