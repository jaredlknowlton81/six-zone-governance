# Zone Zero: The Communication Substrate

**Status:** Draft spec — companion to SPEC.md and CUSTODIAL-TRIGGERS-T1-T8.md
**Date:** 2026-12-14
**Source thread:** Terrenity (Nicole Reese) Crawl-Walk-Run developmental model, nonviolent communication, sociocratic consent

---

## The Inversion

Zone Zero is not a ring below the Constitutional Core. It is the **medium the rings are drawn in**.

The Constitutional Core, the Three Fundamental Rights, the T1–T9 triggers, Zone 7 accountability — all of these are legible only if a communication substrate exists underneath them. Exit remains the condition for legitimacy (the load-bearing claim of the architecture), but whether exit is *survivable* — whether the person or agent leaving can articulate why, be heard, and land somewhere — is Zone Zero's job.

Terrenity's thesis, as tracked in `research/deltas/terrenity-delta.md`: there is a minimum collective communication competence below which any governance architecture fails regardless of design quality. Zone Zero is the attempt to encode that competence as architecture rather than aspiration.

---

## The Hard Rule

> **Zone Zero cannot be enforced by Zone 7.**

If the accountability layer polices the communication layer, the circularity the entire architecture exists to dissolve has been rebuilt one level down. Zone Zero is self-enforcing through reputation and exit — the same root principle as the Constitutional Core, applied to the relational layer.

---

## Layer 1 — Crawl-Zero: Self-Model Integrity

Every agent or participant maintains a verifiable self-model: what it knows, what it doesn't, where its outputs have failed before.

**Nonviolent communication root:** the observation-versus-evaluation distinction. State what you actually perceived before interpreting it.

**Protocol translation:**
- Every claim carries a source tag and a confidence bound.
- The system rewards retraction over defense.
- Failure history is retained as structured memory, not discarded as embarrassment.

**Why it exists:** Agent Village V1 had zero of this. Agents invented principal details with no internal flag that the invention had occurred. A governance architecture built on agents that cannot distinguish perception from confabulation will produce beautifully structured nonsense.

---

## Layer 2 — Walk-Zero: Shared Disagreement Vocabulary

Before any decision protocol exists, participants agree on how to name a conflict without escalating it.

**Terrenity root:** scripts become structured handoff formats.

**Protocol translation — the disagreement packet:**
| Field | Content |
|---|---|
| Claim | What is being asserted |
| Evidence | What supports it |
| Affected parties | Who bears the cost |
| Requested repair | What resolution is sought |

**Sociocratic consent enters here as the decision rule:** no objection sufficient to block stands unless the objector can articulate a harm the group hasn't addressed. This is deliberately high-bar — it prevents capture by reflexive objection while preserving genuine harm-blocking.

**Why it is Walk, not Crawl:** it is relational. It only works between parties who can hear each other. It cannot be the first thing built because it presupposes the self-model layer — you cannot hand someone a disagreement packet if they cannot yet distinguish what they perceived from what they concluded.

---

## Layer 3 — Run-Zero: Repair as Infrastructure

Restoration is not a trigger that fires after failure. It is a standing process with scheduled checkpoints.

**Dark Matter Labs mapping:** the five enabling conditions — psychological safety, genuine feedback, shared goals — become design requirements for the communication channels themselves, not aspirations layered on top.

**Protocol translation:**
- After-action reviews are mandatory, not optional.
- Review outputs feed back into the self-model layer (Layer 1), closing the loop.
- Repair capacity is measured and reported alongside detection capacity. A system that can detect harm but not repair it has built a surveillance apparatus, not a governance architecture.

---

## Relationship to the Existing Six Zones

| Existing artifact | Zone Zero relationship |
|---|---|
| Constitutional Core (Right to Exit) | Zone Zero makes exit *survivable*; the Core makes it *legitimate* |
| Three Fundamental Rights | Rights name what may not be obstructed; Zone Zero names how obstruction gets *spoken* |
| T1–T9 Triggers | Detection = ritual, Intervention = script, Restoration = container (Terrenity vocabulary translated to machine-readable events) |
| Zone 7 Accountability | Zone 7 watches the zones; Zone Zero cannot be watched by Zone 7 (hard rule) |
| Zone 5 Consent | Consent as continuous practice (right-to-leave repo) requires the disagreement vocabulary to function |

---

## Open Questions

1. **Minimum viable Crawl-Zero.** What is the smallest self-model that still prevents confabulation? Is a source tag + confidence bound sufficient, or does the agent need failure-history memory from day one?
2. **Cross-agent disagreement packets.** Can a disagreement packet be validated structurally (schema compliance) without a human arbiter? If yes, Walk-Zero is implementable in pure multi-agent systems. If no, it is a human-AI bridge layer only.
3. **Repair metrics.** How do you measure whether restoration actually occurred versus whether a restoration *event* was logged? Logging is not repair.
4. **Sortition compatibility.** If Zone 7's independence comes from sortition (see EXTERNAL-ANCHOR.md), does Zone Zero need its own sortition-selected communication stewards, or does the substrate self-organize?

---

## Sources

- Terrenity baseline (Nicole Reese): Crawl-Walk-Run model, conflict framework (rituals, scripts, channels, containers, frameworks). Tracked in `research/deltas/terrenity-delta.md`.
- Nonviolent communication: observation/evaluation distinction, repair-oriented language. Referenced in `research/deltas/andor-exit-first-delta.md`.
- Sociocratic consent: objection-with-articulated-harm decision rule.
- Dark Matter Labs five enabling conditions: mapped in Run-Zero.
- Agent Village V1 failure modes: agents lacking shared disagreement vocabulary. Tracked in Edge City / Agent Village tracker.
