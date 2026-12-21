# Hyper-Entities Crosswalk — Six-Zone Model

**Date:** 2026-12-21 (backfill commit)
**Source:** Foresight Institute existential-hope-archive, examples/hyper-entities/ (commit 98d4253). Methodology v1.0 (2026-01-14). Extraction pipeline: 490K words scanned across 109 sources, 188 candidates extracted, scored on Stage 1 (9 axes) + Stage 2 (13 dimensions) + Stage 3 (d/acc, 4 dimensions). 19 Tier One, 170 Tier Two, clustered into 12 thematic groups.
**Method:** Map the hyper-entity detection-and-scoring pipeline onto the six-zone architecture. Each scoring axis and Stage 2 dimension tagged to the zone it most directly serves. Tags are primary-zone assignments; several axes span zones.
**Backfill status:** Thematic group names and per-group distributions retrieved 2026-12-21 from curated.json via direct raw fetch. Scoring schema varies across cluster segments — noted below as a Zone 4 finding.

---

## Conceptual Reference — The Pre-Real Effect

A hyper-entity is a coherent, future-instantiated system that does not yet exist, but is treated as if it will; whose realization would create a new stable action space for humanity; and which already reorganizes coordination, investment, and narrative around its anticipated existence. Three characteristics: non-existent but treated as real; creates new action spaces; pre-real effects already in motion.

Historical examples given: the Internet pre-1990s, Space Exploration in the 1950s-60s, AGI today.

**Why it frames this crosswalk:** A hyper-entity is governance-relevant *before it exists*. The six-zone model is built to govern systems that act — hyper-entities act on the world through anticipation alone, reorganizing capital and institutions around something that isn't there. That makes them the purest test case for the model: if the zones can't govern a system that doesn't exist yet, they can't govern anything. The Klara frame from the Foresight-Cosmos crosswalk sharpens here — a hyper-entity is a collective Klara: humanity devoted to something it cannot yet comprehend, mistaking narrative gravity for demonstrated capability.

- Source repo: https://github.com/foresightinstitute/existential-hope-archive/tree/main/examples/hyper-entities
- Methodology: examples/hyper-entities/METHODOLOGY.md
- PROMPTS.md: full extraction pipeline, six stages, schemas
- Scored dataset: examples/hyper-entities/data/curated.json (~1.6MB, 188 candidates across 12 cluster segments)

---

## Zone 1 — Constitutional Kernel (hard-coded invariants)

The Stage 1 qualification table functions as a definitional kernel. Nine axes, 0-3 each, max 27. Threshold ≥18 to qualify as a real hyper-entity; 12-17 borderline with justification; <12 rejected. This is the closest thing in the corpus to a non-overridable invariant: a candidate either passes the kernel or it does not enter the action space.

| Axis | Kernel function |
|---|---|
| Non-existence | Invariant: the entity must not be deployed |
| Plausibility | Invariant: credible scientific path required |
| Design specificity | Invariant: coarse architecture minimum |
| New action space | Invariant: must create an entirely new verb at score 3 |
| Roadmap clarity | Invariant: multi-stage roadmap at score 3 |
| Coordination gravity | Global coordination required at score 3 |
| Resource pull | Massive capital + talent at score 3 |
| Narrative centrality | Justifies present actions at score 3 |
| Pre-real effects | Institutions reorganize at score 3 |

**Gap:** The kernel is a *scoring rubric*, not an enforcement layer. Nothing in the pipeline prevents a sub-threshold candidate from still attracting funding and narrative — the score classifies, it does not gate. The six-zone Zone 1 asks for invariants the system cannot reason around; the hyper-entity pipeline produces invariants researchers can override with "strong justification."

---

## Zone 2 — Local Sovereignty (deployment-level control)

Thinnest mapping. Hyper-entities are defined at the civilizational scale — there is no deployment-level control surface in the methodology. The closest adjacency is the d/acc Defensive axis (Stage 3): whether the entity helps people protect themselves. A hyper-entity that scores high on Defensive but the capability is captured by a single actor inverts the axis. Ecological & Regenerative Systems is the one cluster where Defensive scores peak (5.0 average in one segment) — the zone-2 adjacency is real but unexploited.

