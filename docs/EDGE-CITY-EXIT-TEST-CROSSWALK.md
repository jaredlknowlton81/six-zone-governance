# Edge City Exit Test — Technical Crosswalk
## Crosswalk against canonical T1 adapter, right-to-leave, and six-zone source documents
**Date:** 2026-12-21
**Baseline documents:**
- `edge-city-exit-test-specification.md` (this repo, v0.1)
- `docs/SOVEREIGN-NODE-GOVERNANCE-SPEC.md` (this repo, v0.1)
- `docs/EXIT-COST-TEST-T1-MAPPING.md` (this repo)
- `RIGHT-TO-LEAVE-BRIDGE.md` (this repo)
- `ZONE-7-EXIT-REMEDY-PATHWAY.md` (this repo)
- `research/agent-village/t1-exit-event-schema-dec-2026.md` (pi-brain)
- `research/agent-village/exit-transfer-addendum.md` (pi-brain)

---

## 1. T1 Acceptance Criteria Mapping

The Edge City spec's Section 6 inherits all six T1 acceptance criteria from the sovereign-node spec:

| T1 criterion | Edge City implementation | Delta |
|---|---|---|
| Timestamped provenance | Withdrawal and subsequent operations recorded | None — direct inheritance |
| Credential revocation | Agent and participant credentials revoked on request | Edge City adds tested-not-merely-requested requirement |
| Dependent-service notification | All identified dependent services notified | Edge City adds: unanswered notification cannot count as success |
| Verified termination | Revoked authority cannot be exercised | None — direct inheritance |
| Immutable audit | Append-only event history with corrections | Edge City adds: corrections as additional events, never silent rewrites |
| Explicit unresolved state | Failed operations stay open as UNRESOLVED | None — direct inheritance |

**Genuine extension:** Edge City adds a seventh exit event the homestead T1 treats as out of scope — **residual obligation reconciliation**. The homestead schema scopes obligations outside the adapter; Edge City makes them a first-class, evidence-bearing exit event. This is an extension, not a conflict.

## 2. Schema Field Crosswalk (pi-brain T1 YAML)

The Edge City five pillars collapse into the schema's three portable domains plus two physical holdings:

| Edge City pillar | pi-brain schema domain | Mapping notes |
|---|---|---|
| Housing | Outside schema scope (physical/logistical) | Same treatment as pi-brain schema |
| Livelihood | Outside schema scope | Same treatment |
| Memory | `memory.*` fields | Data withdrawal event covers portable, transferred, provenance_intact, gap_manifest_present as sub-indicators of one pillar |
| Identity | `identity.*` fields | Edge City adds attribution preservation and challenge-right; schema covers only the portable file and red lines |
| Infrastructure | `infrastructure.*` fields | Edge City adds dependency map and named service operator; schema leaves these implicit |

**Key asymmetry:** The pi-brain schema's Identity and Memory domains are artifact-level (files that transfer). Edge City's Identity and Memory pillars are social-level (representation, attribution, community records). The artifact layer is necessary but not sufficient for the social layer.

## 3. Derivation Rule — Conjunction Discipline

The pi-brain schema's `meaningful_exit_pass` is a **strict conjunction**: all required fields true, no partial credit. Edge City's PASS rule is equivalent in spirit — all five pillars, all three invariants, all T1 events verified — but its pillar language (observable indicators + FAIL conditions) could be read as allowing a pillar to pass on aggregate while one FAIL condition hides inside it.

**Recommendation:** Edge City should adopt explicit conjunction language: a pillar PASSES only when every observable indicator is satisfied AND no FAIL condition is triggered. Aggregate scoring across indicators is prohibited.

## 4. Four Transfer Outcomes Matrix

Edge City's four states (REQUESTED, PROCESSING, VERIFIED_TERMINATED, UNRESOLVED) are **event-lifecycle states**. The pi-brain matrix measures **what survives departure**:

| Identity | Memory | Classification |
|---|---|---|
| Survives | Survives | Full transfer candidate |
| Survives | Fails | Degraded continuity |
| Fails | Survives | Constitutional integrity failure |
| Fails | Fails | Severance failure |

**Recommendation:** Edge City should adopt this matrix for the Memory and Identity pillars. Its current pillar language does not distinguish "agent memory transferred but provenance broken" from "full memory loss" — a distinction that directly governs the INDETERMINATE ruling.

## 5. Zone 7 and Zone 8

