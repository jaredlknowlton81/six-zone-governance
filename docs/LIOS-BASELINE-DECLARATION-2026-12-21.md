# LIOS Baseline Declaration — December 21, 2026

**Source:** Governance and evidence audit of LIOS-ARCHITECTURE-ANALYSIS.md
**Date:** 2026-12-21
**Status:** Reference baseline — read-only declaration, no file modifications to source material

---

## Purpose

This declaration establishes the December 21, 2026 state of the LIOS Architecture Analysis as the governance baseline for subsequent work that treats LIOS as a candidate reference implementation. It records what was verified, the normative relationship between LIOS and the six-zone framework, and the rule that the six-zone repo remains the compliance target rather than the reverse.

## Scope

The audit covers the single analysis document relative to the six-zone architecture, ETHICS.md, ACCOUNTABILITY.md, and the Three Invariants. It does not constitute independent verification of any live LIOS implementation or poster beyond the v0.1 description already recorded.

## Verified Conclusions

### 1. Architectural integrity
The analysis correctly treats LIOS as a v0.1 candidate and snapshot analysis, not a normative source. The six-zone repo is explicitly stated to remain the compliance target that LIOS must earn against. No silent elevation of LIOS layer definitions, footer principles, or hardware-placement decisions into the locked constitution was found.

### 2. Zone separation
Crosswalk mappings (Personal Agentic Intermediary → Zone 0 / Kernel; Distributed Intelligence → Zone 3; Agency/Authority → Kernel + right-to-leave; Memory → Pi-Brain; Human Agency → ETHICS.md; Accountability → ACCOUNTABILITY.md) are labeled as equivalents for analysis, not as authoritative redefinitions. Layer 5 authority decisions and the Apple Watch placement remain design notes inside the analysis. No unauthorized transfer of definitional authority was identified.

### 3. Evidence discipline
Source is dated 2026-12-19 and framed as snapshot analysis of a poster (v0.1). Design posture and risk-to-watch (architecture optimizing for its own diagram) are stated openly. Next-step recommendation (prototype Layer 1 first; freeze six-zone as compliance target) is explicit rather than assumed complete.

## Locked Decisions (as of this baseline)

- LIOS is a reference-implementation candidate only; it does not define or amend the six-zone framework.
- Six-zone remains the normative compliance target.
- Hardware acquisition (Apple Watch example) is treated as a Layer 1 provisioning + Layer 5 commitment decision inside the analysis, not as a repo-level policy.
- Footer principles (Safety, Privacy, Transparency, Accountability, Equity, Human Agency) are mapped for alignment checking, not imported as new invariants.

## Tracked Open Items

| Severity | Item |
|----------|------|
| High | Confirm whether any live LIOS prototype exists that would require a fresh compliance check against this baseline |
| High | Decide if Layer 1 prototype results should trigger a new LIOS snapshot under the series convention |
| Medium | Map LIOS Layer 5 Authority more tightly against Zone 1 non-delegable invariants and T1 exit |
| Medium | Evaluate whether LIOS "Evaluation of Evaluation" (Layer 2) has a counterpart in Zone 4 / Zone 6 evidence discipline |
| Lower | Track poster version increments beyond v0.1 |

## Disposition

Analysis status accepted as complete for the current baseline. Outstanding items retained as explicitly tracked work. Locked decisions (especially the direction of compliance — LIOS earns against six-zone, not the reverse) are not to be reopened solely to close mapping or prototype gaps.

This declaration and the audited LIOS analysis constitute the December 21, 2026 reference baseline for subsequent governance work that engages LIOS as a candidate implementation.
