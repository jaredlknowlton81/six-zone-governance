# Section 13 Diagram Companion — Zone 7 Accountability & Remedy

**Baseline:** Locked December 12, 2026. Companion to `SPEC.md` Section 13 and the visual diagram "Accountability & Remedy Layer — Proposed Zone 7."

**Purpose:** Reproduce the diagram as Mermaid without silently correcting or expanding Section 13, map every visual component to its exact subsection, and preserve the closure-path discrepancy rather than resolve it by assumption.

---

## Safeguard 1 — Baseline Fidelity

This file renders the diagram as published. No panel text is rewritten, no subsection content is added to the visual, and no discrepancy is "fixed" in the diagram itself. Where the diagram and prose differ, both are shown side by side under Safeguard 3.

## Safeguard 2 — Traceability Map

| Diagram Panel | SPEC.md Subsection | Notes |
|---|---|---|
| Title: Accountability & Remedy Layer — Proposed Zone 7 | 13.0 (section header) | Subtitle "A Cross-Cutting Constitutional Condition" is diagram-only framing; not a numbered subsection. |
| The Four Altitudes | 13.12 (revised altitude table) | Individual → Right to leave; Governance → Consent before authority transfer; Commune → Collective sovereignty without subordination; Accountability → Liability follows exercised power. |
| The Governing Principle | 13.2 | Verbatim: "The cost of preserving agency belongs to those who design, control, and benefit from the system — not to those it fails to protect." |
| Three Cost Classes & Owners | 13.3 | Material Cost → Zone that exercised blocking/enabling power. Moral Cost → Named actors who enabled or signed the transfer. Structural Cost → Designers of the failing seam. |
| The Floor — Anti-Diffusion Rule | 13.4 | "Responsibility may be distributed, but it cannot be extinguished. At least one accountable actor must be identified for each failure." |
| The Meaningful-Exit Test | 13.6 | Five holdings: Housing, Livelihood, Memory, Identity, Infrastructure (pass); Fail closed for certification, but never block withdrawal (fail condition). |
| Attribution–Obligation Binding | 13.7, 13.8 | Cedar declares, Generation co-signs, Gavel witnesses; each attribution linked to a remedy with deadline and verification. |
| The Two Kernel Invariants | 13.5 | (1) No authority becomes the sole interpreter of its own legitimacy. (2) No authority externalizes its failure onto the party it must protect. Sits alongside the existing sole-interpreter invariant from prior sections. |
| Routing to Existing Triggers (T1–T9) | 13.7 | Compensation, Attribution, Structural Repair, Viability, Reconciliation, Contradiction, Correlated Failure, Policy Freeze, Witness. |
| Closure: Contestable, Not Final | 13.8 | Seven-step lifecycle (see Safeguard 3 for compression difference). |
| The Recursion | 13.11 | "Every authority exercising accountability must remain subject to independent review. No one judges their own enforcement." |

## Safeguard 3 — Discrepancy Preservation: The Closure Path

**This is a substantive governance distinction, not a formatting difference.**

### Diagram version (7 steps, granular contest path)

1. Detect & Preserve
2. Attribute & Notify
3. Remedy
4. Verify
5. Provisional Closure
6. Contest
7. Final Closure or Reopen

The diagram keeps **Provisional Closure**, **Contest**, and **Final Closure or Reopen** as three distinct steps. The contest path is explicit and first-class: closure is provisionally granted, then contested, then either finalized or reopened.

### SPEC.md Section 13.8 version (compressed lifecycle)

13.8 collapses the same material into a seven-step lifecycle that inserts a **timestamp and deadline** requirement and merges provisional-versus-final closure. The contest step is retained but the provisional/final boundary is not drawn as a separate node.

### Why it matters

- The diagram treats the **contest window as a structural seam** with its own node — meaning a failure can sit in "provisional" state indefinitely if contested, and reopening is a named outcome, not an exception.
- Section 13.8's compression makes the contest step subordinate to the deadline machinery. A reader of the prose alone may infer that closure becomes final once the deadline passes, which the diagram does not permit.
- **Neither version is designated authoritative.** This file flags the difference; it does not resolve it. Resolution requires an explicit decision recorded in SPEC.md or a follow-on amendment.

## Annotations — Four Spec Additions (Not New Diagrammatic Principles)

These appear in Section 13 prose but have no panel in the diagram. They are recorded here as annotations so the visual stays clean while the prose additions remain traceable:

