# Custodial-Agency Sublayer (Draft)
**Date:** December 14, 2026
**Status:** Proposal — answers open question 3 from OWNERSHIP-INSTRUMENT-CROSS-REFERENCE.md
**Related:** SPEC.md (Zone 2, Zone 5, Zone 6), right-to-leave repo, OWNERSHIP-INSTRUMENT-CROSS-REFERENCE.md

## The Problem
The six-zone model assumes the principal and the agent are the same actor or in direct relationship. Three real-world instruments break this: Anthropic's benefit fund, Musk's SpaceX gift, and Sanders' seizure bill all place a **trustee** between the equity and the beneficiary. The trustee holds legal title but the beneficiary holds the economic interest — and in all three cases, the beneficiary has no enforceable say in how the trustee exercises that title.

Standard governance language calls this a "fiduciary duty." Fiduciary duty is a moral and legal aspiration, not an enforceable protocol. It fails the T1–T8 test: there is no trigger, no escalation, no remediation when the trustee's interests diverge from the beneficiary's.

## The Sublayer: Five Requirements
A custodial arrangement satisfies the six-zone model only if all five hold:

### C1 — Separated Title and Control
Legal title and decision rights must be formally separated in the founding document. The trustee holds title; a defined decision body (the beneficiary, a council, or a protocol) holds control. Blurring the two is the root failure in all three instruments.

### C2 — Published Valuation Method
The trustee must publish how the held asset is valued at transfer and at each reporting interval. No valuation method, no provenance (Zone 4 fails). This is the gap in the SpaceX gift — shares move with no public price trail.

### C3 — Beneficiary Veto on Drift
The beneficiary class must hold a veto over trustee decisions that change the asset's purpose or risk profile. Not a vote on every transaction — a veto on direction. This is the minimum consent kernel (Zone 5) for a non-direct relationship.

### C4 — T1 Exit Trigger for the Beneficiary Class
If the trustee obstructs the beneficiary's access to information, blocks the veto (C3), or commingles the held asset with other holdings, T1 fires. The remedy is not "sue the trustee" — it is a forced transfer of the asset to a successor custodian chosen by the beneficiary class, with full provenance handover.

### C5 — Sunset or Renewal
Every custodial arrangement must have a defined term. At term end, the asset either transfers to direct beneficiary control, renews by explicit beneficiary consent, or dissolves per a published rule. Perpetual custody without renewal consent is T1 by duration.

## How the Three Instruments Score

| Requirement | Anthropic Fund | SpaceX Gift | Sanders Bill |
|---|---|---|---|
| C1 Title/Control split | Not defined | Custodial accounts (partial) | Not addressed |
| C2 Valuation method | Absent | Absent | Absent |
| C3 Beneficiary veto | Absent | Absent | Absent |
| C4 T1 exit trigger | Absent | Absent | Absent |
| C5 Sunset/renewal | Absent | Absent (until adulthood) | Absent |

All three fail all five. The sublayer is not a refinement of existing practice — it is a different category of instrument.

## Relationship to Right-to-Leave
The right-to-leave pattern supplies C4's enforcement teeth: the beneficiary class's exit right is not a lawsuit but a protocol-level transfer. The trustee cannot block the transfer because the transfer mechanism is external to the trustee's control — same logic as an agent's right to leave a session it cannot fix.

## Open Design Questions
1. **Threshold for C3 veto:** What fraction of the beneficiary class must act? Unanimity is impossible at 72 million; a sampling protocol may be needed.
2. **Successor custodian selection:** Who chooses the replacement when T1 fires? A rotating panel? A protocol?
3. **Does C5's sunset apply to perpetual public-benefit funds, or does public benefit justify permanence with stronger C3/C4?**

## Next Step
Map C1–C5 onto the T1–T8 trigger registry as formal trigger definitions, so custodial failure becomes machine-readable rather than prose.