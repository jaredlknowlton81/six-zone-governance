# Gavel-Witness — Constitutional Function Definition
## Zone 7 Amendment (December 15, 2026)
## Status: Adopted into draft. Pending baseline integration.

**Origin:** Closed from open thread #1 (Dec 15, 2026). Defines the witness function required by Zone 7's recursion invariant: no authority judges its own enforcement.

---

## 1. What the Gavel-Witness Is

A constitutional function, not a person or a fixed role. It is the independent attestation gate that stands between attribution and provisional closure. Its existence is required by the recursion invariant — the accountability layer cannot certify its own compliance.

Permitted implementations (any one qualifies if it meets Section 2):
- Human witness
- Agent witness
- Rotating role (pool of eligible attestors cycling per case)

The implementation is swappable. The function is not.

## 2. Minimum Requirements

1. **Cannot be the enforcing party.** The witness never exercises the authority whose compliance it attests.
2. **Cannot be the hosting community acting alone.** Sole-community attestation is structurally disallowed.
3. **Must inspect evidence of Minimum Exit Floor compliance** (for unfunded nodes) or full Meaningful-Exit Test compliance (for resourced nodes) before attesting.
4. **Must disclose conflicts of interest** in the attestation record. Undisclosed conflict voids the attestation.
5. **Must issue an attributable attestation** — named witness, evidence inspected, conflicts declared, ruling stated, timestamp, hash-linked to the movement log.
6. **Must be replaceable if independence is compromised.** Substitution is itself attributable and contestable.

## 3. Authority

**Blocking authority over provisional closure.** The witness's attestation is a prerequisite for provisional closure, not a declaration that the case is morally resolved. Without attestation, closure cannot proceed — the case remains in detected/attributed/remedy-pending state.

The witness does **not** own final judgment. It owns the power to prevent an unsupported judgment from becoming provisionally closed.

## 4. The Block Is Contestable

A witness block is not final. It routes through **T10 — Witness Overreach** (see CUSTODIAL-TRIGGERS-T1-T10.md). This preserves the recursion invariant at the gate itself: the community cannot close without the witness, and the witness cannot block forever without being challenged.

During a disputed block, the system sits in a frozen state: detected, attributed, remedy pending, contest open, witness holding the gate. This is not failure — it is the system refusing to pretend resolution. Most governance architectures would call this a bug. This architecture calls it honesty.

## 5. Attestation Format

```
witness_id: <named, attributable>
case_id: <movement-log hash>
evidence_inspected: <list of records reviewed>
conflicts_declared: <none | list>
ruling: <ATTESTED | BLOCKED>
ruling_rationale: <one to three sentences>
timestamp: <ISO 8601>
hash: <attestation hash-linked to movement log>
```

## 6. Substitution Protocol

Triggered when:
- A conflict of interest is disclosed or discovered
- Independence is compromised (shared infrastructure, shared credential root, shared write channel with the enforcing party)
- The witness fails to attest within the remedy deadline window

Substitution requires: a new eligible witness meeting Section 2, an attributable record of why the prior witness was replaced, and contestability of the replacement itself through T10.

## 7. Second Duty — Funding Classification

The witness function (or a designated classifier meeting the same independence bar) holds co-authority over funding classification. The hosting community proposes; the independent function disposes. See ZONE-7-FUNDING-CLASSIFICATION.md.

## 8. Open for Prototype Evaluation

- Whether a single witness per case or N-of-M threshold attestation scales better under load
- Whether the 24-hour structural grace window (T-C4 Mode 2) should apply to witness substitution
- Social tolerance for the frozen state between block and contest resolution — not draftable, tested in first live deployment
