# Epistemic Precondition Crosswalk — Right to Remain Unresolved meets T1–T8

**Date:** December 15, 2026
**Status:** Draft
**Source policy:** pi-brain `uncertainty-schema.yaml` (Right to Remain Unresolved)
**Target architecture:** `CUSTODIAL-TRIGGERS-T1-T8.md`, `LIVING-TWIN-TRIGGER-SCHEMA.md`
**Principle:** Uncertainty is not metadata. It is a permission gate on trigger evaluation.

---

## 1. The Core Mapping

Every trigger in the T1–T8 registry evaluates boolean conditions on custodial state. This crosswalk adds one invariant: **no trigger may fire on a low-confidence input, and no trigger chain may upgrade confidence across hops.**

The uncertainty schema's seven status states map onto trigger inputs as follows:

| Status (uncertainty schema) | Trigger treatment |
|---|---|
| `fact` | Eligible as sole firing condition |
| `strong_inference` | Eligible, logged with confidence tag |
| `assumption` | Cannot fire alone. Requires corroboration from an independent ledger (says / does / constrains) |
| `question` | Cannot fire. Opens a review workflow instead |
| `unknown` | Cannot fire. Logged as gap; surfaces in Movement Log as informational entry |
| `inapplicable` | Excluded from evaluation entirely |
| `withheld` | Excluded. The exclusion itself is logged — silence is not consent |

---

## 2. Per-Trigger Epistemic Rules

### T-C1 Title-Control Blur
- **Epistemic gate:** The founding-document separation claim must carry `fact` or `strong_inference` status with ledger source `observation` (document hash) or `account` (signed attestation). An `assumption`-status reading of the founding document cannot trigger remediation.
- **No-laundering rule:** If T-C1 fires on `strong_inference` and the 30-day amendment window produces no change, the inference must be re-evaluated — not automatically promoted to `fact` by the passage of time.

### T-C2 Valuation Blackout
- **Epistemic gate:** "No published valuation method exists" is checkable as `fact` (absence of artifact). "90 days without report" is `fact` (timestamp delta). Both are hard booleans — no confidence field needed, but the valuation *content* when it arrives enters at `assumption` until independently verified.
- **Chain rule:** T-C2 repeated → T-C3. The escalation inherits T-C2's evidence quality. T-C3 cannot fire on T-C2's assumption-status inputs without fresh corroboration.

### T-C3 Veto Override
- **Epistemic gate:** Veto-window status is `fact` (boolean on process state). The trustee's "proceeds anyway" determination requires `observation` ledger source — a witnessed action, not an inferred intent.
- **No-laundering rule:** A second T-C3 firing triggers T-C4. The chain must carry the original evidence tags. If the first firing rested on `strong_inference` and the second on `fact`, the composite severity reflects the weaker link, not the stronger.

### T-C4 Exit Obstruction
- **Mode 1 (subjective):** The subject's signal is `account` ledger by definition. Low confidence here is expected and acceptable — the architecture's job is to receive the signal, not to validate the subject's self-knowledge. But the *obstruction* (resistance encountered) must be `observation`.
- **Mode 2 (structural):** The three asymmetries are boolean conditions on custodial state fields (termination-authority, knowledge-custody, continuity-participation). These are `fact`-class inputs by construction — they describe who holds what, not what anyone believes. **However:** the knowledge-asymmetry flag must distinguish between knowledge held at `fact` status and knowledge held at `assumption` or `unknown` status. Exclusive custody of uncertain knowledge is a different capture profile than exclusive custody of verified knowledge — the former is potential capture, the latter is active capture. Both fire; the severity annotation differs.
- **Continuity asymmetry:** Decisions made without the subject's participation are `fact` (process record). The "without witnessed record of exclusion" qualifier means the absence of a participation record is itself the boolean — `unknown` participation status does not default to participation. Silence is not consent, extended to the epistemic layer.
- **Non-substitutive care check (Zone C):** When Mode 2 fires in a relational arrangement, the care-check evaluation must itself carry uncertainty tags. "Temporary compensation vs. institutionalized capture" is a judgment, not a fact. It enters at `strong_inference` maximum and cannot be the sole basis for a terminal T-C4 action without human review.

