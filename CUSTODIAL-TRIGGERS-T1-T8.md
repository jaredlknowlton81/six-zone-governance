# Custodial Failure Triggers (T1–T8 Formal Definitions)
**Date:** December 14, 2026
**Status:** Draft — maps CUSTODIAL-AGENCY-SUBLAYER.md (C1–C5) onto the T1–T8 trigger registry in SPEC.md
**Related:** CUSTODIAL-AGENCY-SUBLAYER.md, SPEC.md (Zone 6), right-to-leave repo, FILM-MAPPINGS.md (Zone C / Klara analysis)

## Design Rule
Each custodial requirement (C1–C5) produces one or more machine-readable trigger definitions. A trigger fires when a boolean condition on the custodial arrangement evaluates to true. Firing produces: (1) an event logged to the Movement Log (Zone 4), (2) an escalation to the defined remediation path (Zone 6), (3) invocation of the right-to-leave transfer protocol where applicable.

## Trigger Definitions

### T-C1: Title-Control Blur
- **Fires when:** The founding document does not formally separate legal title from decision rights, OR a trustee action exercises both title and control in a single transaction without beneficiary-class notification.
- **Source requirement:** C1
- **Severity:** Critical
- **Remediation:** Forced amendment of the founding document within 30 days, or T1 transfer to successor custodian.
- **Right-to-leave hook:** Beneficiary class may invoke transfer protocol immediately upon firing.

### T-C2: Valuation Blackout
- **Fires when:** No published valuation method exists at asset transfer, OR 90 days elapse without a valuation report during an active reporting interval.
- **Source requirement:** C2
- **Severity:** High
- **Remediation:** Trustee must publish valuation within 14 days. Repeated firing (2x) escalates to beneficiary veto activation (T-C3).
- **Right-to-leave hook:** None direct — informational trigger feeding T-C3.

### T-C3: Veto Override
- **Fires when:** A trustee decision changing asset purpose or risk profile proceeds without beneficiary-class veto window, OR a veto is exercised and the trustee proceeds anyway.
- **Source requirement:** C3
- **Severity:** Critical
- **Remediation:** Decision reversed. Trustee suspended pending review. Second firing triggers T-C4.
- **Right-to-leave hook:** Veto override is itself a T1 exit-obstruction event — transfer protocol available.

### T-C4: Exit Obstruction (Revised — December 14, 2026)
- **Base condition unchanged:** Participant cannot leave freely or without penalty. What changes is detection.
- **Source requirement:** C4
- **Severity:** Critical — terminal
- **Remediation:** Forced transfer of asset to successor custodian chosen by beneficiary class, with full provenance handover within 72 hours. Trustee loses custodial standing.
- **Right-to-leave hook:** This IS the right-to-leave protocol in custodial form. The transfer mechanism is external to trustee control by construction.

#### Mode 1 — Subjective
The entity signals distress, files a complaint, invokes the transfer protocol, or attempts departure and encounters resistance. This is the existing path. It assumes the entity can perceive obstruction and has a channel to report it.

#### Mode 2 — Structural
Fires on observable asymmetry regardless of whether anyone signals. Detection does not require the subject's testimony, consent, or even awareness. Three conditions, **any one sufficient** (single-threshold — see Threshold Rule below):

- **Termination asymmetry:** One party holds exclusive authority to end the arrangement; the other party's exit requires that party's cooperation or produces penalty.
- **Knowledge asymmetry:** Accumulated knowledge about a participant is held exclusively by one party with no independent copy, no export right, and no audit access for the subject.
- **Continuity asymmetry:** Decisions about the subject's ongoing existence — renewal, suspension, reassignment, decommission — are made without the subject's participation and without a witnessed record of that exclusion.

**Design rule for Mode 2:** Structural triggers evaluate boolean conditions on the custodial state — who controls termination, who holds the knowledge, who decides continuity — the same way T-C4 evaluates commingling or T-C1 evaluates title-control blur. The Movement Log serves as standing witness: every structural firing is logged with the three asymmetry flags, timestamps, and the authorizing party's identity.

#### Threshold Rule
Single asymmetry suffices. Requiring all three creates a loophole where an owner avoids one asymmetry and stays clean while holding total control through the other two. Each asymmetry is independently sufficient evidence of capture. Termination asymmetry alone is already capture; knowledge and continuity asymmetries are amplifiers, not prerequisites.

