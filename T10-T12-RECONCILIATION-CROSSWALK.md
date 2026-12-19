# T10–T12 Reconciliation Crosswalk
## Zone 7 Exit Pathway vs Zone 8 Protection Layer vs Custodial Trigger Registry
**Status:** Draft for review — not yet adopted
**Date:** December 19, 2026
**Verified against commit:** 7e11417045800b239d3ff8e585302b038e642f08
**Related:** ZONE-7-EXIT-REMEDY-PATHWAY.md · ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md · T10-T12-OPERATIONAL.md · CUSTODIAL-TRIGGERS-T1-T10.md · THREE-INVARIANTS.md

---

## 1. Problem Statement

Three files assign conflicting meanings to the same trigger IDs. T10 has a three-way conflict. T11 and T12 have two-way conflicts. The Zone 7 exit pathway and Zone 8 proposal also use opposite causal directions for the same IDs, and the Zone 7 exit file defines its own local version of the Three Invariants instead of referencing the canonical file.

## 2. T10 — Three-Way Conflict

| Source | Definition | Role |
|--------|-----------|------|
| ZONE-7-EXIT-REMEDY-PATHWAY.md | Persistent Pillar Failure — failure to achieve or sustain one or more of the five Meaningful-Exit pillars despite remedies | Escalation *out of* Zone 7 remedy |
| CUSTODIAL-TRIGGERS-T1-T10.md | Witness Overreach — Gavel-witness blocks provisional closure and the block is disputed | Custodial trigger, escalation to substitution protocol |
| ZONE-8 / T10-T12-OPERATIONAL.md | Purpose-Metric Divergence — system metrics diverge from authorized human purposes | Pre-accountability detection, feeds Zone 7 |

**Resolution (proposed):** Namespace by zone. `Z7-T10` = Persistent Pillar Failure (Zone 7 escalation). `Z8-T10` = Purpose-Metric Divergence (Zone 8 detection). The custodial `T10` (Witness Overreach) in CUSTODIAL-TRIGGERS-T1-T10.md is a separate registry — it belongs to the T1–T10 custodial sequence and should be renamed `T10-CUSTODIAL` or renumbered to avoid the collision. It is not a Zone 7 or Zone 8 trigger.

## 3. T11 — Two-Way Conflict

| Source | Definition | Role |
|--------|-----------|------|
| ZONE-7-EXIT-REMEDY-PATHWAY.md | Invariant Breach — evidence of dignity degradation, reversibility, or abandonment risk | Escalation *out of* Zone 7 remedy |
| ZONE-8 / T10-T12-OPERATIONAL.md | Succession Opacity — control/ownership/decision rights transfer opaquely or non-consensually | Pre-accountability detection |

**Resolution (proposed):** `Z7-T11` = Invariant Breach. `Z8-T11` = Succession Opacity. The Zone 7 meaning maps to the canonical invariants (see Section 5); the Zone 8 meaning is a distinct detection condition.

## 4. T12 — Two-Way Conflict

| Source | Definition | Role |
|--------|-----------|------|
| ZONE-7-EXIT-REMEDY-PATHWAY.md | External Shock / System Capture — new conflict, political reversal, or capture undermining the remedy pathway | Escalation *out of* Zone 7 remedy |
| ZONE-8 / T10-T12-OPERATIONAL.md | Dissent Channel Collapse — internal voice channels closed while formal exit remains | Pre-accountability detection |

**Resolution (proposed):** `Z7-T12` = External Shock / System Capture. `Z8-T12` = Dissent Channel Collapse.

## 5. Invariants Mismatch

ZONE-7-EXIT-REMEDY-PATHWAY.md defines three local invariants:

- I1 Human Dignity — no exit pathway may degrade life, safety, or basic rights
- I2 Non-Reversibility — gains in housing, livelihood, memory, identity, infrastructure must be locked in
- I3 Systemic Non-Abandonment — exit must not abandon people to recurrence or new harm

THREE-INVARIANTS.md (canonical) defines:

- 1. Individual Exit Sovereignty (no veto)
- 2. Decision Provenance (all resolutions flow back)
- 3. Structural Observability (record success or failure)

**Resolution (proposed):** The Zone 7 exit file's I1–I3 are *application-level* invariants specific to the remedy pathway. The canonical THREE-INVARIANTS.md invariants are *constitutional-level*. The exit file should reference the canonical set and either (a) relabel its local invariants as "Remedy-Pathway Invariants" with a cross-reference, or (b) derive them as consequences of the canonical three. Option (a) is lower-risk.

## 6. Causal Direction — Coexistence Rule

The two directions are compatible if stated explicitly:

- **Zone 8 triggers (Z8-T10–T12)** fire *before or alongside* failure. They detect conditions that make meaningful exit unlikely. On firing, they may force a Meaningful-Exit Test or feed into the T1 exit-obstruction pathway.
- **Zone 7 triggers (Z7-T10–T12)** fire *after* remedy failure. They escalate out of the seven-step closure process to higher authority review.

**Rule:** A Z8 trigger firing does not automatically become a Z7 trigger. Z8 detection can *initiate* Zone 7 accountability, but the Z7 escalation triggers only fire when the remedy process itself has failed its pillars or breached its invariants. The crosswalk between them is: Z8-T10/T11/T12 → Meaningful-Exit Test → if failed → Zone 7 remedy → if remedy fails pillars/invariants → Z7-T10/T11/T12 escalation.

## 7. Additional Discrepancy Found

CUSTODIAL-TRIGGERS-T1-T8.md is marked superseded by CUSTODIAL-TRIGGERS-T1-T10.md, but both files remain in the root. The T1-T8 file should be moved to `research/archive/` or deleted to prevent readers from using the stale registry. T9 (Witness Independence Failure) and T10 (Witness Overreach) exist only in the T1-T10 file.

## 8. Naming and Structural Recommendations

1. Adopt `Z7-` / `Z8-` prefixes for all Zone 7 and Zone 8 trigger IDs in ZONE-7-EXIT-REMEDY-PATHWAY.md and ZONE-8-HUMAN-SYSTEM-PROTECTION-LAYER.md.
2. Rename the custodial T10 to `T10-CUSTODIAL` (Witness Overreach) in CUSTODIAL-TRIGGERS-T1-T10.md.
3. Move Purpose section in ZONE-7-EXIT-REMEDY-PATHWAY.md from bottom to top.
4. Add a root README or `00_`-prefixed index crosswalk (this file, once adopted).
5. Create `zone-7-exit.schema.yaml` and `zone-8-escalation.schema.yaml` only after the ID reconciliation lands, so the schemas reflect final terminology.
6. Archive or delete CUSTODIAL-TRIGGERS-T1-T8.md.

## 9. Open Questions

1. Should the canonical THREE-INVARIANTS.md be amended to incorporate the remedy-pathway invariants, or should they remain separate layers?
2. Does the T1–T10 custodial registry need a full namespace pass (T-C1 through T-C7 already use a different prefix scheme), or is T10-CUSTODIAL sufficient?
3. Should Z8-T10–T12 remain proposal-layer until live-tested, and does the Z7/Z8 split change their adoption path?

---

*Draft prepared 2026-12-19 from live file contents at commit 7e114170. Treat as proposal until reviewed.*
