# ZONE_7_CONTEST_CLOSURE.md
**Status: Appendix — Section 13.13 candidate, not yet integrated into SPEC.md**
**Branch: zone-7-contest-closure**
**Baseline: December 13, 2026**

---

## 13.13 The Right to Contest Closure

**Origin:** Promoted from ZONE_7_INSPIRATION.md, December 13, 2026. Addresses the gap Section 8's closure protocol leaves open: verification confirms the promised remedy happened; it does not confirm the remedy addressed the harm.

A governance system cannot declare a failure repaired merely because the responsible authority has completed its prescribed remedy. The party whose agency was violated retains the ability to challenge whether the remedy was adequate.

### Three requirements

1. The harmed party can contest closure.
2. An independent reviewer evaluates the contest.
3. The original authority cannot unilaterally dismiss the challenge.

### The distinction

- **Verification** asks: Did the promised remedy happen?
- **Contestability** asks: Did the remedy actually address the harm?

Section 13.8's verify stage answers the first. This section answers the second.

### Connection to restorative justice

Restorative practice says the harmed party participates in defining adequate repair during remediation. Contestability says the harmed party can challenge the system's claim that repair is complete after declaration. One is participatory; the other is adversarial. Zone 7 requires both.

### Routing

A contest fires as a T6-class event (Verified Contradiction) when the reviewer finds the remedy inadequate, with moral and structural cost routing per 13.3 to the actors who declared closure.

### Open questions

- What is the standing threshold — any party, or only the directly harmed?
- What is the reviewer's authority: recommend, reverse, or remand?
- Does contestability extend to agent stakeholders, and through what proxy?
- Is there a time limit, or does the right persist indefinitely?

---

## Integration notes for SPEC.md (Revision 5)

When transplanting locally:

1. Append this section after 13.12 in SPEC.md.
2. Bump header to Revision 5.
3. Replace the Zone 7 bullet in Section 8 Gap Analysis with: "Accountability and remedy (Revision 4): Zone 7 drafted — cost routing, anti-diffusion floor, meaningful-exit test, closure protocol, Right to Contest Closure (13.13). Not yet mapped to running enforcement substrate; the recursion question (13.11) and contestability standing threshold remain open."
4. Add Open Question 10: "(Revision 5) Can the Right to Contest Closure (13.13) be expressed as a Cedar forbid rule — no permit may close a remedy case while an active contest is unresolved — or does it require runtime support Zone 6 does not provide?"
