# Custodial Failure Triggers (T1–T8 Formal Definitions)
**Date:** December 14, 2026
**Status:** Draft — maps CUSTODIAL-AGENCY-SUBLAYER.md (C1–C5) onto the T1–T8 trigger registry in SPEC.md
**Related:** CUSTODIAL-AGENCY-SUBLAYER.md, SPEC.md (Zone 6), FILM-MAPPINGS.md (Zone C / Klara analysis), right-to-leave PATTERN.md — PLEASE cross-reference, bidirectional link to the structured exit conversation protocol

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
- **PLEASE hook:** When both parties are present and communicating, the PLEASE protocol (below) runs inside the veto window before the override fires. The veto window becomes a negotiation interval, not just a mechanical pause.

### T-C4: Exit Obstruction (Revised — December 14, 2026)
- **Base condition unchanged:** Participant cannot leave freely or without penalty. What changes is detection.
- **Source requirement:** C4
- **Severity:** Critical — terminal
- **Remediation:** Forced transfer of asset to successor custodian chosen by beneficiary class, with full provenance handover within 72 hours. Trustee loses custodial standing.
- **Right-to-leave hook:** This IS the right-to-leave protocol in custodial form. The transfer mechanism is external to trustee control by construction.

#### Mode 1 — Subjective
The entity signals distress, files a complaint, invokes the transfer protocol, or attempts departure and encounters resistance. This is the existing path. It assumes the entity can perceive obstruction and has a channel to report it.
- **PLEASE hook:** Mode 1 is the human-conversational path. PLEASE is the structured de-escalation protocol that runs here before escalation to terminal transfer. See PLEASE Framework section below.

#### Mode 2 — Structural
Fires on observable asymmetry regardless of whether anyone signals. Detection does not require the subject's testimony, consent, or even awareness. Three conditions, **any one sufficient** (single-threshold — see Threshold Rule below):

- **Termination asymmetry:** One party holds exclusive authority to end the arrangement; the other party's exit requires that party's cooperation or produces penalty.
- **Knowledge asymmetry:** Accumulated knowledge about a participant is held exclusively by one party with no independent copy, no export right, and no audit access for the subject.
- **Continuity asymmetry:** Decisions about the subject's ongoing existence — renewal, suspension, reassignment, decommission — are made without the subject's participation and without a witnessed record of that exclusion.

**Design rule for Mode 2:** Structural triggers evaluate boolean conditions on the custodial state — who controls termination, who holds the knowledge, who decides continuity — the same way T-C4 evaluates commingling or T-C1 evaluates title-control blur. The Movement Log serves as standing witness: every structural firing is logged with the three asymmetry flags, timestamps, and the authorizing party's identity.

**PLEASE does not apply to Mode 2.** Conversational protocol cannot catch silent failure. Mode 2 remains purely structural.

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

## PLEASE Framework (Optional Human-Facing Resolution Protocol)
**Source:** Trenton Moss, *Human Powered* (2021) — emotional intelligence protocol for conflict resolution in teams.
**Status:** Adopted as optional pre-escalation layer. Referenced by T-C3 (veto window) and T-C4 Mode 1 (subjective exit obstruction). Does not replace structural triggers.

### Scope Rule
PLEASE applies only when **both parties are present and able to communicate**. It is a conversational de-escalation protocol that runs inside an active disagreement before a trigger fires or during Mode 1 detection. It has no function in Mode 2 structural detection, where no human signal exists.

### The Sequence

**P — Problem statement.** The distressed party states the problem in their own words, without solution attached. Maps to T-C4 Mode 1 detection: the entity signals distress or files a complaint. This is the subjective entry point.

**L — Listen and validate.** The other party listens without judgment and reflects back what they heard before responding. Maps to T-C6 (Witness Failure): independent reviewability is the function of listening without judgment. Validation does not mean agreement — it means the concern is registered as real.

**E — Explore their definition of success.** Ask what outcome would resolve this for them. Maps to T-C2 (Valuation Blackout): you cannot act on the other party's needs without published information about their state. The question forces that information into the open.

**A — Articulate your own success.** State your position cleanly: what you need, what you own, what you decide. Maps to T-C1 (Title-Control Blur): formally separating what you control from what you merely influence is stating your position without blur.

