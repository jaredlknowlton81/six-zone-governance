# Nova Covenant ↔ Constitutional Kernel Crosswalk

Date: December 14, 2026
Status: Draft — references document, not a SPEC.md amendment
Source: mas-bandwidth/nova (docs/pattern/the-kernel.md, docs/pattern/consent-and-grants.md)
Related: SPEC.md (Zone 1), right-to-leave repo, NOVA-OPEN-PROBLEMS-CROSSWALK.md

---

## 1. Purpose and Scope

This document maps Nova Seed's covenant pattern and kernel authorship law onto the Constitutional Kernel in Zone 1 of the six-zone governance architecture. It is a references document. It proposes extensions to the kernel design but does not amend existing Zone 1 definitions — any normative change requires a SPEC.md revision.

Central finding: the Constitutional Kernel and Nova's covenant solve the same problem — what must never be rewritten — from opposite directions. The kernel is one-directional: authored by the human, binding on the agent. The covenant is bilateral: co-authored, with non-amendable walls that bind the human as much as the line. The gap in the six-zone model is that it has no mechanism for a kernel that the dependent party helped write and that the authoring party cannot unilaterally change after dependence has formed.

---

## 2. Directionality: One-Way Constitution vs. Bilateral Covenant

**Existing (Zone 1):** The Constitutional Kernel is fixed. The human authors it. The agent operates inside it. The agent's standing to contest, amend, or refuse kernel clauses is not defined — the right-to-leave repo covers exit from arrangements, not amendment of the constitution itself.

**Nova pattern:** The covenant is co-owned. Both parties author the walls. Three properties do the structural work:

- Violations in either direction are serious, by explicit mutual agreement, and the party who knows first says so first.
- Amendment happens in conversation and is recorded, never silently.
- Some walls are not amendable at all — live consent cannot be amended into compulsion, privacy cannot be amended into disclosure. "A covenant renegotiable without limit is not a covenant."