1. **13.1 Purpose statement** — Zone 7's stated purpose as the condition that makes the other three altitudes (Individual, Governance, Commune) enforceable. Diagram footer captures the gist ("Accountability is the condition that makes the other three altitudes enforceable") but 13.1 is the formal statement.
2. **Remedy deadlines (13.3)** — Thirty days for material cost, fourteen days for moral cost, sixty days for structural cost. Numeric, not visual.
3. **Closure escalation paths (13.8)** — Up to the Constitutional Kernel when lower-tier closure fails or is contested beyond threshold. Diagram shows contest/reopen but not the escalation ladder.
4. **Andor mapping (13.9)** — Luthen's cost absorption treated as permitted but not sufficient; the network's survival cost cannot be borne solely by the central handler. Diagram has no Andor reference.
5. **Honest-limit admission (13.10)** — The entire layer assumes the movement log (Zone 4) is trustworthy. If the log itself is compromised, Zone 7's attribution chain collapses. Diagram does not surface this dependency.

## Architectural Open Question — Cedar vs. Gavel for Cost-Routing

**Open question 8 in SPEC.md:** Can cost-routing (material → zone, moral → named actors, structural → designers) be expressed as Cedar forbid-permit pairs, or does it require a separate Gavel-style enforcement runtime?

- **Cedar's model** is policy-as-code: allow/deny decisions evaluated at decision points. Cost-routing is not a yes/no decision — it is an attribution-and-assignment operation that must fire *after* a failure is detected, name specific actors, and bind each to a remedy with a deadline. Cedar can express the *rules* but may not express the *runtime behavior* of attribution.
- **Gavel's model** is witness-and-enforcement: it observes, records, and can block. It is closer to what cost-routing needs — a runtime that watches for failures, attributes them per 13.3's class rules, and enforces the 13.8 lifecycle including the contest path.
- **The determining question:** Is Section 13 an *implementable governance layer* (Cedar-sufficient, policy-declarative) or still primarily a *normative framework* (Gavel-required, runtime-enforced)? If Cedar-sufficient, Zone 7 can ship as policy definitions. If Gavel-required, Zone 7 ships as a runtime component with Cedar as a subordinate policy source.
- **Current status:** Unresolved. No prototype exists for either path. The three custom seams noted in the repo README (Cedar↔W3C, Entra↔provenance, T3→Gavel) suggest the project is already leaning toward a hybrid, but cost-routing specifically has not been assigned.

## Rendering

```mermaid
graph TD
    Z7["Zone 7<br/>Accountability & Remedy<br/><i>A Cross-Cutting Constitutional Condition</i>"]

    subgraph altitudes [The Four Altitudes]
        A1[Individual<br/>Right to leave]
        A2[Governance<br/>Consent before authority transfer]
        A3[Commune<br/>Collective sovereignty without subordination]
        A4[Accountability<br/>Liability follows exercised power]
    end

    subgraph principle [The Governing Principle]
        GP["The cost of preserving agency belongs to those who design, control, and benefit from the system — not to those it fails to protect."]
    end

    subgraph costs [Three Cost Classes and Owners]
        C1[Material Cost<br/>Zone that exercised blocking/enabling power]
        C2[Moral Cost<br/>Named actors who enabled or signed the transfer]
        C3[Structural Cost<br/>Designers of the failing seam]
    end

    subgraph floor [The Floor — Anti-Diffusion Rule]
        F["Responsibility may be distributed, but it cannot be extinguished. At least one accountable actor must be identified for each failure."]
    end

    subgraph exit [The Meaningful-Exit Test]
        E1[Housing / Livelihood / Memory / Identity / Infrastructure — PASS]
        E2[Fail closed for certification, but never block withdrawal — FAIL CONDITION]
    end

    subgraph binding [Attribution–Obligation Binding]
        B1[Cedar declares]
        B2[Generation co-signs]
        B3[Gavel witnesses]
        B4[Each attribution linked to a remedy with deadline and verification]
    end

    subgraph invariants [The Two Kernel Invariants]
        I1[No authority becomes the sole interpreter of its own legitimacy]
        I2[No authority externalizes its failure onto the party it must protect]
    end

    subgraph routing [Routing to Existing Triggers T1–T9]
        R[Compensation · Attribution · Structural Repair · Viability · Reconciliation · Contradiction · Correlated Failure · Policy Freeze · Witness]
    end

    subgraph closure [Closure: Contestable, Not Final]
        CL1[1. Detect and Preserve]
        CL2[2. Attribute and Notify]
        CL3[3. Remedy]
        CL4[4. Verify]
        CL5[5. Provisional Closure]
        CL6[6. Contest]
        CL7[7. Final Closure or Reopen]
    end

    subgraph recursion [The Recursion]
        REC[Every authority exercising accountability must remain subject to independent review. No one judges their own enforcement.]
    end

    Z7 --> altitudes
    Z7 --> principle
    Z7 --> costs
    Z7 --> floor
    Z7 --> exit
    Z7 --> binding
    Z7 --> invariants
    Z7 --> routing
    Z7 --> closure
    Z7 --> recursion
    altitudes --> Z7
    costs --> binding
    binding --> closure
    closure --> recursion
    invariants --> Z7
```

---

*Footer from diagram preserved verbatim:* "Accountability is the condition that makes the other three altitudes enforceable. — Zone 7: Liability. Transparency. Repair."
