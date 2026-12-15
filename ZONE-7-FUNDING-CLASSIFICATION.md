# Funding Classification — Zone 7 Operational Rule
## Amendment (December 15, 2026)
## Status: Adopted into draft. Pending baseline integration.

**Origin:** Closed from open thread #2 (Dec 15, 2026). Determines which exit protection applies: full Meaningful-Exit Test or Minimum Exit Floor.

---

## 1. Classification Standard

Classify by **actual access to independently usable resources**, not nominal funding allocation.

**Test question:** Can the node convert what it has into housing, livelihood, memory, identity credentials, or infrastructure access without the hosting community's permission?

- Yes → **Resourced node.** Full Meaningful-Exit Test applies (ACCOUNTABILITY.md Section 6).
- No → **Unfunded node.** Minimum Exit Floor applies (right-to-leave repo: UNFUNDED-NODE-EXIT-PROTOCOL.md).

Nominal allocation — a budget line, a grant title, a promised stipend — does not count. Only resources the node can actually reach and use independently.

## 2. Classification Authority

The hosting community **proposes** classification. An independent function **disposes**:
- The Gavel-witness (ZONE-7-GAVEL-WITNESS.md), or
- A designated classifier meeting the same six minimum independence requirements.

The community cannot be the sole classification authority. Self-classification would let the potential violator define the protected class.

## 3. Reassessment

Reassessment triggers on **material change**:
- Funding cut or withdrawal
- Resource seizure or access revocation
- Shift in who controls access to the node's resources
- Any T1–T10 trigger firing that alters the resource relationship

Reassessment follows the same propose-dispose pattern. A node that was resourced and loses independent access mid-experiment downgrades to the Minimum Exit Floor immediately — the floor is a safety net, not a reward for prior status.

## 4. Edge Cases Flagged

- **Partial access:** A node with housing but no livelihood access. Classification is per-holding, not binary — the Meaningful-Exit Test's five holdings are checked individually, and any single obstructed holding records the exit as obstructed.
- **Contested classification:** Disputes route through T10 (witness overreach) or T8 (policy freeze) depending on whether the dispute is about the witness's ruling or the community's proposal.
- **Newly formed nodes:** The 24-hour T-C4 grace window applies before structural classification flags can fire, preventing false positives during initialization.

## 5. Architectural Binding

This rule exists to make the constitutional invariant operational: *no experiment may make access to the right of exit conditional upon resources that the experiment itself has withheld.* Classification is the mechanism that detects the withholding.