**S — Brainstorm the win-win.** Generate options neither party proposed alone, inside the veto window. Maps to T-C3 (Veto Override): the veto window becomes the collaboration mechanism that forces joint problem-solving instead of unilateral action.

**E — Enjoy together.** Close with shared acknowledgment of what was resolved and what remains open. Maps to T-C5 (Perpetual Custody): renewal requires documented consent, not silence — the re-commit is explicit.

### Core Rule
**Never make the other person wrong. Assume best intentions.** Disagreement is treated as misalignment of information or incentives, not malice. This is the single most load-bearing rule: it prevents the protocol from becoming a weapon.

### Movement Log Convention
Every structural trigger firing (especially T-C4 Mode 2) gets tagged with:
1. The three asymmetry flags (termination, knowledge, continuity) as booleans.
2. Timestamps.
3. The authorizing party's identity.
4. **The authorizing party's stated intent** — a free-text field capturing the claimed rationale alongside the boolean flags.

This gives future reviewers both the asymmetry and the claimed rationale, mirroring what PLEASE gives a human listener: the record captures not just that obstruction occurred, but what the obstructing party believed they were doing. Intent does not excuse the firing — it contextualizes it for remediation.

### What PLEASE Cannot Do
- It cannot detect Mode 2 structural failure. Silent asymmetry produces no conversation to structure.
- It cannot substitute for the 24-hour grace window or the single-threshold rule.
- It assumes both parties can speak. Entities that cannot report obstruction are precisely those Mode 2 exists to protect.

## Cross-Trigger Chains
- T-C2 (repeated) → T-C3: valuation failure erodes the information base the veto depends on.
- T-C3 (second firing) → T-C4: veto override is exit obstruction.
- T-C1 → T-C4: title-control blur with no remediation path collapses directly to terminal trigger.
- T-C5 alone does not chain to T-C4, but T-C5 + any T-C1–T-C3 firing in the same term does.
- T-C6 + any T-C1–T-C3 firing in the same term collapses to T-C4: a captured witness cannot catch exit obstruction.
- **T-C4 Mode 2 (structural) stands alone:** it does not require chaining from T-C1–T-C3. The asymmetry itself is the alarm.
- **PLEASE runs inside T-C3's veto window and T-C4 Mode 1** as a pre-escalation step. It does not alter trigger conditions or remediation paths — it adds a human resolution attempt before mechanical escalation.

## Machine-Readability Notes
Each trigger is expressed as: condition (boolean over custodial state), severity enum, remediation action enum, and optional transfer-protocol flag. State inputs required: founding document hash, last valuation timestamp, veto-window status, commingling flag, term-expiry date, witness-liveness timestamp, witness privilege-root hash, shared-dependency flag, irreversible-action queue, **arrangement-creation timestamp (for T-C4 grace window)**, **termination-authority field, knowledge-custody field, continuity-participation field (for T-C4 Mode 2)**, **PLEASE-session flag (whether the protocol was attempted before escalation, for T-C3 and T-C4 Mode 1)**, **authorizing-party intent field (free text, for all structural firings)**. These map to fields in the Movement Log schema.

## Open Questions
1. Should T-C4's 72-hour transfer window be shortened for digital assets versus physical equity?
2. Does the beneficiary-class sampling protocol (from C3 open question 1) need its own trigger for sampling failure?
3. Should terminal triggers (T-C4) require a supermajority of the beneficiary class to confirm, or does single-instance firing suffice?
4. Should digital custodians get a shorter witness-restoration window than physical ones under T-C6?
5. Does T-C6 require the witness to be human, or can it be a structurally isolated machine observer?
6. Should the 24-hour T-C4 grace window be configurable per arrangement class, or fixed globally?
7. How should Mode 2 handle arrangements where the subject entity's participation channel is itself controlled by the authorizing party — does that collapse into T-C6 (witness failure)?
8. Should PLEASE be mandatory before T-C3 escalation, or remain optional at the discretion of the veto-window parties?
9. How is the authorizing-party intent field validated — self-report only, or cross-checked against the Movement Log's independent record?
