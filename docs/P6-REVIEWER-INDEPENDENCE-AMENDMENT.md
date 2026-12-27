# P6 — Reviewer Independence
## Status: Proposed amendment. Not merged into canonical specification.
## Integrated revision — December 26, 2026
## Incorporates: P6.2.1 (Sufficiency Determination), revised P6.8 (T1 cross-reference), P6.9 (Challenge Right)

---

## P6.1 — Appointment and Removal

The reviewer's appointment and removal must remain outside the institution's sole control. The institution may submit objections supported by documented evidence but may not unilaterally appoint, remove, replace, or disqualify a reviewer.

## P6.2 — Protected Funding

Reviewer funding must be committed in advance for a stated period and held through an arrangement outside the institution's unilateral control.

Funding must not be reduced, withheld, delayed, or conditioned in response to the substance, direction, or outcome of a review.

The funding arrangement must provide sufficient resources to complete cases already accepted.

### P6.2.1 — Sufficiency Determination

Whether protected funding is sufficient to complete cases already accepted must be determined by the independent party, based on the reviewer's documented resource requirements. The institution's assertion of sufficiency is not controlling. The determination and its basis must be recorded in the audit trail.

## P6.3 — Amendment Consent and Open-Case Protection

Changes to reviewer appointment, removal, funding, or operating conditions require documented consent from at least one independent party.

No amendment, withdrawal of consent, funding change, or governance restructuring may adversely affect a review already open when the change is proposed.

## P6.4 — Independence of the Independent Party

An independent party must not be financially, operationally, or institutionally subordinate to the entity under review.

Its appointment, removal, funding, and authority to provide consent must themselves be protected against unilateral institutional control.

The independent party must disclose relevant financial, organizational, and governance relationships. Its consent or refusal must be recorded in an auditable form.

## P6.5 — Independent-Party Failure and Succession

If an independent party becomes compromised, unavailable, materially conflicted, or unwilling to perform its designated function, its authority must not automatically revert to the institution.

A previously established succession mechanism must identify an eligible replacement independent party.

Pending valid succession, existing reviewer protections and open-case funding remain in force. The institution may not use the vacancy or succession process to suspend, obstruct, or alter an open review.

## P6.6 — Rotation and Capture Resistance

Independent-party authority must be subject to periodic review and documented conflict assessment.

Consecutive amendments must not depend exclusively on the consent of the same independent party without an additional independence assessment.

Rotation, term limits, or alternate-party requirements must be specified in the implementing governance agreement.

## P6.7 — Auditability

The following must be independently verifiable:

- Reviewer appointment and removal authority.
- Funding commitment, custody, and release conditions.
- The duration and sufficiency of protected funding.
- Independent-party identity and eligibility.
- Consent, refusal, and amendment records.
- Open-case protection and succession events.

Records must be retained in a tamper-evident audit trail.

## P6.8 — Non-Waiver

The institution may not waive, suspend, or unilaterally modify these protections, including during an active dispute, a T1 exit-event as defined in the exit-event adapter specification, a funding crisis, or a governance restructuring.

No agreement with the institution may override the protections applicable to an open review.

## P6.9 — Challenge Right

A reviewer may invoke these protections at any point during an open review by filing a written challenge with the independent party. The challenge must state the specific protection alleged to be breached and the supporting evidence.

The independent party must acknowledge receipt within five business days and issue a written determination within fifteen business days. The determination and its basis must be recorded in the audit trail.

During the challenge period, funding, access, and case status must be preserved in their state at the time of the challenge. The institution may not alter the reviewer's appointment status, funding, or access to case materials pending the determination.

A determination finding a breach is binding on the institution, must order restoration, and may order compensatory funding. Failure to issue a timely determination is itself recorded as a governance event in the audit trail.

The institution may not retaliate against a reviewer for filing a challenge. Any adverse action taken within ninety days of a challenge is presumed retaliatory unless the institution proves independent cause by clear and convincing evidence.

The challenge right is reviewer-exclusive. The independent party may not file challenges on the institution's behalf.

---

## Design Notes (non-normative)

1. **Sufficiency adjudication (P6.2.1)** closes the self-certification gap: the institution cannot declare its own funding adequate.
2. **T1 cross-reference (P6.8)** anchors the forced-exit reference to the operationally defined exit-event adapter rather than a floating term.
3. **Challenge right (P6.9)** gives the reviewer standing mid-review rather than retrospective audit-trail remedies only. The retaliation presumption flips the burden of proof.
4. **Asymmetry preservation:** the challenge right is granted to the reviewer only, preventing the institution from weaponizing the mechanism to stall a review it dislikes.
5. **No new enforcement body:** all three patches route through the existing independent party, avoiding enforcer recursion. Consequence: P6.9's deadlines bind only while the independent party is functional — P6.5's succession mechanism is the dependency that must hold.
6. **Open dependency:** if the independent party is mid-succession under P6.5, P6.9's fifteen-day clock should pause during valid succession rather than create an exploitable gap. Not yet drafted as normative text.

---

*End of integrated P6 amendment, December 26, 2026.*