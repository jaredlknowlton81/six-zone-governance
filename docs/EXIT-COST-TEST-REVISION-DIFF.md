# Exit & Remedy Pathway — Revision Diff (v1 → v2)

**Date:** 2026-12-21
**Companion to:** docs/EXIT-COST-TEST-T1-MAPPING.md
**Status:** Both frames are original conceptual infographics, not from any released film. v2 is the operative spec.

## What Changed

### 1. Central imagery
- **v1:** Lone figure with backpack walking away from a cold institutional building — dystopian warning register.
- **v2:** Family walking through a sunlit stone arch toward open country — aspirational threshold register.
- **Effect:** The emotional frame flipped from "departure as loss" to "departure as arrival." Same governance content, opposite valence. This is a deliberate design choice worth preserving in any implementation: the system should feel like a threshold crossed, not a door slammed.

### 2. Layout consolidation
- **v1:** Five Pillars and Three Invariants occupied separate top-row cards.
- **v2:** Merged into a single top-left block (Five Pillars header, Three Invariants nested beneath).
- **Effect:** The invariants read as subordinate to the pillars rather than co-equal. Structurally, the three invariants (11, 12, 13) function as non-negotiable gates *on top of* the five pillars — the merge makes that hierarchy explicit.

### 3. Acceptance criteria expansion (5 → 8)
- **v1 (5 items):** Traceable T1 events; all five pillars assessed; all three invariants enforced; cumulative costs examined; remedy & verification complete.
- **v2 (8 items):** Added anti-diffusion protections, Zone 8 escalation readiness, and renumbered. The new items close two gaps: (a) gains can erode after exit (anti-diffusion), (b) the escalation path must itself be ready before an exit is attempted (Zone 8 readiness).
- **Effect:** v1 tested the exit event. v2 tests the exit *system* — including what happens after and what must be true before.

### 4. Unified State Machine simplification
- **v1:** Four-node cycle diagram (T1 Exit Event, Verified Closure, Exit Cost Test, Zone 8 Escalation) with bidirectional arrows.
- **v2:** Linear flow — Exit Event → Exit Cost Test → Remedy (Zone 7) → Verified Closure, with Escalation (Zone 8) as a side loop.
- **Effect:** The pass/fail/indeterminate branch from the Exit Cost Test becomes the actual decision gate rather than decorative. The cycle implied perpetual re-entry; the line implies forward motion with a defined exception path.

### 5. Footer principle shift
- **v1 (5 conditions):** Included "failures trigger escalation" as condition 5.
- **v2 (5 conditions):** Dropped the escalation condition; replaced with "remedy is delivered and sustained" as condition 4.
- **Effect:** Quietly raises the bar. It is no longer sufficient that an escalation mechanism exists — the remedy itself must hold. This aligns with the Anti-Diffusion Floor section, which is new in v2.

## New Sections in v2 (absent from v1)

- **Anti-Diffusion Floor:** Six protections against erosion of gains (protected access to essential resources, named responsibility, continued monitoring, protection from reversal, reporting mechanism, re-entry if conditions fail).
- **Four Altitudes:** Strategic / Systemic / Operational / Local framing of remedy levels — maps cleanly to the six-zone altitude concept.

## Sections Retained Unchanged

- T1 Exit Event Adapter (five capture criteria identical).
- Exit Cost Test (five pillars + three invariants 11, 12, 13).
- Zone 7 seven-step remedy pathway (identical steps).
- Zone 8 escalation triggers (identical: persistent pillar failure, invariant breach, external shock / system capture).
- Three Cost Classes (restoration, system strengthening, sustainability).
- Meaningful-Exit Test threshold language ("all five pillars demonstrably met and sustained").
- Closing slogan: "Exit freedom must be measured, not assumed."

## Implication for the T1 Build

v1 reads as a concept pitch. v2 reads as an implementable spec. If either frame is used as a reference for the sovereign-node exit-event adapter:

1. Use **v2** as the operative baseline.
2. The Anti-Diffusion Floor is the highest-value addition — it is the section that converts a one-time exit check into a sustained-state guarantee, which is exactly what the T1 acceptance criterion "verified access termination" + "immutable audit" requires.
2. The footer shift (remedy sustained, not merely escalated) should be reflected in the T1 failure semantics: a T1 event that reports success while the remedy is unproven is a false success, which the governance constitution explicitly forbids.

## Open Question

Whether the v1→v2 progression represents refinement by the same author or a handoff between concept and engineering phases. The imagery change (lone figure → family) suggests a possible shift in intended audience or emotional target, not just layout. Worth tracking if further revisions appear.
