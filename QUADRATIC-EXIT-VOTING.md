# Quadratic Exit Voting — T-C4 Class-Level Exit

## Problem

T-C4 (exit obstruction) is marked terminal: a single firing forces asset transfer with no trustee appeal. At individual scale this works. At 72 million beneficiaries, individual exit is statistically meaningless — one beneficiary pulling out does not move the fund. What scales is **class-level exit**: a threshold percentage of beneficiaries triggering transfer together.

Class-level exit converts T-C4 from an individual right into a collective action problem. Collective action at nation-scale beneficiary counts is where governance usually collapses. This file specifies the voting rule and names the identity constraint it depends on.

## Rule: Quadratic Voting on Exit Trigger

- Each verified beneficiary receives an allocation of voice credits.
- Casting `n` votes on the exit question costs `n²` credits.
- Moderate, broad concern outweighs extreme, narrow positions: a million beneficiaries with moderate concern cannot be steamrolled by a thousand with extreme positions, and no single bloc captures the trigger.
- The exit threshold is expressed as a **quadratic vote share**, not a headcount: exit fires when quadratic vote share for exit exceeds a defined supermajority (default 60% of cast quadratic weight, configurable per instrument).
- Trustee votes, if any, are capped at a minority weight (default 10%) so the trustee cannot block or force the trigger alone.

## Mapping to Six-Zone Model

- **Zone 5 (Local Governance & Consent)**: quadratic voting is the consent rule underneath T-C4's firing condition. It is the mechanism that makes "class-level exit" enforceable rather than aspirational.
- **Zone 1 (Constitutional Kernel)**: the quadratic rule itself, the threshold, and the trustee weight cap are constitutional parameters — amendable only through the kernel's amendment process, not by trustee fiat.
- **Zone 2 (Local Sovereignty)**: beneficiaries retain sovereignty over their own vote allocation; no external actor can reassign or confiscate credits.
- **Zone 4 (Movement Log & Provenance)**: every vote cast, every credit spent, and the resulting quadratic tally are logged with timestamps. The tally is recomputable from the log.
- **Zone 6 (Feedback/Escalation/Remediation)**: T-C4 remains the terminal trigger; quadratic voting determines whether it fires. T-C1 (valuation blackout) and T-C2 (veto override) can still cascade into T-C4 per the cross-trigger chain in CUSTODIAL-TRIGGERS-T1-T8.md.
- **Zone 3 (Cross-Network Interoperability)**: untested. Quadratic exit voting has not been specified across organizational boundaries (e.g., multi-institutional funds spanning Edge City V2 partners).

## The Identity Constraint

Quadratic voting assumes unique, verified beneficiaries. At 72 million minors, verification without a registry that becomes surveillance infrastructure is an open problem — effectively **proof-of-personhood for minors**, unsolved at scale by any deployed system.

Requirements for an acceptable identity layer:

1. **Uniqueness**: one beneficiary, one credit allocation. No Sybil multiplication.
2. **Privacy**: the registry proves uniqueness without exposing identity, location, or association graphs to the trustee or to other beneficiaries.
3. **Non-custodial**: beneficiaries (or their guardians) control their own credentials; the trustee cannot revoke or reissue them.
4. **Revocability on majority**: if the identity layer itself is captured or drifts, beneficiaries can vote to replace it — the identity system must not be the thing that cannot be exited.
5. **Minor-safe**: designed for beneficiaries who cannot legally consent, with guardian delegation that itself expires or converts at adulthood.

No deployed system satisfies all five. Closest partial approaches (zero-knowledge identity proofs, social-graph uniqueness) each fail at least one requirement at this scale.

## Open Questions

1. Does the quadratic threshold apply per-instrument or globally across a multi-asset custodial structure?
2. Should guardian votes carry reduced weight relative to adult beneficiary votes, and if so, by what decay schedule?
3. Can Zone 3 interoperability extend quadratic exit voting across jurisdictional boundaries without a shared identity layer — or does cross-border exit require a separate mutual-recognition protocol?

## Relation to Prior Files

- CUSTODIAL-AGENCY-SUBLAYER.md: C4 (T1 exit trigger for beneficiary class) is the trigger this file operationalizes.
- CUSTODIAL-TRIGGERS-T1-T8.md: T-C4 terminal classification stands; this file supplies the voting condition under which it fires.
- right-to-leave repo: the transfer mechanism sits outside trustee control (C4's core property); quadratic voting decides when it activates.
