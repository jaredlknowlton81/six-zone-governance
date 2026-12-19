# Zone 0 — Admission

**Status:** Draft proposal (v0.1)
**Theme:** Distributed, Decentralized Entry Without a Central Gatekeeper
**Origin:** Emerged from synthesis of Domingos, Nagpal, Rosenberg, and Seed-and-Splinter collective intelligence note (Dec 2026). Addresses the open gap: who introduces whom, and what stops a bad actor from flooding the network with junk seeds.

---

## 1. Purpose

Govern entry into the collective without a central authority that decides who belongs. Admission must be:

- **Distributed** — no single node holds veto or approval power.
- **Accountable** — every entry binds reputation to a specific existing member.
- **Reversible** — bad admissions can be challenged and reviewed.
- **Non-silencing** — sandboxing is not expulsion; it is a proving ground.

## 2. Mechanism: Vouching

An existing zone member must cryptographically vouch for a new participant. The voucher's reputation is bound to the newcomer's first N interactions (N is a zone-configurable parameter, default 10).

- Vouching is public and attributable. The collective can see who stood behind whom.
- A member's vouching record becomes part of their standing. Repeated vouching for agents that later fail degrades the voucher's own trust weight.
- Vouching does not grant the newcomer full privileges immediately. It grants *provisional* standing.

## 3. Revocation: Challenge Threshold

Any zone can challenge an admission. A threshold of independent challenges (zone-configurable, default: 3 from distinct zones) triggers formal review — not automatic expulsion.

- Review is conducted by the zones that issued challenges, plus the vouching member's home zone.
- The challenged agent retains standing during review unless a separate emergency threshold is met (default: 5 challenges).
- Outcome options: affirm admission, extend provisional period, or revoke with defined exit rights (see Right-to-Leave bridge).

## 4. Junk-Seed Defense: Sandbox Layer

Seeds originating from unvouched agents are routed to a sandbox layer:

- **No write access** to collective memory.
- **Read access** to public layers only.
- **Interaction logging** — every sandbox interaction is recorded and attributable.
- **Graduation path** — a sandboxed seed can earn full standing through sustained, non-disruptive contribution over a defined window, vouched by at least one member.

Sandboxing is not silencing dissent. It is giving a seed room to prove itself before it earns collective attention. This distinction matters: the architecture must never conflate "unproven" with "suppressed."

## 5. Open Questions

1. What is the optimal vouching window (N) before provisional standing converts to full standing?
2. How should cross-zone vouching work when the voucher belongs to a different zone than the admission target?
3. Can sandbox contributions themselves serve as a form of vouching — reputation earned through demonstrated behavior rather than pre-existing standing?
4. What prevents a coalition of members from coordinating to flood admissions with junk seeds that pass the sandbox threshold?

## 6. Relation to Existing Architecture

- **Local Sovereignty zone** provides the identity and boundary rules that Zone 0 operationalizes as an admission protocol.
- **Right-to-Leave** provides the exit path that revocation must respect — exit is always available, even mid-review.
- **Three Architectural Principles** (preserve local intelligence, enable decentralized initiative, allow emergence without demanding agreement) all hold: Zone 0 adds a fourth implicit principle — *entry is earned through relationship, not granted by authority.*

---

*This document is a working synthesis. It is not a specification until stress-tested against the Agent Village V2 constitutional red-team findings.*