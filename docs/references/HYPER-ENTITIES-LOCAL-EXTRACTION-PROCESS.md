# Hyper-Entities Local Extraction & Divergence Audit Process

**Date:** 2026-12-21
**Status:** Blocked on local clone — curated.json (1.6 MB) exceeds GitHub API read limit
**Depends on:** HYPER-ENTITIES-AXIS-NORMALIZATION-SPEC.md (commit dd71507)
**Source:** foresightinstitute/existential-hope-archive @ 98d4253

## Goal

Extract the full scored dataset locally, complete the four per-cluster conversion tables left as placeholders in the normalization spec, and run the Tier One divergence audit to test whether harmonized scores can feed the T1–T8 trigger registry.

## Steps

### 1. Shallow clone (2 minutes)

```bash
git clone --depth 1 https://github.com/foresightinstitute/existential-hope-archive.git
cd existential-hope-archive
```

### 2. Locate and extract curated.json

Path: `examples/hyper-entities/data/curated.json` (1.6 MB, ~188 candidates).

Verify structure: top-level array or object keyed by entity ID. Each record should carry `tier`, `cluster` (one of 12 thematic groups), raw axis scores, and source attribution.

### 3. Parse the 12 thematic groups

From METHODOLOGY.md Stage 3 clustering output, extract:

- Group name
- Member entity IDs
- Native axis set used for scoring (4 distinct schemas across clusters)
- Tier One count per group

Cross-check against the group table already committed in HYPER-ENTITIES-SIX-ZONE-CROSSWALK.md (commit e692abb).

### 4. Build per-cluster conversion tables

For each of the 4 axis schemas, map native axes onto the 9-axis canonical set defined in the normalization spec. Follow the 5 conversion rules: provenance sidecar per converted score, conservative divergence handling (flag rather than impute), and record the source schema ID.

Output: one conversion table per cluster, committed as `docs/references/hyper-entities-conversion-tables/` or folded back into the normalization spec.

### 5. Tier One divergence audit (19 entities)

For each Tier One entity:

- Compute harmonized score under canonical axes
- Compare against native-schema score
- Flag any entity whose tier status flips (above/below 18-point threshold) after normalization
- Flag any entity where Governance Lag or Irreversibility (Stage 2 dims) exceeds trigger thresholds

This is the first real test of whether T1–T8 can fire on harmonized scores.

### 6. Feed into T1–T8 registry

Entities passing the divergence audit with Governance Lag or Irreversibility above threshold route into Zone 6 escalation. Document the routing decision with provenance: source schema, conversion table version, harmonized score, trigger dimension.

## Open Questions

1. Does the 18-point threshold survive normalization, or does it need percentile-based replacement? (Flagged in spec Q1.)
2. Are the 4 axis schemas stable across Foresight's future extraction runs, or will new clusters introduce schema 5?
3. Should conversion tables live in six-zone-governance or a dedicated hyper-entities repo?

## Blockers

- DNS blocked in Grok's execution environment; clone must run on local machine.
- curated.json too large for github___get_file_contents API; local extraction is the only path.

## Estimated effort

~30 minutes for steps 1–3, ~1 hour for step 4, ~30 minutes for step 5, ~15 minutes for step 6.
