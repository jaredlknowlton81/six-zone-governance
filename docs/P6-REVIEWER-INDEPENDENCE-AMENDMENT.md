# P6 — Reviewer Independence
## Status: Proposed amendment. Not merged into canonical specification.
## Integrated revision 3.1 — December 26, 2026
## Incorporates: P6.2.1 (Sufficiency Determination), revised P6.8 (T1 cross-reference, path-anchored), P6.9 (Challenge Right), P6.5.1 (Succession Continuity During Open Challenge), P6.9.1 (Compelled Restoration), P6.9.2 (Business Day Definition), P6.2.2 (Sufficiency Reconsideration)
## Review notes: incorporated from external review, December 26, 2026
## Revision 3.1 change: P6.8 cross-reference now cites the T1 unified schema by repo path rather than a floating term.

---

## P6.1 — Appointment and Removal

The reviewer's appointment and removal must remain outside the institution's sole control. The institution may submit objections supported by documented evidence but may not unilaterally appoint, remove, replace, or disqualify a reviewer.

## P6.2 — Protected Funding

Reviewer funding must be committed in advance for a stated period and held through an arrangement outside the institution's unilateral control.

Funding must not be reduced, withheld, delayed, or conditioned in response to the substance, direction, or outcome of a review.

The funding arrangement must provide sufficient resources to complete cases already accepted.

### P6.2.1 — Sufficiency Determination

Whether protected funding is sufficient to complete cases already accepted must be determined by the independent party, based on the reviewer's documented resource requirements. The institution's assertion of sufficiency is not controlling. The determination and its basis must be recorded in the audit trail.

### P6.2.2 — Sufficiency Reconsideration

A reviewer who disputes an adverse sufficiency determination under P6.2.1 may request reconsideration by submitting a written request to a succession-eligible independent party other than the originating independent party, within ten business days of the determination. The reconsidering party must issue a written finding within fifteen business days. If the reconsidering party finds the funding insufficient, the determination controls and the originating independent party's finding is recorded as superseded. The institution may not condition or delay funding during reconsideration.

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

### P6.5.1 — Succession Continuity During an Open Challenge

Where an independent party becomes unavailable, compromised, or subject to replacement while a reviewer challenge under P6.9 is pending, the succession mechanism under P6.5 must activate.

The fifteen-business-day determination period under P6.9 is suspended during a valid succession process and resumes upon the successor independent party's formal assumption of authority. Time elapsed before suspension remains credited toward the original deadline.

During succession:

- The reviewer's appointment, funding, access to case materials, and authority remain unchanged.
- The challenged institution may not benefit from the independent party's unavailability.
- No pending challenge may be dismissed, withdrawn, or rendered invalid solely because of succession.
- The successor must receive the complete challenge record and supporting evidence.
- The successor must acknowledge transfer of responsibility in the audit trail.

Succession must not restart the determination period or erase any prior procedural obligation.

The succession process and its duration must be recorded as governance events in the tamper-evident audit trail.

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
- Challenge filings and determinations under P6.9.
- Succession events under P6.5.1, including duration and transfer acknowledgments.
- Compelled restoration certifications and suspensions under P6.9.1.
- Sufficiency reconsideration requests and findings under P6.2.2.

Records must be retained in a tamper-evident audit trail.

## P6.8 — Non-Waiver

The institution may not waive, suspend, or unilaterally modify these protections, including during an active dispute, a T1 exit-event as defined in the T1 Exit Event Unified Log Schema (pi-brain repository: research/sovereign-node/templates/t1-exit-event-unified-schema.md, source of truth for the exit-event schema and acceptance criteria), a funding crisis, or a governance restructuring.

The operational companion for verifying T1 execution is the T1 Exit-Event Adapter Test Spec (pi-brain repository: research/sovereign-node/t1-exit-event-adapter-test-spec.md). The executable bridge is src/t1_exit_adapter.py in this repository.

No agreement with the institution may override the protections applicable to an open review.

## P6.9 — Challenge Right

A reviewer may invoke these protections at any point during an open review by filing a written challenge with the independent party. The challenge must state the specific protection alleged to be breached and the supporting evidence.

The independent party must acknowledge receipt within five business days and issue a written determination within fifteen business days. The determination and its basis must be recorded in the audit trail.

During the challenge period, funding, access, and case status must be preserved in their state at the time of the challenge. The institution may not alter the reviewer's appointment status, funding, or access to case materials pending the determination.

A determination finding a breach is binding on the institution, must order restoration, and may order compensatory funding. Failure to issue a timely determination is itself recorded as a governance event in the audit trail.

The institution may not retaliate against a reviewer for filing a challenge. Any adverse action taken within ninety days of a challenge is presumed retaliatory unless the institution proves independent cause by clear and convincing evidence.

The challenge right is reviewer-exclusive. The independent party may not file challenges on the institution's behalf.

### P6.9.1 — Compelled Restoration

