# Zone 8 — Human-System Governance (Proposal Draft)
## December 14, 2026

**Status:** Proposal only. Not adopted. Cross-reference: pi-brain research index (18 baselines), six-zone SPEC.md Zones 1–7 and T1–T9.

**Origin:** Crosswalk completed December 14, 2026. Of 18 pi-brain research baselines, six map to existing zones or triggers. Twelve have no zone and no trigger. All twelve are human systems — religion, productivity, creativity, education, publishing, community economics. Zones 1–7 govern machine and agent behavior. Zone 8 is the proposal for governing the human institutions the architecture also tracks.

---

## 1. Scope Boundary Question

Two readings are possible:

- **Deliberate boundary:** The spec governs agent systems; human institutions are out of scope by design. State this explicitly in SPEC.md Section 1.
- **Gap:** The architecture is incomplete for its actual use — the research spine it feeds from is two-thirds human-system material.

This proposal assumes the second reading and drafts the minimal extension. If the first reading is intended, this document serves as the record of that decision.

---

## 2. What Zone 8 Would Govern

Human institutions tracked in pi-brain with no current mapping:

| Research baseline | Human-system domain | Failure mode the spec cannot see |
|-------------------|--------------------|----------------------------------|
| JW.org | Religious institution | Authority concentration, succession opacity, dissent suppression |
| Foresight Institute | Research org | Epistemic monoculture at the field level |
| Agartha | Creativity incubator | Cohort capture, aesthetic conformity |
| Dark Matter Labs | Design lab | Proof-bundle citation without independent verification |
| Elle Griffin | Publishing / capital formation | WeFunder campaign claims vs. delivered results |
| Free Agents | Book / movement | Author-audience consent asymmetry |
| Intelligent Change | Productivity products | Attention extraction dressed as mindfulness |
| Lonely Octopus | AI education | Bootcamp-to-dependency pipeline |
| Ness Labs | Productivity media | Newsletter cadence as engagement metric |
| Andor | Narrative / worldbuilding | Canon drift without witness |
| LearnHarness | Education tooling | (insufficient baseline to classify) |
| Tracker consolidation plan | Meta — the monitoring system itself | Self-referential monitoring without external audit |

---

## 3. Proposed Zone Definition

### Zone 8 — Human-System Governance & Consent

Extends Zone 5 (Local Governance & Consent) from agent-to-agent handoffs to human-institution accountability. Every tracked human system requires: (a) a stated purpose distinct from its operator's incentive, (b) a succession path that does not subordinate the successor to the founder's interpretation, (c) a dissent channel that cannot be structurally silenced, (d) a separation between the metric the institution optimizes and the metric it reports.

**Key distinction from Zones 1–7:** Agent governance fails through capability errors — wrong permissions, expired credentials, silent authority transfer. Human-system governance fails through incentive drift — the institution's reported purpose diverges from its actual optimization target, and no internal party has both the standing and the information to name it.

---

## 4. Proposed Triggers (T10–T12)

| ID | Trigger | Condition | Response |
|----|---------|-----------|----------|
| T10 | Purpose-Metric Divergence | Institution's internal optimization metric diverges from its publicly stated purpose for two consecutive reporting cycles | Require witnessed reconciliation of metric to purpose; preserve both the original purpose statement and the current metric as audit evidence |
| T11 | Succession Opacity | Leadership transition occurs without an independently validated transfer of interpretive context | Freeze material protocol changes during review; reconstruct succession record from external sources |
| T12 | Dissent Channel Collapse | No recorded dissent appears in two consecutive decision cycles in a system where dissent was previously recorded | Investigate channel accessibility, not participant agreement; treat silence as a signal requiring verification |

**T10 vs T9 distinction:** T9 is about losing the *capacity* to question. T10 is about the *incentive* to stop questioning while the capacity remains. A system can pass every T9 structural check and still fail T10 — everyone can see the drift, and everyone is paid not to name it.

---

## 5. Open Questions

1. Does Zone 8 belong inside the six-zone spec, or does it require a separate document (human-system governance) that references the agent spec without merging?
2. Can T10–T12 be expressed as Cedar forbid rules, or do human institutions require a different enforcement substrate entirely — one that cannot be technically enforced and must remain social?
3. The tracker-consolidation plan (pi-brain) is itself a T10 candidate: the monitoring system optimizes for coverage completeness while reporting on insight quality. Should the meta-system be subject to its own triggers?
4. Edge City Bhutan (Mar 23–30, 2027) includes human-community governance experiments — is Zone 8 testable there before formal adoption?

---

## 6. Recommendation

Adopt as a research appendix (Section 14) in the next spec revision, not as an active zone. The twelve unmapped baselines are evidence the architecture's scope question is live, not that the answer is expansion. Draft the boundary statement first; draft the zone second.
