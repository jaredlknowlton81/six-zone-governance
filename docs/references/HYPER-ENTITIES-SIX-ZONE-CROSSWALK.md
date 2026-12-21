# Hyper-Entities Crosswalk — Six-Zone Model

**Date:** 2026-12-21
**Source:** Foresight Institute existential-hope-archive, examples/hyper-entities/ (commit 98d4253). Methodology v1.0 (2026-01-14). Extraction pipeline: 490K words scanned across 109 sources, 188 candidates extracted, scored on Stage 1 (9 axes) + Stage 2 (13 dimensions) + Stage 3 (d/acc, 4 dimensions). 19 Tier One, 170 Tier Two, clustered into 12 thematic groups.
**Method:** Map the hyper-entity detection-and-scoring pipeline onto the six-zone architecture. Each scoring axis and Stage 2 dimension tagged to the zone it most directly serves. Tags are primary-zone assignments; several axes span zones.
**Limitation:** The twelve thematic group names from the clustering stage could not be retrieved — the scored dataset (scored_hyper_entities.json, ~1.6MB) exceeds the GitHub API file-fetch limit, and code search returned no group-name references. Group names are flagged as pending backfill below. Do not treat the cluster count as verified taxonomy.

---

## Conceptual Reference — The Pre-Real Effect

A hyper-entity is a coherent, future-instantiated system that does not yet exist, but is treated as if it will; whose realization would create a new stable action space for humanity; and which already reorganizes coordination, investment, and narrative around its anticipated existence. Three characteristics: non-existent but treated as real; creates new action spaces; pre-real effects already in motion.

Historical examples given: the Internet pre-1990s, Space Exploration in the 1950s-60s, AGI today.

**Why it frames this crosswalk:** A hyper-entity is governance-relevant *before it exists*. The six-zone model is built to govern systems that act — hyper-entities act on the world through anticipation alone, reorganizing capital and institutions around something that isn't there. That makes them the purest test case for the model: if the zones can't govern a system that doesn't exist yet, they can't govern anything. The Klara frame from the Foresight-Cosmos crosswalk sharpens here — a hyper-entity is a collective Klara: humanity devoted to something it cannot yet comprehend, mistaking narrative gravity for demonstrated capability.

- Source repo: https://github.com/foresightinstitute/existential-hope-archive/tree/main/examples/hyper-entities
- Methodology: examples/hyper-entities/METHODOLOGY.md
- PROMPTS.md: full extraction pipeline, six stages, schemas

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

Thinnest mapping. Hyper-entities are defined at the civilizational scale — there is no deployment-level control surface in the methodology. The closest adjacency is the d/acc Defensive axis (Stage 3): whether the entity helps people protect themselves. A hyper-entity that scores high on Defensive but the capability is captured by a single actor inverts the axis.

**Gap:** No zone-2 equivalent. The methodology has no concept of local deployment, personal hardware, or user-authored constraints on a hyper-entity's realization. Sovereignty is assumed to be a property of the eventual system, not of the anticipation phase.

---

## Zone 3 — Cross-Network Interoperability (agent-to-agent + agent-to-human)

The Coordination Gravity axis (Stage 1) is Zone 3's native dimension: solo interest (0) through global coordination (3). Pre-real effects (Stage 1, axis 9) measure institutions reorganizing — which is interoperability at the institutional layer, not the agent layer.

| Pipeline element | Zone 3 function |
|---|---|
| Coordination Gravity axis | Measures org clustering before the entity exists |
| Pre-real Effects axis | Measures institutional reorganization as evidence |
| Extraction Stage 1 (Candidate Identification) | Scans across 109 sources — cross-source interoperability of the detection layer itself |

**Pattern:** The pipeline is itself a cross-network system — 109 sources, one extraction process, shared schemas in PROMPTS.md. But it detects coordination gravity; it does not *govern* inter-agent coordination around a hyper-entity's realization. Agent Village (Foresight) is the field site where hyper-entities would actually be negotiated between agents; the methodology has no bridge to it.

---

## Zone 4 — Movement Log & Provenance (traceability of actions and claims)

The Evidence stage (Extraction Stage 5) extracts specific quotes and context from source material for every qualified entity. This is claim-level provenance for futures — who said what, from which source, in service of which score.

| Pipeline element | Zone 4 function |
|---|---|
| Evidence extraction (Stage 5) | Quote-level provenance for scoring claims |
| 109 sources / 188 candidates | Source registry — which corpus produced which entity |
| PROMPTS.md schemas | Reproducible extraction — the method is the audit trail |

