# Zone 7 Human Witness Protocol
## Housing and Livelihood Attestation Layer (December 20, 2026)
## Status: Draft. Companion to ZONE-7-EXIT-REMEDY-PATHWAY.md

---

## 1. The Gap

The Meaningful-Exit Test's five holdings are machine-verifiable except two: **housing** and **livelihood**. Everything else — memory continuity, identity credentials, infrastructure access — reduces to records, permissions, and access logs. Housing and livelihood require a judgment about the quality and security of a person's material conditions, and no schema can make that judgment for them.

A bad-faith operator can therefore stall an exit indefinitely by contesting these two holdings on subjective grounds while the other three pass cleanly. This protocol closes that stall path.

---

## 2. The Witness Function

One named human per holding. Not the system, not the community that authorized the experiment, not funded by it.

### Independence Requirements

1. The witness cannot be a member of the authorizing community.
2. The witness cannot receive funding from the experiment or its parent system.
3. The witness cannot have a prior advisory or governance role in the case under review.
4. Either party may raise a conflict-of-interest challenge; a sustained challenge triggers mandatory substitution.
5. Substitution follows the same independence requirements — no recycling of compromised witnesses.
6. The witness's own conduct is contestable via the Gavel-witness function (T10), preventing the witness from becoming an unaccountable gate.

### Attestation Content

**Housing witness** attests to: safe, adequate, secure tenure. The attestation must name the tenure type — ownership, lease, license, or informal arrangement — because a promise of housing is not housing.

**Livelihood witness** attests to: stable income or dignified work with a path to resilience, not merely a paycheck that evaporates the week after exit.

---

## 3. The Three Questions

Identical for both holdings:

1. **Reversibility** — Can the system unilaterally take away what was attested?
2. **Control** — Does the person control the asset, or only hold temporary access to it?
3. **Correctability** — Can an inaccurate record of what happened be corrected after departure?

Any "no" fails the invariant test. The exit does not close; it escalates to Zone Eight.

---

## 4. The Sealed Record

A single signed record per holding containing:

- Witness identity and independence attestation
- Timestamp of attestation
- Tenure type (housing) or income structure (livelihood)
- Answers to the three questions with brief rationale
- Hash of supporting evidence bundle

The record is sealed to the external log (S3 Object Lock or DarkMatter proof bundle) so it cannot be quietly edited after the fact. The seal is the dependency the vault cannot internalize — see ZONE-7-EXIT-REMEDY-PATHWAY.md Section 7.

---

## 5. Minimum Viable Human Layer

- Two witnesses (one per holding)
- Six attestations (three questions each)
- One sealed record per holding
- Mandatory substitution on sustained conflict challenge
- Gavel-witness contestability of the witness function itself

---

## 6. Cross-References

- `six-zone-governance/ZONE-7-EXIT-REMEDY-PATHWAY.md`
- `six-zone-governance/THREE-INVARIANTS.md`
- `right-to-leave/UNFUNDED-NODE-EXIT-PROTOCOL.md`
- `right-to-leave/MEANINGFUL-EXIT-BRIDGE.md`