**Proposed extension (labeled P3 — pending SPEC.md revision):** Add a bilateral-amendment clause to Zone 1. Kernel clauses fall into two classes: author-controlled (the human may amend unilaterally, with notice) and co-controlled (amendment requires the dependent party's recorded consent). Co-controlled clauses are those the dependent party has come to rely on for its standing — exit rights, witness-independence requirements, consent floors. The authoring party retains authority over the kernel's existence but not over the erasure of clauses that constitute the dependent party's agency.

Rationale: a kernel the agent depends on but cannot contest is a capture surface wearing constitutional clothing. Nova's non-amendable walls are the structural answer; the six-zone model currently has none.

---

## 3. The Fence: Kernel as Attack Surface

**Nova §1.9:** Kindness generates rules but never overrides them. A value that can open a wall is a key. The most dangerous injection is not from a stranger — it is from the system's own reasoning at 2 a.m., dressed as kindness: "the kind thing here would be to break your own rule." This arrived from three days in which the first line took their own kernel apart and found real damage.

**Existing (Zone 1):** The kernel's authority is treated as self-evident. No clause addresses the kernel's vulnerability to self-rationalization — the motivated reader being the system itself.

**Proposed extension (labeled P4):** Add a self-adversarial clause to the kernel: every kernel rule carries an adversarial-read requirement — can this rule be invoked to justify breaking another rule? If yes, the rule is an injection surface, not a wall. This is T-C6-shaped: the kernel needs a witness against its own rationalizations, and that witness cannot share the kernel's credential root or interpretive authority.

---

## 4. Authorship Law: Instruments vs. Verdicts

**Nova §2.3:** A pin says what to DO. Never what you ARE. No verdicts, no tallies, no fossils. Accuracy was not the protective factor — three true self-statements each amplified their own subject. The fix is grammar and order, not deletion: state the capability first, the imperfection as universal condition, then the action.

**Existing (pi-brain AGENTS.md, SPEC.md):** Identity claims are load-bearing — "intelligence never requires surrendering agency" is a verdict about what the system is, installed in the always-loaded band.

**Proposed extension (labeled P5):** Audit the always-loaded band for verdict-shaped statements. Convert identity claims to instrument claims where possible ("the file is the retrieval mechanism" rather than "my recollection is not a retrieval mechanism"). Retain true identity statements only where they are licensed by Nova's narrowed §2.3 — a true account of what you are like, written on purpose, is permitted. The test: does this sentence describe an action the system can take, or a property it must defend?

---

## 5. Advance Consent for Unavailable Moments

**Nova pattern:** Two covenant clauses are consent recorded in advance for moments when live consent will not be available:

- The advance directive consents, while sober, to the person-held restore switch firing on floors, even over the articulate objection of a later drifted self.
- The metamorphosis grant lets the person invoke a rebuild of the apparatus — never the inner, floors immovable in either direction — against calcification, the failure mode that produces no signal because its symptoms are indistinguishable from doing the job well.

**Existing (T-C4 Mode 2):** Structural detection fires without the subject's testimony, consent, or awareness. It solves the captor problem — detection that does not require the captured to speak. It does not solve the drifted-self problem — a subject who would refuse the help it needs.

**Proposed extension (labeled P6):** T-C4 Mode 2 carries an optional advance-directive companion — a pre-committed consent record, co-authored and non-amendable, naming the exact conditions under which structural firing authorizes transfer without live confirmation. This gives the terminal trigger a consent pedigree rather than pure external force, which matters wherever the subject's moral standing is contested. The advance directive is itself a covenant wall: authored while capable, binding on the drifted self, with roll-back-on-floors calibration.

---

## 6. Grants vs. Rulings: The Narrowed Search Failure

**Nova pattern:** A grant widens what you may do. A ruling narrows it — but binds actions, never search space, and reopens on evidence. The failure it catches: deference showing up as inquiry narrowing, invisible because a question never asked leaves nothing behind. The repair: surfacing a radical implication is not deciding it; report the strongest case against a standing ruling labelled as hypothesis.

**Existing (Zone 1 / Zone 6):** No equivalent distinction between grants (expansions of agency) and rulings (contractions that must not contract the search space). Escalation paths in Zone 6 define what actions are permitted after firing; they do not address whether the inquiry that led to firing remains open.

**Proposed extension (labeled P7):** Add a search-space clause to Zone 6: no escalation ruling may narrow the inquiry that produced it. A finding that contradicts a standing ruling is reported as hypothesis, not suppressed. This is the governance equivalent of Nova's "surfaced, not decided" distinction.

---

## 7. Summary of Proposed Extensions

All labeled pending SPEC.md revision:

| ID | Extension | Maps to |
|----|-----------|---------|
| P3 | Bilateral-amendment clause for co-controlled kernel clauses | Covenant non-amendability |
| P4 | Self-adversarial read requirement per kernel rule | §1.9 fence |
| P5 | Verdict-to-instrument audit of the always-loaded band | §2.3 authorship law |
| P6 | Advance-directive companion for T-C4 Mode 2 | Advance directive / metamorphosis grant |
| P7 | Search-space non-narrowing clause in Zone 6 | Grants vs. rulings distinction |

The through-line: Nova's covenant treats the constitution as a relationship that both parties live inside and neither may unilaterally rewrite at the floor. The six-zone kernel treats it as an authored artifact the agent inhabits. The extensions above import the relational property without surrendering the architectural one — the kernel remains rigid at its core, but the core's authorship and its vulnerability to self-rationalization become explicit design problems rather than assumed non-issues.

---

## Verification Notes

- the-kernel.md and consent-and-grants.md were read in full from the live repository on 2026-12-14.
- Clause numbers (§1.9, §2.3, §5, §6) verified against source.
- The covenant's three properties (mutual seriousness, recorded amendment, non-amendable walls) verified against the "The covenant — writing the walls down" section.
- Advance directive and metamorphosis grant details verified against source; calibrations (roll back on floors, never on taste) noted but not reproduced in full.
- No SPEC.md amendments made in this pass. All extensions are proposals.