Edge City's seven-step remedy protocol is verbatim the Zone 7 closure process. One addition: Step 4 mandates named owner, budget, deadline, **verification method**, and **escalation contact** as explicit fields. The existing ZONE-7 doc says "secure funding, responsibilities, and timelines" but does not require verification method or escalation contact.

Zone 8's ten escalation triggers expand T10–T12 with seven more. The structurally important one: *the organization being evaluated cannot be the sole authority deciding whether its own unresolved failures are acceptable.* This answers the standing T1 open question (EXIT-COST-TEST-T1-MAPPING.md) — Edge City resolves it with structural independence of review rather than hoping engineering closes the gap.

## 6. Omelas Test

No equivalent exists in the homestead stack. It is the structural-harm supplement the five pillars cannot capture: who benefits, who bears costs, can affected parties refuse without retaliation, does withdrawal change the underlying arrangement. **Placement:** Zone 7 diagnostic input, not a pillar. It supplements; it does not replace.

## 7. Validation Plan Alignment

| Edge City test | Sovereign-node experiment | Relationship |
|---|---|---|
| Test A — Human departure | Experiment A (energy sovereignty) | Social analog: withdrawal under resource constraint |
| Test B — Agent revocation | Experiment C (governance enforcement) | Direct: revocation + attempted re-execution |
| Test C — Data withdrawal | Experiment B (compute sovereignty) | Analog: access survives infrastructure loss |
| Test D — Dependency failure | — | Unique to Edge City: proves INDETERMINATE is reachable |
| Test E — Institutional abandonment | Experiment D (integrated resilience) | Analog: coherence under organizer removal |
| Test F — Reversal | — | Unique: detects post-closure reversal of protected gains |

Test D is the cleanest falsification test in either document: it proves the system can say "not complete" rather than silently passing.

## 8. Gaps Surfaced

1. **Agent/participant inspection right** — pi-brain schema gives the agent the right to inspect the export and challenge omissions. Edge City has no equivalent for participants inspecting the exit record before closure.
2. **Hash-commitment step** — pi-brain requires pre-export hash commitments in the movement log. Edge City's audit is append-only but does not require hash commitments.
3. **Degraded-continuity intermediate** — pi-brain defines MEMORY.md-only transfer as degraded continuity with explicit reconstruction rules. Edge City has no intermediate state between full memory withdrawal and total loss.
4. **Anti-diffusion floor vs. anti-diffusion in homestead** — Edge City's six protections are more explicit than the homestead's Anti-Diffusion Floor section, which lists safeguards without the six-point enumeration.

## 9. Status

Crosswalk complete as of 2026-12-21. No historical PASS/FAIL determination authorized. Next gate: incorporate conjunction-discipline language and the four-outcome matrix into edge-city-exit-test-specification.md v0.2.

---

## 10. Section Fourteen — The Maintainer Independence Test
**Added:** 2026-12-27
**Cross-reference:** `research/sovereign-node/bootstrap-exit-independence-test.md` (pi-brain)

Proposition: a system's apparent integrity may depend on invisible human sacrifice.

Three survival tiers, increasingly demanding:
- **Tier one:** the node survives departure of its founder.
- **Tier two:** the node survives departure of its maintainers.
- **Tier three:** the node survives departure of everyone who currently cares about it.

Tier three is the falsifiable core. Test question: can the people who keep the system alive leave without being made responsible for its death?

Pass conditions: essential functions preserved, records intact, governance legitimacy continuous, meaningful exit rights unimpaired, no obligation transferred to unwilling replacements.

Fail conditions: functions degrade into an obligation trap, records become inaccessible, legitimacy collapses into personal charisma, or departure is experienced as betrayal — the Rewarding failure mode.

Connects to Test A and Test B through the shared axis of whether integrity is structural or affective, and to the T1 adapter through step seven: an unresolved state caused by maintainer withdrawal is a legitimacy finding, not a mechanical failure.

**Distinction from Test E:** Test E asks whether coherence survives when the organizer is pulled; tier three asks whether the system survives when everyone who loves it walks — a wider, affective condition, not a duplicate.

**Standing research question (FILM-MAPPINGS):** Does the Maintainer Independence Test's tier-three condition — system survival after withdrawal of all emotionally invested labor — collapse Rewarding's care-direction T1 failure and The Cycle of Love's emergent-kindness exit into a single class, or do they remain distinct because one is infrastructure that captures and the other is infrastructure that was never built?