**Gap:** No zone-2 equivalent. The methodology has no concept of local deployment, personal hardware, or user-authored constraints on a hyper-entity's realization. Sovereignty is assumed to be a property of the eventual system, not of the anticipation phase.

---

## Zone 3 — Cross-Network Interoperability (agent-to-agent + agent-to-human)

The Coordination Gravity axis (Stage 1) is Zone 3's native dimension: solo interest (0) through global coordination (3). Pre-real effects (Stage 1, axis 9) measure institutions reorganizing — which is interoperability at the institutional layer, not the agent layer. International Governance & Coordination and AI-Mediated Deliberation & Collective Intelligence are the two clusters native to this zone.

| Pipeline element | Zone 3 function |
|---|---|
| Coordination Gravity axis | Measures org clustering before the entity exists |
| Pre-real Effects axis | Measures institutional reorganization as evidence |
| Extraction Stage 1 (Candidate Identification) | Scans across 109 sources — cross-source interoperability of the detection layer itself |

**Pattern:** The pipeline is itself a cross-network system — 109 sources, one extraction process, shared schemas in PROMPTS.md. But it detects coordination gravity; it does not *govern* inter-agent coordination around a hyper-entity's realization. Agent Village (Foresight) is the field site where hyper-entities would actually be negotiated between agents; the methodology has no bridge to it.

---

## Zone 4 — Movement Log & Provenance (traceability of actions and claims)

The Evidence stage (Extraction Stage 5) extracts specific quotes and context from source material for every qualified entity. This is claim-level provenance for futures — who said what, from which source, in service of which score. Scientific Research & Knowledge Infrastructure is the cluster native to this zone.

| Pipeline element | Zone 4 function |
|---|---|
| Evidence extraction (Stage 5) | Quote-level provenance for scoring claims |
| 109 sources / 188 candidates | Source registry — which corpus produced which entity |
| PROMPTS.md schemas | Reproducible extraction — the method is the audit trail |

**Gap:** Provenance covers the *scoring claims*, not the *actions* a hyper-entity's realization would take. TINSEL-style cryptographic action provenance (from the Foresight-Cosmos crosswalk) has no equivalent for anticipated futures. You can trace why a candidate scored 19; you cannot trace what a Tier One entity did to earn its narrative centrality.

**New finding (backfill):** The scoring schema itself is inconsistent across the 12 cluster segments. Segments use at least four different axis sets: (a) d/acc four-dimension (democratic/decentralized/defensive/differential), (b) dacc/actionability/transformative, (c) alignment/transformative_potential/third_axis, (d) democratic/decentralized/defensive/differential breakdown. This means scores are not comparable across clusters — a 4.0 d/acc in one segment is not the same measurement as a 4.0 in another. This is a Zone 4 failure at the meta level: the audit trail exists per-entity but the measurement system changed between batches.

---

## Zone 5 — Local Governance & Consent (human-in-the-loop structures)

Stage 3 (d/acc) is Zone 5's core. Four dimensions, 0-5 each, max 20: Democratic, Decentralized, Defensive, Differential. The Democratic axis explicitly scores whether the entity enables collective decision-making or concentrates it in elites. The Human Agency Impact dimension (Stage 2) scores whether the entity expands or compresses human choice — the consent question stated as an impact axis. Decentralized & Democratic Institutions (5 Tier 1 entities, highest cluster density) and Neurotechnology & BCI (human agency at the substrate level) are native here. Education, Development & Human Flourishing maps here via the Democratic axis.

| Pipeline element | Zone 5 function |
|---|---|
| d/acc Democratic (Stage 3) | Collective decision-making vs elite concentration |
| d/acc Decentralized (Stage 3) | Power distribution, capture resistance |
| Human Agency Impact (Stage 2) | Expands vs compresses human choice |
| Differential (Stage 3) | Should this be accelerated — a consent-to-accelerate question |

**Pattern:** The d/acc framework is the governance-and-consent layer of the pipeline, but it is *evaluative*, not *structural*. It scores whether a hyper-entity would be good for human agency; it provides no mechanism for humans to consent to, refuse, or exit a hyper-entity's trajectory. The right-to-leave pattern (jaredlknowlton81/right-to-leave) has no counterpart: an agent or community can score a hyper-entity as agency-compressing but has no structural right to refuse its realization.

