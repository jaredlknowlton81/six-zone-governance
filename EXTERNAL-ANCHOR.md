# External Anchor — Protocol-Based Legitimacy for the Accountability Layer
## Amendment research to ACCOUNTABILITY.md (Draft, Dec 13, 2026)
## Status: Pressure-test artifact. Does not modify SPEC.md or ACCOUNTABILITY.md baseline.
## Companion: ZONE-7-EVIDENCE-DECISION-REPORT.md (Model B kernel-property decision retained)

---

## 1. The Scenario That Breaks the Layer

A governance system declares participation voluntary. A dissenter leaves, but exercising exit costs housing, livelihood, accumulated memory, identity credentials, and infrastructure access. Zone 7 (Accountability & Remedy Layer) opens an investigation — but its investigators depend on the same institution's credential infrastructure, funding, and interpretive authority.

Two questions:

- Was the exit genuinely voluntary?
- Who has standing to determine that Zone 7's investigation is legitimate?

---

## 2. Where the Architecture Fails

Not at enforcement. At definition.

**The definitional failure.** "Voluntary" is defined by whoever controls the five holdings. If the institution holds housing, livelihood, memory, credentials, and infrastructure, it also controls what counts as a loss. The meaningful-exit test (ACCOUNTABILITY.md Section 6) checks the institution's own ledger against itself. That is circular legitimacy in its purest form — the constraint that defines voluntary is modifiable by the party being constrained.

**The standing failure.** Zone 7's investigators inherit the institution's credential infrastructure. Even a clean investigator's authority to rule derives from the body being ruled against. Independent verification (ACCOUNTABILITY.md's T9 pattern) fails not from corruption but from downstream standing — the witness's legitimacy is a product of the system under witness.

**The attribution failure.** Distributed attribution names every actor, and each can point to the collective definition of voluntary as what made their individual choice reasonable. Naming without an external standard of reasonableness produces a roster, not accountability.

All three failures share one root: the architecture internalizes the definition of its own success condition.

---

## 3. The Governing Principle (Candidate)

**No enforcement mechanism should possess unilateral authority to certify its own legitimacy.**

This is not a new zone. It is a constraint on how legitimacy is sourced — the same class of move as the Constitutional Kernel's existing invariant ("No authority should become the sole surviving interpreter of the legitimacy of its own decisions"), applied to the accountability layer rather than to interpretive authority.

Three operational implications:

### 3.1 Distributed attribution
Responsibility cannot disappear into a collective. Named actors retain accountability for decisions within their authority. (Extends ACCOUNTABILITY.md Section 3 and the anti-diffusion floor, Section 4.)

