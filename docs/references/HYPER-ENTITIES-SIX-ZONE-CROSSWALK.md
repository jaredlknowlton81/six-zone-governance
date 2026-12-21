# Hyper-Entities Crosswalk — Six-Zone Model

**Date:** 2026-12-21 (reconciled with local extraction)  
**Source:** Foresight Institute existential-hope-archive, examples/hyper-entities/ (commit 98d4253). Methodology v1.0 (2026-01-14).  
**Method:** Map the hyper-entity detection-and-scoring pipeline onto the six-zone architecture.  
**Related:** `HYPER-ENTITIES-AXIS-NORMALIZATION-SPEC.md` (v0.3), `HYPER-ENTITIES-NORMALIZATION-DESIGN-REVIEW.md`

---

## Methodology vs Observed Schema (Critical Distinction)

Local extraction of `curated.json` (2026-12-21) established a hard distinction that must be observed in all downstream work:

| Layer | Claimed by Methodology / PROMPTS | Observed in curated.json |
|-------|----------------------------------|--------------------------|
| Entity count | 189 candidates / 170 Tier Two | **188** / **169** |
| Stage 1 (9 axes, 0–3, threshold 18/27) | Core qualification kernel | **Not present** as structured fields |
| Stage 2 (13/14 impact dimensions) | Includes Governance Lag, Irreversibility, etc. | **Not present** as structured numeric fields |
| Stage 3 (d/acc) | Four dimensions | **Present** (Democratic, Decentralized, Defensive, Differential) |
| Transformative | — | **Present** (0–5) |
| Composite | — | **Present** (d/acc total + transformative) |
| Tier One selection | Related to Stage 1 threshold | **Separate curation** (d/acc + transformative + foresight connection + TRL + consensus) |

**Hard rule:** The 18/27 Stage 1 qualification threshold and the Tier One curation rules are separate decision mechanisms. They must not be collapsed or treated as equivalent.

All zone mappings below distinguish *methodology-described* apparatus from *observed* data.

---

## Conceptual Reference — The Pre-Real Effect

A hyper-entity is a coherent, future-instantiated system that does not yet exist, but is treated as if it will; whose realization would create a new stable action space for humanity; and which already reorganizes coordination, investment, and narrative around its anticipated existence.

Three characteristics: non-existent but treated as real; creates new action spaces; pre-real effects already in motion.

Historical examples: the Internet pre-1990s, Space Exploration in the 1950s-60s, AGI today.

**Why it frames this crosswalk:** A hyper-entity is governance-relevant *before it exists*. The six-zone model is built to govern systems that act — hyper-entities act on the world through anticipation alone. That makes them the purest test case for the model. A hyper-entity is a collective Klara: humanity devoted to something it cannot yet comprehend, mistaking narrative gravity for demonstrated capability.

- Source repo: https://github.com/foresightinstitute/existential-hope-archive/tree/main/examples/hyper-entities
- Methodology: examples/hyper-entities/METHODOLOGY.md
- PROMPTS.md: full extraction pipeline, six stages, schemas
- Scored dataset: examples/hyper-entities/data/curated.json (188 candidates)

---

## Zone 1 — Constitutional Kernel (hard-coded invariants)

**Methodology-described:** Stage 1 nine-axis qualification table (0–3 each, max 27, threshold ≥18). Closest thing in the corpus to a non-overridable invariant.

**Observed:** The nine-axis scores are not present in curated.json. The operational ranking surface is the native composite (d/acc total + transformative).

**Gap (unchanged in kind):** Even the methodology’s kernel is a scoring rubric, not an enforcement layer. Nothing prevents a sub-threshold candidate from attracting funding and narrative. The six-zone Zone 1 asks for invariants the system cannot reason around; the pipeline produces invariants researchers can override with “strong justification.”

**Values bias finding:** Tier One concentration follows the Democratic axis almost perfectly (5 of 19 in Decentralized & Democratic Institutions). The qualification / curation process is not neutral with respect to values. No zone currently audits the kernel for that.

---

## Zone 2 — Local Sovereignty (deployment-level control)

Thinnest mapping. Hyper-entities are defined at civilizational scale. Closest adjacency is the observed d/acc Defensive axis: whether the entity helps people protect themselves. Ecological & Regenerative Systems shows Defensive peaks.

**Gap:** No concept of local deployment, personal hardware, or user-authored constraints on a hyper-entity’s realization during the anticipation phase.

---

## Zone 3 — Cross-Network Interoperability

**Methodology-described:** Coordination Gravity and Pre-real Effects axes (Stage 1).

**Observed:** Coordination signals are implicit in the clusters International Governance & Coordination and AI-Mediated Deliberation & Collective Intelligence.

The pipeline itself is a cross-network system (109 sources → one extraction). It detects coordination gravity; it does not govern inter-agent coordination around a hyper-entity’s realization. Agent Village remains the unlinked field site.

---

## Zone 4 — Movement Log & Provenance

**Observed and strong:** Evidence extraction (Stage 5) provides quote-level provenance for scoring claims. PROMPTS.md schemas make the method itself the audit trail.

**Gap:** Provenance covers scoring claims, not the actions a hyper-entity’s realization would take. No TINSEL-style action provenance for anticipated futures.

**Earlier schema-inconsistency finding** is partially superseded: the *observed* records are on a unified schema. Residual inconsistency may exist in intermediate or unpublished scoring runs, but it is not the primary blocker.

---