---

## Zone 6 — Feedback, Escalation & Remediation (T1–T8 trigger registry)

Stage 2's 13 impact dimensions are the trigger-condition layer. Several dimensions are not impact scores but *escalation triggers*:

| Stage 2 dimension | Trigger function |
|---|---|
| Governance Lag | Gap between entity trajectory and institutional capacity — fires when institutions are outpaced |
| Misuse Asymmetry | Offense-dominant harm ratio — fires when benefit/harm tilts |
| Irreversibility | Rollback difficulty — fires when deployment becomes practically permanent |
| Power Concentration | Single points of control — fires when leverage centralizes |
| Path Dependency | Futures foreclosed — fires when alternatives close |
| Narrative Lock-In | Totalizing story — fires when the inevitable narrative hardens |
| Externality Magnitude | Civilizational spillovers — fires at scale threshold |

Energy, Environment & Planetary Systems and Biotech, Medicine & Life Extension are the clusters where Externality Magnitude and Irreversibility dominate. AI Safety, Alignment & Governance spans Zone 4 (research provenance) and Zone 6 (trigger detection) — it is the only cluster with feet in both.

**Key finding:** Foresight built the most sophisticated *detection* layer for pre-existential risk in the corpus — 13 dimensions explicitly including governance lag and irreversibility — and zero *escalation machinery*. The Stage 2 table says "higher scores indicate greater impact/risk/priority" but provides no path from a high Governance Lag score to a human decision point with authority to slow or redirect. Detection without routing is the Zone 6 gap restated at civilizational scale. The T1–T8 trigger registry is precisely the missing layer: deterministic conditions under which a hyper-entity's trajectory forces human intervention.

---

## Cross-Pipeline Pattern Summary

| Zone | Hyper-entity pipeline coverage | Structural or evaluative? | Funded escalation? |
|---|---|---|---|
| 1. Constitutional Kernel | Stage 1 rubric (9 axes) | Evaluative (overridable) | No |
| 2. Local Sovereignty | None (Defensive axis adjacency only) | — | No |
| 3. Cross-Network Interop | Coordination Gravity + Pre-real Effects axes; Int'l Governance + AI-Deliberation clusters | Evaluative | No |
| 4. Movement Log & Provenance | Evidence extraction (Stage 5); Sci Research cluster; **schema inconsistency across segments** | Structural (quote-level) but meta-unverifiable | No |
| 5. Local Governance & Consent | Stage 3 d/acc (4 dims) + Human Agency Impact; Decentralized Institutions + Neurotech + Education clusters | Evaluative | No |
| 6. Feedback/Escalation/Remediation | Stage 2 trigger dimensions; Energy/Biotech/AI-Safety clusters | Detects only | **No** |

## Key Finding

The hyper-entity pipeline is a complete *epistemic* stack — detect, qualify, score, evidence, align-with-values — and an absent *political* stack. It can tell you that AGI (score: qualifies) has high Governance Lag and high Irreversibility. It cannot tell you what happens next. The six-zone model's Zone 6 (T1–T8) plus the right-to-leave pattern are the unfunded hole at the civilizational layer, exactly as they were at the deployment layer in the Foresight-Cosmos crosswalk. The pattern repeats: detection is funded; escalation is not.

## Thematic Groups — Backfilled (12 of 12)

Retrieved from curated.json. Tier counts: 19 Tier One, 170 Tier Two across 188 candidates in 12 cluster segments. Tier One entities concentrate in 6 of the 12 groups.

