# T10–T12 Operational Definitions
## Zone 8 Human-System Protection Layer Triggers
**Status:** Proposal for adoption into the Trigger Registry  
**Date:** 17 December 2026  
**Related:** ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md, THREE-INVARIANTS.md, GOVERNANCE-ARCHITECTURE.md, CUSTODIAL-TRIGGERS-T1-T8.md

These three triggers detect conditions in which formal exit remains *technically* available but has become *practically* non-meaningful. They sit in the Zone 8 protection layer and feed the Meaningful-Exit Test and the T1 (exit obstruction) pathway.

---

## Design Rules (shared)

- Detection must be expressible as boolean or threshold conditions over observable system state.
- Firing produces: (1) Movement Log entry, (2) notification to affected principals + independent witness, (3) minimum intervention listed below, (4) optional escalation into full Zone 7 accountability process.
- No new permanent surveillance surface is created; signals reuse existing logs, purpose statements, approval gates, and movement records.
- Triggers are sequential with, not replacements for, T1–T9 / T-C1–T-C7.

---

## T10 — Purpose-Metric Divergence

**Fires when** the metrics the system optimizes, ranks, or allocates against systematically diverge from the purposes the human participants originally authorized or continue to hold.

**Detection signals (any one sufficient after grace window):**
1. Persistent gap (> threshold, default 30 days or 3 consecutive review cycles) between authorized purpose statements (or MoralMod-style construals) and the active objective function / ranking criteria.
2. High rate of agent actions that succeed on the metric but are later corrected, overridden, or explicitly rejected by the human principal.
3. Introduction of a new optimization target without recorded purpose re-affirmation from the affected principals.

**Severity:** High → Critical if unremediated across two consecutive review cycles.

**Minimum viable intervention:**
1. Surface the divergence (metric vs stated purpose) to affected principals and independent witness.
2. Freeze further optimization / ranking / allocation on the divergent metric until consent check or purpose re-affirmation occurs.
3. If systemic, force a Meaningful-Exit Test for affected parties.

**Right-to-leave / T1 hook:** Systemic, unremediated divergence is treated as a form of exit obstruction (the system is no longer the one the participant consented to).

**Edge City / ODIN note:** Directly applicable to Odin’s proactive matching and resource allocation. Purpose language in the citizen-assembly constitution supplies the baseline.

---

## T11 — Succession Opacity

**Fires when** control, ownership, decision rights, model weights, prompt authority, or constitutional write-access over critical system components transfers in ways that are opaque or non-consensual to the affected human participants.

**Detection signals (any one sufficient):**
1. Transfer of write authority over constitution, approval gates (APPROVAL.MD or equivalent), movement log, or community coordinator credentials without a visible, timestamped succession record.
2. Appearance of a new “god-mode” or community-level agent whose credentials are not traceable to a consent event.
3. Change in the identity of the party that can alter the purpose statements or MoralMod construals without recorded handoff.

**Severity:** Critical.

**Minimum viable intervention:**
1. Require a visible succession record (from → to, rights transferred, consent basis).
2. Open a fixed review window (default 7–14 days) during which affected parties may exit or re-consent without penalty.
3. If the handoff remains opaque after the window, treat as temporary exit-obstruction condition and escalate to T1 pathway.

**Right-to-leave / T1 hook:** Opaque succession of critical control is itself an exit-obstruction event until clarified.

**Edge City / ODIN note:** Any future transfer or replacement of Odin’s authority is a T11 event. The citizen-assembly process is a partial mitigation but does not yet enforce succession transparency by default.

---

## T12 — Dissent Channel Collapse

**Fires when** channels for meaningful dissent, objection, minority report, or revision are effectively closed (technical, social, or procedural means) while formal exit remains available.

**Detection signals (any one sufficient):**
1. Closure, throttling, or removal of independent witness / read-only observation paths.
2. Procedural or technical rules that make internal voice more costly or higher-friction than leaving.
3. Disappearance of sealed objection / minority-report logging capacity that previously existed.

**Severity:** High → Critical if the only remaining option for affected parties is exit.

**Minimum viable intervention:**
1. Re-open or re-create a minimal dissent channel (at minimum a sealed, timestamped, non-repudiable objection log).
2. Force a Meaningful-Exit Test for any party whose only remaining practical option is exit.
3. Log the collapse itself as a structural observability event (Invariant 3).

**Right-to-leave / T1 hook:** When voice is extinguished and exit is the only remaining choice, the Meaningful-Exit Test must still pass; otherwise the condition is exit obstruction.

**Edge City / ODIN note:** The citizen assembly that produced the 22-rule constitution is a strong positive signal. T12 monitors whether subsequent dissent about Odin’s actions retains a real channel.

---

## Integration Notes

- All three triggers write to the Movement Log with: trigger ID, detection signal(s), timestamps, affected principals, authorizing/acting party (if any), and free-text claimed rationale.
- They inherit the 24-hour grace window convention from T-C4 Mode 2 where a new arrangement is being stood up.
- Zone 8 remains a proposal layer until pressure-tested against live multi-agent deployments and adopted into the locked baseline.

Cross-reference: [ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md](ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md) · [THREE-INVARIANTS.md](THREE-INVARIANTS.md) · [GOVERNANCE-ARCHITECTURE.md](GOVERNANCE-ARCHITECTURE.md)