### T-C5 Perpetual Custody
- **Epistemic gate:** Term-expiry date is `fact`. "No sunset term exists" is `fact` (absence check on document). "Renewal requires documented consent" — the consent artifact must be `account` ledger (signed) at `fact` status. Inferred consent from behavior is prohibited as a firing input.
- **No-laundering rule:** Non-response defaults to transfer. This is already the design. The epistemic addition: a *pattern* of non-response across multiple terms cannot accumulate into an `assumption` of consent. Each term resets. Repetition never upgrades status.

### T-C6 Witness Failure
- **Epistemic gate:** Witness liveness is `fact` (timestamp + hash check). The deeper requirement: the witness must be able to attest to the *uncertainty state* of what it reviews, not only to its factual content. A witness that can only confirm facts and cannot flag assumptions is a partial witness.
- **Shared-dependency flag:** Must be `observation`-sourced. Inferred dependency (e.g., "they probably share infrastructure") cannot fire T-C6.
- **Open question 5 resolution (machine observer):** A structurally isolated machine witness is admissible if and only if it implements the uncertainty schema's hard caps and demotion-on-disagreement. A machine that asserts without confidence tags fails the witness test by construction.

---

## 3. ProvenanceEntry Extension

The Movement Log's ProvenanceEntry (from LIVING-TWIN-TRIGGER-SCHEMA.md section 3) gains three fields:

```yaml
epistemic:
  confidence: int          # 1-10, per uncertainty-schema hard caps
  ledger_source: enum      # says | does | constrains
  status: enum             # fact | strong_inference | assumption | question | unknown | inapplicable | withheld
  disputed: bool           # true if subject contested this representation
  last_reassessed: iso8601 # demotion-on-disagreement timestamp
```

**Invariant:** A ProvenanceEntry with `epistemic.status` in {assumption, question, unknown, withheld} and `trigger_fired` non-null is a validation error unless `epistemic.disputed` is true and a human review flag is set. In plain terms: uncertain inputs can contribute to a trigger only through the dispute-and-review path, never silently.

---

## 4. Cross-Trigger Chain Epistemic Rules

The existing chain rules (T-C2→T-C3, T-C3→T-C4, etc.) gain one meta-rule:

**Confidence is not transitive across chains.** If trigger A fires on `strong_inference` (confidence 7) and feeds trigger B, B's firing condition inherits confidence 7, not a promoted value. Chains can only demote or hold. Promotion requires fresh evidence from an independent ledger.

This directly implements no-inference-laundering at the governance layer: the Movement Log records each hop's epistemic tag, making the laundering attempt visible as a status regression that a reviewer can catch.

---

## 5. The Right to Remain Unresolved as Trigger Behavior

T-C4 Mode 2's grace window and T-C5's silence-as-consent prohibition already encode pieces of this. The full statement:

- A trigger system that demands resolution of every unknown state will manufacture false certainty under pressure. The Right to Remain Unresolved means: **unknown is a stable, legitimate system state, not a defect to be closed.**
- Triggers that fire on `unknown` inputs are definitionally broken. The correct response to unknown is logging and surfacing, not inference.
- The 24-hour T-C4 grace window is the canonical example: it does not resolve the asymmetry, it makes the *absence of resolution* visible at the moment it would otherwise hide.

---

## 6. Implementation Priority

1. **ProvenanceEntry epistemic fields** — schema change, blocks new log writes without them.
2. **Hard-cap validator** — rejects confidence > 6 on motivation-without-self-report and future-prediction inputs.
3. **Chain confidence inheritance** — non-transitive rule in the trigger evaluation engine.
4. **Witness uncertainty attestation** — T-C6 extension; requires the machine-observer question (open question 5) to close first.
5. **Zone C care-check epistemic tagging** — the softest and most judgment-laden check; last to harden.

---

## 7. Open Questions

1. Should `disputed: true` entries auto-open a review workflow, or queue for batch review?
2. Does the non-transitive chain rule apply to T-C4 Mode 2's single-threshold design — i.e., can one `fact`-class asymmetry fire while two `assumption`-class asymmetries cannot combine?
3. How does the epistemic layer interact with the 72-hour T-C4 transfer window — does uncertainty in the handover provenance extend or compress it?
4. Should `withheld` status on a continuity-participation field itself constitute a continuity asymmetry (the subject withholding participation data is structurally equivalent to the system lacking it)?