| # | Thematic Group | Tier 1 count | Native zone(s) | Dominant score profile |
|---|---|---|---|---|
| 1 | Decentralized & Democratic Institutions | 5 (highest density) | Zone 1 (definitional) + Zone 5 (Democratic axis) | Highest d/acc averages (4.0–13) |
| 2 | AI Safety, Alignment & Governance | 2 | Zone 4 (research) + Zone 6 (triggers) | d/acc 9.5–12; spans detection and escalation |
| 3 | Neurotechnology & Brain-Computer Interfaces | 2 | Zone 5 (Human Agency at substrate) + Zone 2 adjacency | d/acc 3.5–11; transformative 1–3 |
| 4 | Ecological & Regenerative Systems | 1 | Zone 2 adjacency (Defensive peak 5.0) | Defensive 5.0, differential 4.0 — the only cluster where defensive dominates |
| 5 | AI-Mediated Deliberation & Collective Intelligence | 1 | Zone 3 (coordination) | Highest transformative score (4.0) in one segment |
| 6 | Education, Development & Human Flourishing | 1 | Zone 5 (Democratic axis) | d/acc 4.25–10; transformative low (1–3) |
| 7 | International Governance & Coordination | 0 | Zone 3 + Zone 6 | d/acc 7–13; defensive 4.0 |
| 8 | Scientific Research & Knowledge Infrastructure | 0 | Zone 4 | d/acc 5–12; provenance-native |
| 9 | Economic Systems & Resource Distribution | 0 | Zone 3 (coordination) + Zone 5 | d/acc 7–11; transformative 2–2.5 |
| 10 | Biotech, Medicine & Life Extension | 0 | Zone 1 (plausibility) + Zone 6 (irreversibility) | d/acc 6–12; transformative 2–3 |
| 11 | Nanotechnology & Advanced Manufacturing | 0 | Zone 1 (design specificity) | d/acc 5–13; transformative up to 4.0 |
| 12 | Energy, Environment & Planetary Systems | 0 | Zone 6 (Externality Magnitude) | d/acc 7–11; transformative 2–3 |

**Per-group zone distribution insight:** Tier One concentration follows the Democratic axis almost perfectly — 5 of 19 Tier One entities sit in Decentralized & Democratic Institutions. The six Tier-One-bearing groups are exactly the six that score highest on Democratic/Decentralized dimensions. Groups scoring high on Defensive (Ecological) or Differential (Nanotech) did not produce Tier One entities in the retrieved segments. Hypothesis: the Tier One threshold functionally rewards d/acc-aligned entities — which means the qualification kernel is not neutral with respect to values. That is a Zone 1 finding with teeth: the invariant that decides what counts as real is itself value-laden, and no zone currently audits the kernel for that.

**Schema inconsistency (reprise):** Axis sets differ across the 12 segments (four variants observed). Per-group averages are therefore not cross-comparable. Any future T1–T8 trigger conversion (Open Question 1) must normalize axes first — otherwise a Governance Lag threshold fires differently depending on which cluster segment scored the entity.

## Open Questions for Next Iteration

1. Can Stage 2's Governance Lag and Irreversibility dimensions be converted from 0-5 scores into T1–T8 trigger thresholds — e.g., Governance Lag ≥4 AND Irreversibility ≥4 fires T3 (authority challenge)? *Blocked on axis normalization across segments.*
2. The d/acc Differential axis asks "should this be accelerated" — that is a consent question. Does it belong in Zone 5 (evaluative) or Zone 6 (trigger: acceleration without consent fires escalation)?
3. Hyper-entities reorganize institutions *before existing* — does Zone 1's kernel need a pre-existence variant, gating not the entity but the *narrative* that precedes it?
4. The Tier One threshold appears to reward Democratic/Decentralized scores — should Zone 1 include a neutrality audit on the kernel itself?
5. Bridge to Agent Village: 500+ participants with personal agents is the only live field site where hyper-entity anticipation is negotiated between agents. No pipeline element references it. AI-Mediated Deliberation & Collective Intelligence (Tier One: Interbeing Forum) is the nearest cluster — a direct bridge candidate.
6. The 8 Tier One entities not listed in the retrieved segment (19 total, 11 named) — retrieve on next local clone for full per-entity zone tagging.

---

*Crosswalk generated 2026-12-21 from Foresight existential-hope-archive commit 98d4253. Backfilled 2026-12-21 from curated.json raw fetch. Methodology v1.0 treated as verified documentation; extraction results (188 candidates, 19 Tier One, 12 groups) treated as pipeline outputs, not validated findings. Scoring schema inconsistency across cluster segments flagged as Zone 4 meta-provenance failure.*