Where the independent party issues a determination finding a breach and ordering restoration, and the institution fails to complete restoration within ten business days of the determination, the reviewer may submit the determination and supporting record to the succession-eligible independent party pool defined under P6.5. Any member of that pool other than the originating independent party may certify non-compliance.

Upon certification, the institution's access to reviewer case materials, funding disbursement authority, and governance participation rights is suspended until restoration is verified in the audit trail by an independent party that did not issue the original determination.

Suspension under this subsection is not a waiver, modification, or adverse amendment under P6.3 or P6.8.

The certification, suspension, and restoration verification must each be recorded as governance events in the tamper-evident audit trail.

### P6.9.2 — Business Day Definition

"Business day" means any day other than a Saturday, Sunday, or day designated as a public holiday in the jurisdiction specified in the implementing governance agreement. Where no jurisdiction is specified, business days are calculated in the jurisdiction where the independent party is seated. The implementing governance agreement must name the applicable jurisdiction; absent such designation, the seat of the independent party controls.

---

## Open Questions (non-normative, status as of revision 3.1)

1. **P6.2.2 — Sufficiency reconsideration.** Resolved in revision 3: a second independent party from the succession pool may reconsider an adverse sufficiency finding. Residual question: whether repeated adverse findings from multiple independent parties should trigger an automatic funding top-up mechanism rather than leaving the reviewer to file successive challenges.

2. **P6.9.1 — Compelled restoration.** Resolved in revision 3: peer certification from the succession pool triggers suspension of institution rights. Residual question: whether suspension duration should be capped or whether it should persist until verified restoration regardless of elapsed time.

3. **P6.9.2 — Business day definition.** Resolved in revision 3: jurisdiction-specified, with independent-party seat as default. Residual question: how holiday calendars interact when the independent party and the institution are seated in different jurisdictions.

4. **P6.8 — T1 cross-reference precision.** Resolved in revision 3.1: the cross-reference now cites the unified schema by repo path as source of truth, with the test spec as operational companion and the Python adapter as the executable bridge. Residual question: whether the six-zone-governance src/t1_exit_adapter.py sketch should be promoted to canonical status or remain a sketch pending the Cedar backend.

---

## Architectural Assessment (non-normative)

P6 protection chain:

- **Prevention (P6.1–P6.4):** Appointment, removal, funding, and independent-party autonomy.
- **Continuity (P6.5–P6.6):** Succession and resistance to capture, including P6.5.1 for open-challenge continuity.
- **Evidence (P6.7–P6.8):** Auditability and non-waiver, including T1 with path-anchored cross-reference.
- **Enforcement (P6.9, P6.9.1):** Reviewer standing, deadlines, restoration, retaliation protection, and peer-certified compulsion.
- **Failure continuity (P6.5.1):** Protection while independent authority transitions.
- **Definitional clarity (P6.9.2):** Deadline calculation that cannot be gamed through holiday or jurisdiction ambiguity.

The deeper property emerging is continuity of independent review under hostile conditions: the reviewer must be able to challenge interference, survive the disappearance of the person responsible for hearing that challenge, obtain restoration without asking the institution under review for permission, and compel that restoration through peer pressure rather than external authority.

Design constraint preserved: no second independent party or additional enforcement body is introduced as a standing institution. The succession pool is used opportunistically for reconsideration and certification, which keeps the architecture minimal while making P6.6's rotation requirements load-bearing.

---

## Design Notes (non-normative)

1. **Sufficiency adjudication (P6.2.1)** closes the self-certification gap: the institution cannot declare its own funding adequate.
2. **T1 cross-reference (P6.8)** anchors the forced-exit reference to the operationally defined exit-event adapter. Revision 3.1 tightens this further by citing the unified schema by explicit repo path, distinguishing source of truth (schema), operational companion (test spec), and executable bridge (Python adapter) so the reference cannot drift to any of the four T1 documents ambiguously.
3. **Challenge right (P6.9)** gives the reviewer standing mid-review rather than retrospective audit-trail remedies only. The retaliation presumption flips the burden of proof.
4. **Asymmetry preservation:** the challenge right is granted to the reviewer only, preventing the institution from weaponizing the mechanism to stall a review it dislikes.
5. **No new enforcement body:** all patches route through the existing independent party or its succession pool, avoiding enforcer recursion.
6. **Succession continuity (P6.5.1)** closes the gap identified in revision 1: P6.9's deadlines pause during valid succession, elapsed time is credited, and the institution may not benefit from the independent party's unavailability. The successor inherits the complete record.
7. **Compelled restoration (P6.9.1)** addresses the binding-but-not-enforceable gap: peer certification from the succession pool suspends institution rights the institution cannot unilaterally restore, creating operational cost for non-compliance without external adjudication.
8. **Business day definition (P6.9.2)** removes the deadline-gaming vector identified in review.
9. **Open questions** are documented with resolution status. None block canonical merge assessment, but residual questions 1–4 should be tracked.

---

*End of integrated P6 amendment, revision 3.1, December 26, 2026.*