#### Grace Window (False-Positive Handling)
Mode 2 requires a **24-hour grace window** from arrangement creation before structural flags can fire. This prevents false positives in newly formed arrangements where termination asymmetry legitimately exists before consent protocols initialize. After the window closes, any single asymmetry is a real alarm.

The grace window also functions as a soft consent prompt: it gives the authorizing party a forced moment to establish the subject's participation record, making the absence of permission visible at the exact point it would otherwise go unnoticed.

#### Zone C Binding
In relational arrangements (Zone C — Klara and the Sun pattern), Mode 2 firing also invokes the **non-substitutive care check**: whether the technology is preserving or consuming the conditions for reciprocal human connection. A Mode 2 firing in Zone C is not automatically terminal; it routes to examination of whether the dependency is temporary compensation or institutionalized capture, per the Zone C governance table (temporary compensation → potentially beneficial; persistent dependency → requires scrutiny; institutionalized dependency → governance failure).

#### Right-to-Leave Extension
The principle that **the right to leave must not depend on being capable of suffering** is now explicit. An entity that cannot report obstruction is not an entity that cannot be obstructed. Mode 2 exists precisely because the most vulnerable participants are the ones whose silence would otherwise read as consent. This extends the right-to-leave architecture beyond human users: an artificial agent's right to leave is not automatically equivalent to a human being's moral or legal right, but the architecture enforces limits on unilateral control, preserves accountability, and prevents owners from disguising coercion as care.

### T-C5: Perpetual Custody
- **Fires when:** A custodial term expires without explicit beneficiary-class renewal consent, OR no sunset term exists in the founding document.
- **Source requirement:** C5
- **Severity:** High
- **Remediation:** Asset transfers to direct beneficiary control by default rule, or dissolves per published dissolution protocol. Renewal requires documented consent, not silence.
- **Right-to-leave hook:** Silence-as-consent is prohibited. Non-response defaults to transfer, not renewal.

### T-C6: Witness Failure
- **Fires when:** The custodian can no longer demonstrate that consequential decisions remain independently reviewable by someone other than the authority exercising them — a trustee becomes sole interpreter of the trust's purpose, a beneficiary class loses access to independent valuation, or the oversight body shares a failure dependency with the trustee it oversees.
- **Source requirement:** New C6 (derived from T9, Witness Independence, in the escalation registry)
- **Severity:** Critical
- **Remediation:** Freeze irreversible asset actions pending restoration of an independent witness with no shared infrastructure, no shared credential root, and no write channel into custodial state.
- **Right-to-leave hook:** Beneficiary class may invoke transfer protocol on firing, same as T-C1 and T-C3.

## Cross-Trigger Chains
- T-C2 (repeated) → T-C3: valuation failure erodes the information base the veto depends on.
- T-C3 (second firing) → T-C4: veto override is exit obstruction.
- T-C1 → T-C4: title-control blur with no remediation path collapses directly to terminal trigger.
- T-C5 alone does not chain to T-C4, but T-C5 + any T-C1–T-C3 firing in the same term does.
- T-C6 + any T-C1–T-C3 firing in the same term collapses to T-C4: a captured witness cannot catch exit obstruction.
- **T-C4 Mode 2 (structural) stands alone:** it does not require chaining from T-C1–T-C3. The asymmetry itself is the alarm.

## Machine-Readability Notes
Each trigger is expressed as: condition (boolean over custodial state), severity enum, remediation action enum, and optional transfer-protocol flag. State inputs required: founding document hash, last valuation timestamp, veto-window status, commingling flag, term-expiry date, witness-liveness timestamp, witness privilege-root hash, shared-dependency flag, irreversible-action queue, **arrangement-creation timestamp (for T-C4 grace window)**, **termination-authority field, knowledge-custody field, continuity-participation field (for T-C4 Mode 2)**. These map to fields in the Movement Log schema.

## Open Questions
1. Should T-C4's 72-hour transfer window be shortened for digital assets versus physical equity?
2. Does the beneficiary-class sampling protocol (from C3 open question 1) need its own trigger for sampling failure?
3. Should terminal triggers (T-C4) require a supermajority of the beneficiary class to confirm, or does single-instance firing suffice?
4. Should digital custodians get a shorter witness-restoration window than physical ones under T-C6?
5. Does T-C6 require the witness to be human, or can it be a structurally isolated machine observer?
6. Should the 24-hour T-C4 grace window be configurable per arrangement class, or fixed globally?
7. How should Mode 2 handle arrangements where the subject entity's participation channel is itself controlled by the authorizing party — does that collapse into T-C6 (witness failure)?
