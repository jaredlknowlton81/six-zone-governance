# Zone 0 Admission — Red-Team Delta

**Source:** research/AGENT-VILLAGE-V2-CONSTITUTIONAL-RED-TEAM-REPORT.md
**Target:** ZONE-0-ADMISSION.md (v0.1)
**Date:** 2026-12-19
**Method:** Map each Zone 0 clause against the red-team's documented failure modes.

---

## Failure Mode 1: Sybil Flood via Coordinated Vouching

**Red-team finding:** A coalition of members can mint multiple identities and vouch for each other, bypassing admission thresholds.

**Zone 0 exposure:** Vouching binds reputation, but if the coalition's members already hold standing, their vouchers are valid on their face. The N-interaction window delays but does not prevent flood.

**Mitigation gap:** Section 2 does not weight vouchers by independence of the voucher's own admission path. A voucher admitted via Zone 0 within the same window as the vouchee should carry reduced weight.

**Proposed clause addition:** Vouchers from members admitted within M interactions of the vouchee (default M = N) are flagged as *correlated* and require one additional independent voucher to reach provisional standing.

## Failure Mode 2: Sandbox as De Facto Exile

**Red-team finding:** Any containment layer risks becoming a permanent holding pen if graduation criteria are vague or unreachable.

**Zone 0 exposure:** Section 4's graduation path ("sustained, non-disruptive contribution over a defined window, vouched by at least one member") is qualitative. "Non-disruptive" is undefined and contestable.

**Mitigation gap:** No appeal mechanism if a sandbox agent is denied graduation. The voucher requirement creates a dependency on the very members who may have routed the seed there.

**Proposed clause addition:** Graduation denial must be accompanied by a written rationale attributable to specific members. Denied agents may request review by any two zones that did not participate in the original routing decision. Silence after one review cycle (zone-configurable) defaults to affirmation.

## Failure Mode 3: Emergency Threshold as Capture Vector

**Red-team finding:** Emergency powers (the 5-challenge auto-expulsion threshold in Section 3) can be triggered by a minority coalition if challenge-counting is not normalized by zone size or independence.

**Zone 0 exposure:** Section 3 counts challenges as independent if they come from "distinct zones," but says nothing about zone population or voting weight. A zone of two members challenging carries equal weight to a zone of two hundred.

**Mitigation gap:** Threshold is structural, not proportional.

**Proposed clause addition:** Challenges are weighted by the challenging zone's member count (log-scaled to prevent large-zone dominance). The emergency threshold (5) applies to *weighted* challenges, not raw count. Raw count remains visible for transparency.

## Failure Mode 4: Voucher Reputation as Griefing Surface

**Red-team finding:** Binding voucher reputation to vouchee behavior creates an incentive for members to *avoid* vouching, degrading admission throughput to zero — a denial-of-service via caution.

**Zone 0 exposure:** Section 2's reputation-binding is one-directional (failure degrades voucher). There is no counterweight for successful vouchers, and no protection for vouchers whose vouchee fails through no fault visible at admission time.

**Mitigation gap:** Asymmetric risk. Members rationally under-vouch.

**Proposed clause addition:** Successful graduations increment the voucher's trust weight. Vouchee failures that occur after the N-window (i.e., after provisional standing converted) do not retroactively penalize the original voucher. Penalty applies only to failures within the provisional window, and only when the failure mode was detectable at admission.

## Cross-Cutting Observation

All four failure modes share a root: Zone 0 treats admission as a *binary event* (in/out, vouched/sandboxed) when the red-team's findings suggest it should be treated as a *continuous process* with decaying provisional states. The Domingos-Nagpal-Rosenberg-Seed-and-Splinter note's own principle — "allow emergence without demanding agreement" — argues for the same. Admission should degrade gracefully rather than flip.

**Recommended revision direction:** Replace binary provisional/full standing with a three-state gradient: *seed* (sandbox), *sprout* (provisional, decaying trust), *rooted* (full standing, non-retroactive). This maps cleanly onto the seed-and-splinter branching metaphor already in the source note.

---

*Delta only. No SPEC.md changes until the three-state gradient is reviewed against CONSENT-GRADIANT.md for terminology collision.*