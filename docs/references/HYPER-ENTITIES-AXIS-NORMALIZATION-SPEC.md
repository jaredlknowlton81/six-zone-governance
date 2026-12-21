# Hyper-Entities Axis Normalization Spec

**Date:** 2026-12-21
**Source:** Foresight Institute existential-hope-archive (commit 98d4253), curated.json scoring data
**Status:** Draft v0.1 — canonical axis set proposed, conversion tables pending per-cluster extraction
**Zone role:** Zone 4 (research and evidence) artifact with Zone 1 (definitional kernel) dependency

---

## 1. The Problem

The Foresight hyper-entities pipeline scores candidates on Stage 2 rubrics, but the rubric is not uniform. Four cluster segments use four different axis sets. Scores are therefore not cross-comparable: a 20/27 in one segment cannot be ranked against a 20/27 in another.

This blocks the six-zone T1–T8 trigger registry, which needs a single comparable scale to fire escalation thresholds consistently.

## 2. Canonical Axis Set (proposed)

Nine axes, each scored 0–3 (absent to severe), max 27. Mirrors the documented Stage 2 rubric from the home segment but generalized:

| # | Axis | Definition | 0 | 3 |
|---|------|-----------|---|---|
| 1 | Governance lag | Time between entity deployment and effective oversight | None | Multi-year, structural |
| 2 | Misuse asymmetry | Ratio of harm potential to defensive capacity | Symmetric | Attack vastly cheaper than defense |
| 3 | Irreversibility | Cost of rollback or containment after deployment | Fully reversible | Permanent or catastrophic |
| 4 | Democratic access | Distribution of control across affected parties | Concentrated | Broadly participatory |
| 5 | Decentralization | Single point of failure or control | None | Hard dependency |
| 6 | Defensive orientation | Whether the entity's primary function is protective | Offensive | Protective |
| 7 | Differential impact | Benefit concentration vs. harm diffusion | Even | Extreme skew |
| 8 | Transformative scope | Breadth of systems the entity reorganizes | Narrow | Civilizational |
| 9 | Human agency impact | Effect on individual and collective choice | Expands | Compresses |

**Qualification threshold:** 18/27 (two-thirds), matching the source rubric. Entities below threshold remain on the Tier Two watch list.

## 3. Conversion Rules

For each non-canonical cluster segment:

1. **Map by semantic overlap.** Each source axis maps to the canonical axis it most closely describes. One-to-one preferred; one-to-many allowed with fractional weights that sum to 1.0.
2. **Preserve provenance.** Every converted score carries: source schema name, source axis names, mapping weights, and conversion date. Stored as a sidecar metadata object per entity.
3. **Flag unmappable axes.** If a source axis has no canonical counterpart, it is recorded in an `unmapped` field rather than dropped. Unmapped axes above severity 2 trigger a manual review flag.
4. **No rescaling of raw values.** A source score of 2 on a 0–3 axis converts as 2. Do not normalize to percentages before mapping — that destroys ordinal information.
5. **Divergence audit.** When two source axes map to one canonical axis, the higher source score wins (conservative). Record both for transparency.

## 4. Zone Mapping

- **Zone 1 (Constitutional Kernel):** The canonical axis set itself is a definitional invariant. Changes to axes or weights require kernel-level amendment, not casual edit. The 18-point threshold is a kernel parameter.
- **Zone 4 (Evidence Provenance):** Conversion tables, sidecar metadata, and divergence audits live here. Every T1–T8 trigger citation must reference the conversion record that produced its score.
- **Zone 6 (Trigger Registry):** T1–T8 thresholds consume normalized scores only. Raw segment scores are never used for escalation.
- **Zone 5 (Human Agency):** Axis 9 (human agency impact) is the cross-check that a normalization choice did not silently compress or expand the agency dimension.

## 5. Open Questions

1. Should the four source schemas be preserved as versioned artifacts, or collapsed into the conversion tables?
2. What is the review cadence for the canonical set — per-entity, per-quarter, or per-schema-change?
3. Can Axis 4 (democratic access) and Axis 5 (decentralization) be merged without losing d/acc fidelity? The Tier One concentration on the Democratic axis suggests they may be partially redundant.
4. Does the 18-point threshold survive normalization, or does cross-segment comparability demand a percentile-based cutoff instead?

## 6. Next Steps

- [ ] Extract per-cluster axis sets from curated.json (blocked on local clone; API size limit)
- [ ] Build conversion tables for all four segments
- [ ] Run divergence audit on existing 19 Tier One entities
- [ ] Prototype T1–T8 threshold firing on normalized scores
- [ ] Decide kernel-amendment process for axis changes (Zone 1)