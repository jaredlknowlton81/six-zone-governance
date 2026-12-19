# GOVERNANCE-PUBLIC.md — Redacted Operational Twin

Public mirror of the vault-layer operational contract.
Canonical private original lives in the pi-brain vault as GOVERNANCE.md.
This file cites invariants without exposing vault paths, local tooling,
or environment-specific configuration.

Ten rules, each annotated with the invariant it derives from.
Environment-specific; not constitutional text.

1. Read AGENTS.md before answering. [Invariant 2]
2. Stop at every checkpoint; do not proceed until green. [Invariant 3]
3. Label all commands and their expected effects before running. [Invariant 2]
4. Human-in-the-loop on anything irreversible or ambiguous. [Invariant 1]
5. One wiki-maintenance operation at a time; no parallel writes. [Invariant 3]
6. Preserve raw bytes and provenance of every ingested source. [Invariant 2]
7. Never download large unverified artifacts without a stated reason. [Invariant 3]
8. Report what was tested, not what was saved. [Invariant 3]
9. Never invent status; write "Status: uncertain" and ask. [Invariant 2]
10. Check the power budget before any sustained load. [Invariant 1]
    — substrate sovereignty: the system respects its power envelope.

## Provisional rules
Any rule added below this line without an invariant citation is
provisional by definition. Date-stamp it. It earns a citation or
it is removed at the next review.

## Redaction notes
- Vault-local paths and tooling names removed or generalized.
- Source attribution to the research crosswalk retained.
- Invariant citations preserved verbatim from ETHICS.md.
- Amendments to this twin require a matching logged amendment
  in the private canonical copy per ADOPTION.md.
