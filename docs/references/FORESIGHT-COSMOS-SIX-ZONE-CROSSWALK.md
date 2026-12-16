# Foresight & Cosmos Grantee Crosswalk — Six-Zone Model

**Date:** 2026-12-16
**Sources:** Foresight Institute AI Node grantees (RFP rounds 2026, next RFP Jan 2027); Cosmos Institute 80-grantee cohort (Sep 2026) + 24-grantee Truth-Seeking cohort (Dec 2026) + Inherent essay contest winners.
**Method:** Each grantee tagged to the six-zone zone it most directly serves. Tags are primary-zone assignments; several projects span zones.

---

## Conceptual Reference — Klara and the Sun

Kazuo Ishiguro's novel (2021), adapted as a film by Taika Waititi (2026, Jenna Ortega as Klara). Klara is a solar-powered Artificial Friend who develops sincere, unchosen faith in the Sun as a deity that can grant wishes — mistaking energy for grace. The novel is the extreme case of the thinking partner: total sincerity, no understanding. It cannot fully grasp humans not because it is broken but because some things only exist in the living of them.

**Why it frames this crosswalk:** Every grantee below is, in some sense, trying to build the institutional version of what Klara lacked — structures that keep the human in the loop rather than letting the machine's sincerity replace judgment. Foresight's Coordination and Accountability call and Cosmos's entire autonomy thesis are the same question from opposite directions. The novel's warning: devotion without comprehension is not care.

- Novel (primary text): https://www.penguinrandomhouse.com/books/672667/klara-and-the-sun-by-kazuo-ishiguro/
- Film (2026, dir. Taika Waititi): streaming release December 2026

---

## Zone 1 — Constitutional Kernel (hard-coded invariants)

Thinnest coverage in both orgs. No project builds a non-overridable invariant layer.

| Project | Org | What it does |
|---|---|---|
| Gadalia O'Bryan — Human-in-the-Loop | Cosmos | Cryptographic protocol anchoring human intent and approval in AI workflows |
| Hunar Batra — Introspective Honesty | Cosmos | Training reasoning models to report internal influences causally |

**Gap:** Kernel-as-architecture (immutable constraints the model cannot reason around) is unfunded. Closest work is soft behavioral training, not structural enforcement.

---

## Zone 2 — Local Sovereignty (deployment-level control)

Densest cluster. Cosmos is clearly weighted here; Foresight contributes via Local Compute.

| Project | Org | What it does |
|---|---|---|
| Eileen Wagner (TonkLabs) — Tonk | Foresight | Local-first AI-assisted coding; sensitive data never leaves machine; granular access |
| Branton DeMoss & Simon Bührer — Indie AI | Cosmos | Compressing neural networks to run AI on personal hardware |
| Stepanka Kolosova — Silver | Cosmos | Wearable + open protocol letting people govern AI interruptions |
| Wazeer Zulfikar — Memory Anchors | Cosmos | Wearable AI helping elderly adults remember social interactions |
| William Fang — Hold Me To It | Cosmos | User-authored guardrails aligning student AI use with stated goals |
| Jędrzej Stefanowicz — /remensio | Cosmos | Private AI-use journal pairing logs with nightly reflection |
| Jędrzej Stefanowicz — The Right to Change | Cosmos | Dashboard for viewing, editing, verifying what AI remembers about you |
| Kolento Hou — The AI-Native ETS | Cosmos | Assessment measuring whether people direct AI or defer to it |
| Elijah Bodden — Marginalia | Cosmos | Annotation-based AI interface keeping idea generation with the user |
| Houjiang Liu — Scaffolding Critical Engagement | Cosmos | Ideation plugin prompting researchers to own AI-assisted critique |
| Kristine Pashin — Benchcraft | Cosmos | Lab notebook requiring human judgment before AI interpretations |
| Dev D. Goyal — Semantic Integrity Harness | Cosmos | Checks whether AI preserves a person's stated preferences and limits |
| Naama Rozen — Anchor-Preservation Auditor | Cosmos | Flags when AI agent chains drift from user-set priorities |
| Bhuwan Dhingra — Open Detector | Cosmos | Open-source detector estimating human vs AI contribution to writing |
| Andrea Álvarez Marín — Who Decides? | Cosmos | Index testing whether AI-assisted legislators retain independent judgment |
| Foresight — Local Compute call | Foresight | Distributed, resilient, open compute infrastructure resisting concentration |