**Gap:** Provenance covers the *scoring claims*, not the *actions* a hyper-entity's realization would take. TINSEL-style cryptographic action provenance (from the Foresight-Cosmos crosswalk) has no equivalent for anticipated futures. You can trace why a candidate scored 19; you cannot trace what a Tier One entity did to earn its narrative centrality.

---

## Zone 5 — Local Governance & Consent (human-in-the-loop structures)

Stage 3 (d/acc) is Zone 5's core. Four dimensions, 0-5 each, max 20: Democratic, Decentralized, Defensive, Differential. The Democratic axis explicitly scores whether the entity enables collective decision-making or concentrates it in elites. The Human Agency Impact dimension (Stage 2) scores whether the entity expands or compresses human choice — the consent question stated as an impact axis.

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

**Key finding:** Foresight built the most sophisticated *detection* layer for pre-existential risk in the corpus — 13 dimensions explicitly including governance lag and irreversibility — and zero *escalation machinery*. The Stage 2 table says "higher scores indicate greater impact/risk/priority" but provides no path from a high Governance Lag score to a human decision point with authority to slow or redirect. Detection without routing is the Zone 6 gap restated at civilizational scale. The T1–T8 trigger registry is precisely the missing layer: deterministic conditions under which a hyper-entity's trajectory forces human intervention.

---

## Cross-Pipeline Pattern Summary

| Zone | Hyper-entity pipeline coverage | Structural or evaluative? | Funded escalation? |
|---|---|---|---|
| 1. Constitutional Kernel | Stage 1 rubric (9 axes) | Evaluative (overridable) | No |
| 2. Local Sovereignty | None | — | No |
| 3. Cross-Network Interop | Coordination Gravity + Pre-real Effects axes | Evaluative | No |
| 4. Movement Log & Provenance | Evidence extraction (Stage 5) | Structural (quote-level) | No |
| 5. Local Governance & Consent | Stage 3 d/acc (4 dims) + Human Agency Impact | Evaluative | No |
| 6. Feedback/Escalation/Remediation | Stage 2 trigger dimensions (Governance Lag, Irreversibility, etc.) | Detects only | **No** |

## Key Finding

The hyper-entity pipeline is a complete *epistemic* stack — detect, qualify, score, evidence, align-with-values — and an absent *political* stack. It can tell you that AGI (score: qualifies) has high Governance Lag and high Irreversibility. It cannot tell you what happens next. The six-zone model's Zone 6 (T1–T8) plus the right-to-leave pattern are the unfunded hole at the civilizational layer, exactly as they were at the deployment layer in the Foresight-Cosmos crosswalk. The pattern repeats: detection is funded; escalation is not.

## Thematic Groups — Pending Backfill

The clustering stage produced 12 thematic groups from the 188 candidates. Group names were not retrievable: scored_hyper_entities.json exceeds API fetch limits and code search found no inline references. When the raw file is accessible (clone locally or raise API limits), backfill this section with group names and per-group zone distributions. Hypothesis: groups will cluster around AGI, biotech, climate, space, decentralized systems, and narrative/institutional forms — but this is unverified.

## Open Questions for Next Iteration

1. Can Stage 2's Governance Lag and Irreversibility dimensions be converted from 0-5 scores into T1–T8 trigger thresholds — e.g., Governance Lag ≥4 AND Irreversibility ≥4 fires T3 (authority challenge)?
2. The d/acc Differential axis asks "should this be accelerated" — that is a consent question. Does it belong in Zone 5 (evaluative) or Zone 6 (trigger: acceleration without consent fires escalation)?
3. Hyper-entities reorganize institutions *before existing* — does Zone 1's kernel need a pre-existence variant, gating not the entity but the *narrative* that precedes it?
4. The 12 thematic groups, once retrieved, should be cross-walked individually — some groups may map cleanly to zones while others (narrative lock-in clusters) may expose a Zone 6 subtype for story-level escalation.
5. Bridge to Agent Village: 500+ participants with personal agents is the only live field site where hyper-entity anticipation is negotiated between agents. No pipeline element references it.

---

*Crosswalk generated 2026-12-21 from Foresight existential-hope-archive commit 98d4253. Methodology v1.0 treated as verified documentation; extraction results (188 candidates, 19 Tier One) treated as pipeline outputs, not validated findings. Thematic group names pending backfill from raw scored dataset.*