# Delta: T10–T12 Label Mismatch — Zone 7 Pathway Diagram vs Operational Definitions
**Date:** 18 December 2026  
**Type:** Open question for stress-test watchlist  
**Status:** Flagged, not resolved  
**Related:** ZONE-7-EXIT-REMEDY-PATHWAY.md, T10-T12-OPERATIONAL.md, ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md, research/stress-test-watchlist/baseline-dec-2026.md

---

## The Mismatch

ZONE-7-EXIT-REMEDY-PATHWAY.md (the integrated visual, added Dec 18) labels the Zone 8 escalation triggers as:

- **T10 | Persistent Pillar Failure** — Failure to achieve or sustain one or more of the five pillars despite remedies.
- **T11 | Invariant Breach** — Evidence of dignity degradation, reversibility, or abandonment risk.
- **T12 | External Shock / System Capture** — New conflict, political reversal, or capture that undermines the remedy pathway.

T10-T12-OPERATIONAL.md (added Dec 17) defines the same trigger IDs as:

- **T10 — Purpose-Metric Divergence** — Metrics the system optimizes diverge from authorized purposes.
- **T11 — Succession Opacity** — Control or decision rights transfer opaquely or non-consensually.
- **T12 — Dissent Channel Collapse** — Internal voice channels closed while formal exit remains.

## Why It Matters

Same IDs, different semantics. The diagram's version is remedy-centric — it fires when the Zone 7 closure process itself fails. The operational file's version is agency-centric — it fires when the system's optimization, control, or voice structures erode participant agency *before or alongside* any remedy process.

If both are treated as canonical, a T10 firing means two incompatible things depending on which document an auditor reads. That breaks the trigger registry's core design rule: detection must be expressible as boolean or threshold conditions over observable system state, and each trigger ID must map to one condition.

## Three Resolution Options

1. **Rename the diagram triggers** (T13–T15 or similar) so the pathway-failure triggers are distinct from the agency-erosion triggers. Keeps both semantics, disambiguates IDs.
2. **Fold the diagram triggers into the operational file** as sub-conditions or severity escalations of T10–T12. E.g., persistent pillar failure becomes the terminal state of an unremediated T10. Preserves the ID space but requires rewriting the operational definitions.
3. **Replace the diagram labels with the operational ones** and treat pillar failure, invariant breach, and system capture as *outcomes* the operational triggers detect rather than as separate triggers. Most radical; aligns the visual with the detection logic but loses the remedy-centric framing.

## Recommendation

Option 1 is cheapest and least destructive: the diagram is the newer artifact and its labels read as compressed summaries of failure *modes*, while the operational file carries the actual detection grammar. Relabeling the diagram triggers avoids implying the operational definitions are wrong while making the ID collision visible.

## Next Step

Add to the stress-test watchlist for the next pressure-test cycle against Edge City / Agent Village and ODIN deployments. Confirm which semantics the Movement Log schema should index before any baseline adoption of Zone 8.