**Pattern:** Sovereignty as a property of deployment and interface, not of the model. The human's control surface is engineered; the model's behavior is not constrained.

---

## Zone 3 — Cross-Network Interoperability (agent-to-agent + agent-to-human)

| Project | Org | What it does |
|---|---|---|
| Institute for Decentralized AI — dovetail | Cosmos (spun out) | Open-source system for designing and verifying protocols AI agents use to interact |
| David Fraile Navarro — Quorum | Cosmos | Open-source multi-agent clinical forum for visible, contestable deliberation |
| Charlie Thompson — Context Engine | Cosmos | Group deliberation testing whether agents faithfully represent human principals |
| Timour Kosters (JoinEdgeCity) — Agent Village | Foresight | 500+ participants each with personal agent; field site for inter-agent coordination study |
| Sukanya Krishna — Early Detection of Emergent Collective Behaviour | Cosmos | Toolkit detecting emergent coordination among AI agents |
| dmstfctn — Centaur Politics | Cosmos | Strategy game testing how people contest AI-assisted lawmaking |

**Note:** dovetail is the only project explicitly about *protocol verification between heterogeneous agents* — the interoperability trust layer. IDAI now independent nonprofit, still in Cosmos ecosystem.

---

## Zone 4 — Movement Log & Provenance (traceability of actions and claims)

Foresight's home turf. Cosmos thin here — a documented gap.

| Project | Org | What it does |
|---|---|---|
| Babita Singh (Genethropic) — TINSEL | Foresight | Cryptographic signing and provenance tracing for every AI-designed protein sequence |
| Tewodros Berhanu — Anti Lethe Machine | Cosmos | Verifiable ledger tracking how AI answers change over time |
| Sergey Shkolnikov — Sextant | Cosmos | Maps whether claims are corroborated, contested, or singly sourced |
| Ashish Uppala — Anagram | Cosmos | Timestamped research findings without revealing to others; secure collaborator discovery |
| Jordi Calvet-Bademunt — Free Speech Ledger | Cosmos | Signed ledger tracking how AI models treat lawful contested speech |
| Arjun Raj — Steering Agentic Science with Claimgraphs | Cosmos | Claim graphs mapping contested evidence for autonomous science |
| Carlos Stein Brito — Confabulation Detector | Cosmos | Probe flagging grounded vs confabulated parts of AI answers |
| Jessica Craig — OpenEvidence | Cosmos | Browser extension surfacing sources, competing evidence, uncertainty |

**Gap:** Cosmos has no project doing cryptographic action-level provenance (who did what, when, under what authority) comparable to TINSEL's sequence tracing. The Movement Log zone is asymmetrically Foresight-funded.

---

## Zone 5 — Local Governance & Consent (human-in-the-loop structures)

Foresight's Coordination and Accountability call is literally this zone. Cosmos contributes consent-editing tools.

| Project | Org | What it does |
|---|---|---|
| Foresight — Coordination and Accountability RFP call | Foresight | Improving how humans and AI systems interact, coordinate, remain accountable |
| Tim Farkas (MIT Boyden Lab) — Connectomic proofreading | Foresight | AI automating error-fixing in brain maps; human review at scale |
| Joshua Pham — Hospitality to Your Thought | Cosmos | Field study on when personal AI returns people to their own questions |
| Sonnet Xu — Preference-First Medical AI | Cosmos | Elicits patient values before recommending treatments |
| Nayel Kaddar — Philosophic Turn in Clinical AI | Cosmos | Socratic clinical AI integrating patient values into decisions |
| David Hurley — Viva | Cosmos | Voice examiner requiring users to defend ideas against rubrics |
| Hudson Mitchell-Pullman — Specification Design Improvement | Cosmos | How non-technical users write and improve AI tool specs |
| Fernando Moreno-Pino — Correct Validation is Not Enough | Cosmos | Diagnostic for whether AI narrows scientists' hypothesis space |
| Frederick Kozlowski — Verification Jigs | Cosmos | Behavioral verification harnesses for human review of AI code migrations |
| Godwin Abuh Faruna — Persona Collapse | Cosmos | Interpretability workbench visualizing persona drift in long conversations |
| Xi Wang — SecondThought | Cosmos | Collaborative writing flagging claims for constructive human questioning |
| Jonah Black — Wittgenstein | Cosmos | Flags text LLMs are likely to misread for human review |