### 3.2 Independent verification
The body evaluating a governance failure cannot depend on the infrastructure, credentials, or interpretive authority of the body being evaluated. (Extends T9's credential-isolation pattern from witness to remedy.)

### 3.3 Non-circular legitimacy
Zone 7's legitimacy must be verifiable through constraints it cannot independently modify. The rules that define "voluntary" and the rules that check "voluntary" must be the same open specification, modifiable only through a process no single participant controls.

---

## 4. The Core Move: Custody to Attestation

The institution stops holding the thing and starts signing a claim about it. This converts each of the five holdings from an internal asset into an externally witnessed record:

| Holding | Custody model (fails) | Attestation model (survives) |
|---------|----------------------|-----------------------------|
| Housing | Lease the institution can void by definition | Portable equity claim or deposit right on an external ledger |
| Livelihood | Work history the institution controls | Attested work record signed by multiple independent parties |
| Memory | The institution's version is canonical | Hash-linked copies the departing node carries out |
| Credentials | Issued and held by the institution | W3C verifiable credentials — institution as issuer, never custodian |
| Infrastructure | Access granted and revoked at discretion | Revocable grant where revocation is a signed, attributable act subject to external review |

The pattern is uniform: the institution's signature becomes evidence rather than authority. A signature can be checked by anyone. Authority can only be checked by someone with more authority.

---

## 5. The Anchor Is a Protocol, Not an Institution

The standing problem resolves because the anchor is not a body — it is a specification. Verification runs by independent parties executing the same open rules. No single entity certifies legitimacy; the rules do, and any party can re-run the check.

This is the non-circular condition satisfied: the definition of voluntary and the verification of voluntary are the same artifact, and no participant can modify it alone. Modification requires the same consent process as the Constitutional Kernel — which is itself non-delegable.

Precedent class: Certificate Transparency (RFC 9162) append-only logs with independent monitors; Bitcoin's consensus rules as a governance specification no single miner can alter. Both are known failure modes with known attack patterns — protocol governance drift, monitor-ecosystem under-resourcing, 51% capture — rather than novel recursion.

---

## 6. What the Recursion Becomes

The recursion does not disappear. It relocates from "who watches the watcher" to "who maintains the protocol when protocol governance drifts."

That is a slower, more public failure mode: specification changes are visible, attributable, and contestable by any party running the check. It is the same class of problem Bitcoin's governance wrestles with — fork politics, rough consensus, the social layer beneath the technical one.

The honest limit, carried from ACCOUNTABILITY.md Section 10: if the external ledger or protocol itself is captured, the attestation model fails the same way the custody model does, only at a higher layer. The move buys time and visibility, not immunity. But time and visibility are what turn a captured internal investigator into a detectable public failure — and detection by independent parties is the entire point of T9.

---

## 7. Pressure-Test Against the Scenario

Re-run Section 1 with the anchor in place:

- **Was the exit voluntary?** Checked against the external attestation records for all five holdings. The institution's definition of "voluntary" is irrelevant; the protocol's definition governs, and the protocol is not the institution.
- **Who has standing?** Any independent party running the open specification. Standing derives from executing the rules, not from appointment by the institution. Zone 7's investigators still operate, but their output is one input among many — verifiable by anyone, authoritative for no one by position alone.

Both questions survive. The architecture does not, as written — but the failure is now located at a layer the spec can name, which is the precondition for fixing it.

---

## 8. Open Questions (Not Adopted)

1. **Minimum viable external ledger.** What infrastructure carries the attestation records when the system is small — five nodes, one dissenter? Certificate Transparency assumes a global monitor ecosystem. Zone 7's may be one person with a hash and a public URL. The gap is real.
2. **Protocol fork politics.** If the specification splits, which fork defines voluntary? This is the governance-of-governance problem relocated, not solved.
3. **Transition cost.** Moving from custody to attestation is itself a governance change — who consents to it, and can the institution being constrained veto the constraint's installation?
4. **Agent vs human nodes.** An agent's credentials are configuration; an agent's "exit" is a process termination. The five-holding test needs an agent-layer translation before it is load-bearing.

---

## 9. Relationship to Existing Documents

- Does not modify SPEC.md Locked Baseline Dec 12, 2026. Research artifact per the preservation rule in ZONE-7-EVIDENCE-DECISION-REPORT.md Section 3.2.
- Extends ACCOUNTABILITY.md Section 11's open question with a fourth candidate approach: protocol-as-anchor, complementing (not replacing) external arbitration pool, threshold attribution, and cryptographic commitment.
- Consistent with the Model B kernel-property decision: the non-circular-legitimacy principle is proposed as a kernel invariant, not a seventh zone.
- The meaningful-exit test (ACCOUNTABILITY.md Section 6) is reframed from internal check to external attestation, which is the pressure-test response to Stage 3 Gate 3 in the evidence report.

---

## 10. Design Principle Affirmed

Discover whether the existing architecture can survive its own failure conditions before expanding its jurisdiction. The answer here is: not as written, but the failure is nameable, locatable, and the repair path runs through attestation rather than through another layer of authority. That is a better position than the one the recursion started in.
