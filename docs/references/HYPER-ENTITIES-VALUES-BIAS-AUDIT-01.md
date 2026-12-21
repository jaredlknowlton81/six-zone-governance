# Hyper-Entities Values-Bias Audit 01

**Date:** 2026-12-21
**Source:** Foresight existential-hope-archive commit 98d4253, curated.json (188 records: 19 Tier One, 169 Tier Two)
**Status:** Preliminary — component-level fields confirmed present; full per-entity component extraction pending local clone
**Depends on:** Architectural Decisions (b3e8296d), T1-T8 MVP Spec (048d7a8f)

---

## 1. Purpose

Test whether the Tier One qualification surface is neutral with respect to values, or whether it systematically rewards entities scoring high on specific d/acc dimensions — particularly Democratic.

The crosswalk (2805b81e) hypothesized: "Tier One concentration follows the Democratic axis almost perfectly." This audit separates three distinct mechanisms that could produce that pattern:

1. **Selection effects** — Tier One curation rules (d/acc total + transformative + foresight connection + TRL + v2 consensus) preferentially admit high-Democratic entities.
2. **Scoring effects** — the d/acc rubric itself weights Democratic more heavily in composite formation, or scorers apply it more generously.
3. **Pool effects** — the candidate pool (109 sources) simply contains more Democratic-aligned hyper-entities.

Collapsing these three produces a false "bias" diagnosis. They require different remedies.

## 2. Data availability (confirmed 2026-12-21)

Each entity record in curated.json contains:

```
scores.dacc.democratic      (0-5, integer)
scores.dacc.decentralized   (0-5, integer)
scores.dacc.defensive       (0-5, integer)
scores.dacc.differential    (0-5, integer)
scores.dacc.total           (sum of four)
scores.dacc.*_evidence      (justification string per component)
scores.transformative.score (0-5)
scores.transformative.evidence
scores.composite            (dacc.total + transformative.score)
```

Component-level scores ARE present as separate numeric fields with per-component evidence. The values-bias audit is therefore executable on component data, not merely on aggregates. Prior crosswalk language treating components as unavailable is superseded.

**Caveat:** The 1.6MB file exceeds GitHub API retrieval limits through this environment. Component values for all 19 Tier One entities were not bulk-extracted here. Three entities were read at component level during Recovery Pass 01 (Community-Governed AI Mesh Systems: 5/5/4/3; Wisdom DAO: 4/4/3/2). The remaining 16 Tier One component rows require the local clone (see HYPER-ENTITIES-LOCAL-EXTRACTION-PROCESS.md).

## 3. Stage 2 dimension count correction

METHODOLOGY.md text states "score on these 13 dimensions" but the enumerated table contains **14** dimensions: Capability Discontinuity, Cross-Domain Reach, Scalability, Autonomy, Composability, Feedback Intensity, Irreversibility, Power Concentration, Externality Magnitude, Misuse Asymmetry, Governance Lag, Narrative Lock-In, Path Dependency, Human Agency Impact.

The crosswalk and normalization spec previously cited 13. Corrected to 14 everywhere. The text/table mismatch is itself a Zone 4 provenance defect — documentation and schema disagree.

## 4. Preliminary findings (selection-effect layer)

From the extraction report's Tier One inventory (aggregate dacc totals only):

| d/acc total | Count of Tier One entities |
|-------------|---------------------------|
| 17 | 2 |
| 16 | 1 |
| 15 | 1 |
| 14 | 4 |
| 13 | 8 |
| 12 | 2 |
| 11 | 1 |

Mean Tier One d/acc total: ~13.7 of 20 (68%). Mean transformative: 3.1 of 5.

Thematic distribution (from crosswalk backfill, 19 Tier One across 6 of 12 groups):

- Decentralized & Democratic Institutions: 5 (26%)
- AI Safety, Alignment & Governance: 2
- Neurotechnology & BCI: 2
- Ecological & Regenerative Systems: 1
- AI-Mediated Deliberation & Collective Intelligence: 1
- Education, Development & Human Flourishing: 1
- Six groups: 0

**Selection-effect observation:** One thematic group holds 26% of Tier One slots. If that group's entities also carry the highest Democratic component scores, selection and scoring effects are confounded — the curation rule admits on d/acc *total*, and Democratic may be the dimension most easily scored high in source material about governance prototypes.

## 5. What the component data would distinguish

With all 19 Tier One component rows extracted, three tests become possible:

**Test A — Democratic premium in admission.** Compare mean Democratic score of Tier One vs Tier Two entities within the same thematic group. If Tier One Democratic exceeds Tier Two Democratic inside Decentralized & Democratic Institutions, the curation rule (which uses d/acc total) is indirectly selecting on Democratic.

**Test B — Democratic vs other dimensions in score distribution.** Within Tier One, is Democratic's mean and variance distinct from Decentralized/Defensive/Differential? A high mean with low variance suggests Democratic is the dimension sources most readily support — a pool effect, not a scoring effect.

**Test C — Composite sensitivity.** Recompute composite with Democratic zeroed out. How many Tier One entities fall below the observed admission band? If several cross below threshold, Democratic is load-bearing for qualification — a scoring-effect finding with Zone 1 implications.

None of these three can be run from this environment. All three are specified for the local clone pass.

## 6. Constitutional position

Per Architectural Decisions (b3e8296d): the values-bias audit is formalized but must not prejudge its result. The Democratic-axis concentration is a legitimate audit question. This document records the question, the separable mechanisms, and the tests — not a conclusion.

One addition: because d/acc component scores are the *operational Zone 1 surface* (not contingent enrichment), a scoring-effect finding (Test C) would be a Zone 1 amendment candidate, requiring the immutable versioning process already specified. A selection-effect finding (Test A) points at the Tier One curation rules in PROMPTS.md — which are outside the six-zone repo's authority but should be cited as an external dependency.

## 7. Open items

1. Extract component rows for all 19 Tier One + stratified Tier Two sample (local clone).
2. Run Tests A, B, C.
3. Reconcile the 13-vs-14 Stage 2 count in Foresight's own METHODOLOGY.md (external; flag via pi-brain delta).
4. Decide whether Democratic-premium evidence, if found, triggers a Zone 1 neutrality-audit clause (crosswalk Open Question 4, now unblocked for data).

---

*Audit 01 generated 2026-12-21. Component confirmation from raw curated.json fetch. Full component extraction deferred to local clone per HYPER-ENTITIES-LOCAL-EXTRACTION-PROCESS.md.*