## Zone 5 — Local Governance & Consent

**Observed and strong:** Native d/acc (Democratic, Decentralized, Defensive, Differential) is the governance-and-consent layer. Differential (“should this be accelerated”) is a consent-to-accelerate question.

**Pattern:** d/acc is evaluative, not structural. It scores whether a hyper-entity would be good for human agency; it provides no mechanism for humans to consent to, refuse, or exit a hyper-entity’s trajectory. The right-to-leave pattern has no counterpart here.

---

## Zone 6 — Feedback, Escalation & Remediation (T1–T8)

**Methodology-described:** Stage 2 dimensions (Governance Lag, Misuse Asymmetry, Irreversibility, Power Concentration, Path Dependency, Narrative Lock-In, Externality Magnitude, etc.) function as natural trigger conditions.

**Observed:** These dimensions are not present as structured fields. Therefore deterministic T1–T8 firing on Governance Lag ≥ X or Irreversibility ≥ Y is currently blocked.

**Key finding (still valid):** Foresight built a sophisticated *detection* layer and zero *escalation machinery*. Detection without routing is the Zone 6 gap restated at civilizational scale. The T1–T8 registry remains the missing political layer.

**Rule:** Do not treat missing Stage 2 values as zero.

---

## Cross-Pipeline Pattern Summary

| Zone | Methodology coverage | Observed data | Structural or evaluative? | Funded escalation? |
|------|----------------------|---------------|---------------------------|--------------------|
| 1. Constitutional Kernel | Stage 1 nine-axis rubric | Composite / d/acc ranking surface | Evaluative (overridable) | No |
| 2. Local Sovereignty | None (Defensive adjacency) | Defensive axis only | — | No |
| 3. Cross-Network Interop | Coordination Gravity + Pre-real Effects | Cluster signals | Evaluative | No |
| 4. Movement Log & Provenance | Evidence extraction (Stage 5) | Quote-level provenance present | Structural (claims) | No |
| 5. Local Governance & Consent | Stage 3 d/acc + Human Agency Impact | d/acc fully present | Evaluative | No |
| 6. Feedback / Escalation | Stage 2 trigger dimensions | **Missing** | Detects only (when present) | **No** |

## Key Finding

The hyper-entity pipeline is a complete *epistemic* stack and an absent *political* stack. It can surface that a candidate has high narrative centrality and high composite score. It cannot route a high Governance Lag or Irreversibility condition into a human decision point with authority to slow or redirect — because those fields are not in the data, and even if they were, no escalation machinery exists. Detection is funded; escalation is not.

---

## Thematic Groups (12 of 12) — Observed Counts

| # | Thematic Group | Tier 1 | Tier 2 | Total | Native zone(s) |
|---|---------------|--------|--------|-------|----------------|
| 1 | AI Safety, Alignment & Governance | 3 | 28 | 31 | Zone 4 + Zone 6 |
| 2 | Scientific Research & Knowledge Infrastructure | 1 | 24 | 25 | Zone 4 |
| 3 | Education, Development & Human Flourishing | 1 | 18 | 19 | Zone 5 |
| 4 | Biotech, Medicine & Life Extension | 0 | 19 | 19 | Zone 1 + Zone 6 |
| 5 | Decentralized & Democratic Institutions | 7 | 11 | 18 | Zone 1 + Zone 5 |
| 6 | AI-Mediated Deliberation & Collective Intelligence | 3 | 15 | 18 | Zone 3 |
| 7 | Neurotechnology & Brain-Computer Interfaces | 2 | 11 | 13 | Zone 5 + Zone 2 adjacency |
| 8 | International Governance & Coordination | 1 | 11 | 12 | Zone 3 + Zone 6 |
| 9 | Economic Systems & Resource Distribution | 0 | 12 | 12 | Zone 3 + Zone 5 |
| 10 | Ecological & Regenerative Systems | 1 | 7 | 8 | Zone 2 adjacency |
| 11 | Nanotechnology & Advanced Manufacturing | 0 | 7 | 7 | Zone 1 |
| 12 | Energy, Environment & Planetary Systems | 0 | 6 | 6 | Zone 6 |
|   | **Total** | **19** | **169** | **188** | |

Tier One density remains highest in Decentralized & Democratic Institutions (7). The values-bias observation stands.

---

## Open Questions (Updated)

1. Should the native d/acc + transformative composite become the *operational* Zone 1 scoring surface for hyper-entities, with the nine-axis set retained as contingent enrichment?
2. Can Stage 2 dimensions (especially Governance Lag and Irreversibility) be recovered or re-scored from the existing evidence quotes?
3. Does Zone 1 require a neutrality audit on the kernel / curation process given the observed Democratic-axis concentration in Tier One?
4. The d/acc Differential axis (“should this be accelerated”) is a consent question — Zone 5 evaluative or Zone 6 trigger?
5. Bridge to Agent Village remains unbuilt. AI-Mediated Deliberation & Collective Intelligence is the nearest cluster.
6. Hyper-entities reorganize institutions before existing — does Zone 1 need a pre-existence / narrative-gating variant?

---

*Crosswalk reconciled 2026-12-21 with local extraction findings. Methodology v1.0 treated as verified documentation of intent; curated.json treated as the authoritative observed scoring surface. Stage 1 nine-axis and Stage 2 trigger dimensions are methodology-described but not present in the scored dataset. Stage 1 threshold and Tier One curation are permanently separate mechanisms.*
