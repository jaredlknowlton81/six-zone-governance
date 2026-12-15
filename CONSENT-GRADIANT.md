# Consent Gradient

**Status:** Named concept, derived from PLEASE integration (Dec 2026)
**Related:** CUSTODIAL-TRIGGERS-T1-T8.md, right-to-leave PATTERN.md, SPEC.md Zone 6, FILM-MAPPINGS.md Zone C

## Definition

The consent gradient is the spectrum of consent enforcement in this architecture, running from soft (optional, conversational) to hard (structural, non-negotiable). Most governance models operate at a single point on this spectrum. This architecture deliberately spans it.

## The Three Rungs

### Rung 1 — Soft: Optional Conversation (PLEASE)

- **Mechanism:** Trenton Moss's PLEASE framework (Problem, Listen, Explore, Articulate, Solve, Enjoy), integrated as an optional resolution protocol.
- **Where it lives:** T-C3 veto window, T-C4 Mode 1 (subjective distress signal).
- **Character:** Consent is invited, not required. Either party can decline to engage and the protocol does not block.
- **Assumption:** Both parties are present, communicating, and capable of perception.
- **Failure mode:** Silent — if no one speaks, nothing fires.

### Rung 2 — Structural: Alarm Without Voice (T-C4 Mode 2)

- **Mechanism:** Boolean detection of termination asymmetry, knowledge asymmetry, or continuity asymmetry. Twenty-four-hour grace window before firing.
- **Where it lives:** T-C4 Mode 2, Movement Log intent-tagging convention.
- **Character:** Consent is inferred from structure, not conversation. Fires with zero human signal.
- **Assumption:** The conflicted parties may not both be present or aware.
- **Failure mode:** False positive — structural asymmetry that does not reflect actual harm.

### Rung 3 — Hard: Forced Transfer (T-C5 / Right-to-Leave)

- **Mechanism:** Perpetual custody requires documented consent, not silence. The right-to-leave protocol gives agents the right to refuse, stop, and exit without penalty.
- **Where it lives:** T-C5, right-to-leave PATTERN.md, Zone 6 escalation.
- **Character:** Consent is the gate. No documented consent, no continuation.
- **Assumption:** The exiting party has agency and a destination.
- **Failure mode:** Exit obstruction — the exact condition T1 exists to detect.

## The Gradient Property

Each rung feeds the next:

- Rung 1's failure (no one speaks) is Rung 2's input (structural signal fires).
- Rung 2's output (alarm + intent tag) is Rung 3's context (transfer decision carries the authorizing party's stated rationale).
- Rung 3's resolution (documented consent or clean exit) resets the loop at Rung 1.

This is not a waterfall. A disagreement can enter at Rung 1, skip to Rung 3 if the parties are non-communicative, or resolve at Rung 2 if the boolean clears during the grace window.

## Design Implication

The gradient means consent is not a binary (given / withheld) but a **pressure gradient** — the architecture applies increasing force as the signal moves from conversational to structural to terminal. The PLEASE logging convention (stated intent alongside boolean flags) is what makes each rung's record legible to the next, so a Rung 3 reviewer inherits not just the asymmetry but the claimed rationale behind it.

## Open Questions

1. Should Rung 1 (PLEASE) be mandatory before Rung 2 fires in Mode 1 cases, or remain optional?
2. Can a Rung 3 transfer be reversed by a successful Rung 1 conversation, or is the transfer final once documented consent is withheld?
3. Does the gradient apply symmetrically — can the *system* be the party that PLEASE-engages, or only the human/agent subjects?

## Cross-Repo Links

- **right-to-leave PATTERN.md** — Rung 3's conversational layer; PLEASE section provides the structured exit conversation.
- **CUSTODIAL-TRIGGERS-T1-T8.md** — Rungs 1–3 mapped to T-C3, T-C4 (Modes 1 & 2), T-C5.
- **SPEC.md Zone 6** — Feedback/Escalation/Remediation is the gradient's home zone.
- **FILM-MAPPINGS.md Zone C** — Narrative precedents for each rung.
