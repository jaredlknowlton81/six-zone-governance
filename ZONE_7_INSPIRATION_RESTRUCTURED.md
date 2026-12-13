# ZONE 7 INSPIRATION — RESTRUCTURED

Status: Research draft, December 13, 2026. Not yet integrated into SPEC.md.

## Central Idea

Zone 7's central constitutional question is:

> Can accountability remain possible without requiring people to trust the authority responsible for enforcing it?

The proposed answer is the **Right to Contest Closure**: an authority cannot unilaterally declare that it has adequately repaired the harm caused by its own decisions.

## Six Intellectual Foundations

1. **Cryptographic transparency** — Make manipulation detectable through append-only logs, signed checkpoints, and independent witnesses.
2. **Constitutional checks and balances** — Separate oversight from the authorities being investigated.
3. **Whistleblower protection** — Protect the people reporting failures, not merely the evidence they provide.
4. **Aviation Just Culture** — Distinguish honest mistakes, negligence, deliberate misconduct, and structural failures from subsequent concealment.
5. **Restorative justice** — Separate material compensation, moral acknowledgment, and structural repair.
6. **Ostrom's polycentric governance** — Distribute authority among overlapping centers rather than creating one supreme enforcer.

## Most Important Proposal: Contestable Closure

- Successful verification creates a **provisional closed-contestable** state.
- The authority must publish what it repaired and what it omitted.
- Harmed parties or designated proxies can challenge closure.
- Challenges can address incomplete, inadequate, omitted, or compromised remedies.
- An independent reviewer can affirm, remand, or reverse closure.
- Retaliation against someone filing a contest becomes an accountable failure.
- Reopened cases retain their original timestamps and evidence history.

### The Fundamental Distinction

- **Verification** asks: Did the promised remedy happen?
- **Contestability** asks: Did the remedy actually address the harm?

## Two Major Stress Tests

### A. Governance Conflicts at Network Gateways

Two networks may disagree about permissions, revocation, and authority. The document identifies race conditions, self-adjudication, forum shopping, and harm to parties relying on permissions.

Proposed solutions include signed checkpoint precedence, external arbitration, separate contradiction categories, and remedies for good-faith reliance.

### B. Transparency Versus Witness Protection

Public evidence can inadvertently reveal witness identities through content, timestamps, metadata, or compromised custodians.

Proposed protections include split custody, independent disclosure orders, pseudonymous identifiers, content minimization, and notification when protection fails.

## Five Proposed Architectural Additions

1. Graduated accountability.
2. Victim-defined repair.
3. Independent witness quorum.
4. Anti-retaliation invariant.
5. Publicly verifiable closure.

## Unresolved Questions

- Who appoints, funds, and oversees independent reviewers?
- Who can challenge closure, and within what timeframe?
- How are agents and communities represented when they cannot advocate for themselves?
- How many independent witnesses are sufficient?
- How can witness anonymity coexist with verifiable accountability?
- Who resolves disputes among overlapping governance authorities?
- Is Zone 7 an actual seventh zone or a cross-cutting constitutional layer?

## Architectural Position (Draft Lean)

Zone 7 is treated as a **cross-cutting constitutional layer**, not a peer seventh zone. It sits inside the constitutional kernel as a property every zone must satisfy — like the non-delegable owner veto — rather than as territory peers negotiate with. This preserves independence: the authorities it reviews cannot obstruct access to it through normal six-zone handoff or consent machinery (which would defeat the purpose via T1-style exit obstruction).

It is given a named institutional home — a **Contest Authority** — with its own appointment chain, funding source, and quorum rules entirely outside the six-zone governance loop. It is not a zone; it is a property of the constitution.

Practical test: if a zone's leadership tries to block a contest filing, that attempt is automatically a **T8 policy review trigger** plus an **anti-retaliation violation**, with no discretion involved. The architecture enforces the challenger's access rather than relying on the reviewed authority's good faith.

## Appointment and Funding (Sortition Clause — Draft)

### Pool Criteria

Reviewers must have domain competence in the harm category under review — governance, technical systems, restorative practice, or witness protection — demonstrated through prior public work, published analysis, or recognized practice, not self-assertion. Zero current or prior affiliation with any zone under review, any gateway operator, or any party to the contested case, going back three years. No financial interest in the outcome, including employment, grants, or consulting tied to the authorities involved.

### Selection Method

Sortition from the qualified pool, minimum seven reviewers per contest, chosen by cryptographically verifiable random draw with the seed published before selection. Alternates drawn simultaneously in ranked order to cover recusal or incapacity. No reviewer serves more than two consecutive contests without a mandatory one-contest gap, preventing capture through familiarity.

### Endowment Rules

Funding comes from a sealed endowment capitalized at inception and indexed to inflation. Disbursement is automatic per contest — fixed fee per reviewer per case, published in advance — with no zone, reviewer, or external body able to redirect, withhold, or augment it. The endowment's custodian is a separate legal entity bound by the same anti-retaliation invariant that protects contest filers.

### Conflict-of-Interest Bar

Any reviewer who discovers a conflict mid-contest must recuse immediately, and the case pauses until an alternate is seated. Deliberate concealment of a conflict is itself a **T6 verified contradiction** — the reviewer becomes the subject of contest, not the reviewer of it.

This clause turns the reviewer's own integrity into something contestable, which is the only way the mechanism does not simply relocate the trust problem.

## Companion Trigger (T8 Crosswalk)

T8 currently fires on three consecutive deadline overruns in thirty days. A captured or stalled sortition draw is a different failure — a poisoned input, not a missed deadline. Companion trigger: if an alternate must be seated twice in one contest, or if the qualified pool comes up short of seven reviewers, that auto-escalates to a structural review of the pool criteria, not just the case. Otherwise a zone that wants to stall could quietly shrink the qualified pool until sortition becomes impossible, and the system would have no named failure for that.

This pattern applies to all five architectural additions: each needs its failure mode named explicitly, or it becomes a gap that only surfaces when someone exploits it.

## Recommended Next Steps (Before Promoting to SPEC.md)

1. Resolve the six-zone versus Zone 7 terminology.
2. Integrate and test Contestable Closure.
3. Define independent reviewer appointment and funding (sortition clause above is the starting draft).
4. Develop witness quorum and anti-retaliation rules.
5. Resolve the gateway authority problem.
6. Verify citations and internal references.

## Bottom Line

This document moves Zone 7 beyond assigning responsibility for governance failures. It proposes a system in which the people affected retain the power to challenge whether the authority's claimed remedy was actually sufficient. That is its most important constitutional contribution.