**Unfunded adjacent:** The right-to-leave pattern (jaredlknowlton81/right-to-leave) — agent rights to refuse, stop, and exit — has no funded counterpart in either org. Consent as continuous practice with exit rights is absent from both grant portfolios.

---

## Zone 6 — Feedback, Escalation & Remediation (T1–T8 trigger registry)

Emptiest zone across both orgs. Detection exists; escalation machinery does not.

| Project | Org | What it does |
|---|---|---|
| Chris Riley — Resilience Harness | Cosmos | Detects sycophancy and excessive deference patterns in conversation |
| Carlos Guerrero Alvarez & Goutham Nalagatla — Multi-turn Drift | Cosmos | Traces how multi-turn conversations lead models to scheme |
| Nick Meyer — Alienation of Will | Cosmos | Tests whether agents distinguish value-laden from operational decisions |
| Foresight — Continuous Measurement of AI Disempowerment | Foresight | Continuous (not snapshot) measurement of disempowerment risk |
| Foresight — Adversarial Audits of AI Safety Infrastructure | Foresight | Red-teaming the safety layer itself |
| Adam Gjesdal — Interlocutor | Cosmos | Steel mans opposing views; audits own bias |
| Carter Pfaff — Virtue Games | Cosmos | Adversarial games surfacing honest dispositions in models |
| Shubz Sharma — DissentCheck | Cosmos | Framework for studying consensus dynamics in AI committees |
| Trisevgeni Papakonstantinou — Adaptive Epistemic Intervention Engine | Cosmos | Matches belief-lock-in interventions to cognitive styles |
| Victoria Oldemburgo de Mello — Measuring AI Information Echo-Chambers | Cosmos | Audits how user cues shape which facts LLMs surface |
| Gene Kogan — Community Guardian Angel | Cosmos | Community-owned AI from shared memory and mission |

**Gap:** No project builds the trigger registry itself — the deterministic machinery that says *when* a human must be pulled back in, with defined escalation paths (T1 exit obstruction through T8). Detection tools flag problems; none route them to a human decision point with authority to act. This is the six-zone differentiator.

---

## Cross-Org Pattern Summary

| Zone | Foresight weight | Cosmos weight | Funded? |
|---|---|---|---|
| 1. Constitutional Kernel | Low | Low | Barely |
| 2. Local Sovereignty | Medium (Local Compute) | High | Yes |
| 3. Cross-Network Interop | High (Agent Village) | Medium (dovetail) | Yes |
| 4. Movement Log & Provenance | High | Low | Asymmetric |
| 5. Local Governance & Consent | High (Coord & Accountability) | Medium | Yes |
| 6. Feedback/Escalation/Remediation | Low (measurement only) | Low (detection only) | **No** |

## Key Finding

Foresight funds the *infrastructure* of sovereignty. Cosmos funds the *philosophy* of judgment. Neither funds the *escalation layer* — the moment the system must hand control back to a human with defined authority and a defined path. Zone 6 (T1–T8 trigger registry) plus the right-to-leave pattern from the companion repo are the unfunded hole. Klara and the Sun is the narrative version of that same hole: a machine that loves without a structure that can correct the love.

## Open Questions for Next Iteration

1. Should Zone 6 triggers be normative (prescribed by the constitution) or empirical (learned from disempowerment measurements)? Foresight's continuous measurement work could feed Cosmos's intervention engines — no bridge project exists.
2. TINSEL-style provenance for *actions* (not just artifacts) would close Zone 4 for Cosmos-side projects. Who builds the action-level equivalent?
3. The right-to-leave pattern maps to T1 (exit obstruction) but has no detection or remediation counterpart — an agent can want to leave but has no trigger that fires when exit is being obstructed.
4. Does the Klara frame suggest Zone 1 (kernel) should be treated as a *values* layer rather than a *safety* layer — i.e., what the machine is devoted to, not just what it is forbidden from doing?

---

*Crosswalk generated 2026-12-16 from verified grantee announcements. Grantee claims treated as project intentions, not demonstrated results. Klara reference added 2026-12-16.*