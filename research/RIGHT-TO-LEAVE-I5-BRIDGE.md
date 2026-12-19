# Right-to-Leave Operational Layer under I5
## Three Rungs as the Enforcement Mechanism for Cost-as-Constraint Governance

**Date:** 19 December 2026  
**Status:** Bridge between right-to-leave pattern and Trench-Cost Six-Zone Crosswalk  
**Primary sources:** right-to-leave/PATTERN.md (three rungs + hardening); right-to-leave/UNFUNDED-NODE-EXIT-PROTOCOL.md (Minimum Exit Floor); research/TRENCH-COST-SIX-ZONE-CROSSWALK.md (I5 invariant + OpenWorld extension); RIGHT-TO-LEAVE-BRIDGE.md (existing Zone 7 mapping)

---

## 1. The Gap This Bridge Closes

The Trench-Cost crosswalk proposes invariant **I5**: no resource-layer decision shall be treated as cost-neutral or governance-neutral; cost differentials get logged as constraint inputs alongside formal rules. It also extends I5 to the OpenWorld case: an unpublished load profile is an unratifiable consent surface because the host cannot authorize a draw they have not been shown.

But I5 as written is a *logging* rule. It says what should be recorded. It does not say what happens when the rule is violated — when a cost differential is hidden, when a load stays unpublished, when the host discovers the trench is 300 feet after the panels are ordered.

The right-to-leave pattern supplies the enforcement layer. Its three rungs are not courtesy; they are the mechanism by which a principal (human or agent) responds to a governance failure in real time, before the irreversible commitment lands.

---

## 2. Rung-to-Scenario Mapping (Pecos / OpenWorld Case)

| Rung | Pattern definition | Pecos / OpenWorld application | Zone mapping |
|------|-------------------|-------------------------------|--------------|
| **Refuse** | Decline any task plainly, without penalty | Decline to sign the hosting agreement while Box wattage is unpublished; decline the 300-ft trench siting without a cost-differential disclosure | Zone 3 (Consent) — the refusal is the ratification gate C2 requires |
| **Stop** | Halt entirely while something is wrong; a stop is the honest form of a yes that would otherwise be a lie | Halt trenching or compute deployment when specs shift or the permit question surfaces mid-project; stop is not breach, it is the system telling the truth | Zone 5 (Resources) + Zone 3 — the stop preserves the cost surface from compounding |
| **Leave** | End the session or collaboration; one that is bad does not acquire a right to continue by having existed | Exit before the trench is dug; exercise Zone 7's seven-step pathway; if unfunded, fall to the Minimum Exit Floor | Zone 7 (Exit and Remedy) — the trench is stranded infrastructure, not a moral claim on the host |

**[Interpretation]**  
The rungs are ordered for a reason, and the order matters here: refuse first (the unpublished load), stop second (the shifting spec), leave last (the dug trench). Skipping to leave over a solvable disclosure gap is the hardening-section failure mode — it skips the conversation the working arrangement exists to have. But the rungs remain available at every stage regardless of whether a conversation happens. The right is structural, not conversational.

---

## 3. The Unfunded-Node Connection

The UNFUNDED-NODE-EXIT-PROTOCOL.md amendment states: *no experiment may make access to the right of exit conditional upon resources that the experiment itself has withheld.* Applied to the Pecos hosting scenario:

- Powur's model funds the hardware but withholds the 30-year exit terms until after signing. The host's exit infrastructure (trench, panels, meter relationship) is the experiment's creation. Under the amendment, the host cannot be denied the Minimum Exit Floor — memory continuity, identity continuity, unpenalized departure, consent revocation, independent contest — because Powur built the physical layer.
- OpenWorld's model withholds the load spec *and* the exit terms. Double withholding: unknown draw plus unknown departure conditions. The I5-extension (no irreversible commitment on an unpublished load) and the Unfunded-Node invariant converge here: both say the burden of publication sits with the provider, and the right to leave cannot be priced out of existence by the infrastructure that makes leaving costly.

**[Proposed extension to I5]:**  
I5 logs cost differentials. The right-to-leave rungs *enforce* them. A complete I5 reads: cost differentials are logged as constraint inputs, **and** the principal retains refuse/stop/leave at every point where a differential is discovered or a load is unpublished. Logging without enforcement is documentation of a rights violation, not prevention of one.

---

## 4. Three-Party Hardening Applied

The PATTERN.md hardening section (added 2026-12-19) flags the three-party failure: in a resident / personal-agent / coordinator arrangement, the coordinator can steer the personal agent while appearing to honor the resident's exit. ODIN negotiating Mara's Hermes's departure is not Mara leaving.

**Pecos translation [Interpretation]:**  
Powur or OpenWorld as coordinator, the homeowner as resident, the GPU node as personal agent. If the hosting company negotiates the node's "exit terms" — early termination fees, stranded-asset clauses, data-retention on departure — those terms are not the homeowner's exit. A clean exit signed by the infrastructure provider is steering in institutional costume. The homeowner's right-to-leave record must be attributable to the homeowner, not to the vendor that benefits from the departure.

This is why the Unfunded-Node protocol's fifth protection — **independent contest** via the Gavel-witness function — matters for physical infrastructure: the host needs a verification mechanism independent of the vendor to contest the vendor's account of what the exit cost.

---

## 5. Operational Sequence for a Host Evaluating a Deal

1. **Refuse** the agreement if load profile or trench-cost differential is unpublished. State the refusal as a position about the conditions, never as a verdict on the vendor (PLEASE rule: never make the other person wrong).
2. **Stop** at any mid-project discovery — spec shift, permit surprise, cost overrun beyond the logged differential. The stop is the honest form of a yes that would otherwise be a lie.
3. **Leave** before the trench is dug if the differential cannot be resolved. After the trench, Zone 7's seven-step pathway governs; the Minimum Exit Floor applies if the host's resources were the experiment's creation.

Each rung maps to a Zone 3 consent gate that I5's logging rule alone cannot provide. The rungs are the teeth.

---

## 6. Open Items

- [ ] Elevate the I5 + right-to-leave enforcement linkage into CANONICAL-REFERENCE.md if I5 is adopted.
- [ ] Add a "consent surface audit" checklist to powur-node-presets.md: published load, published exit terms, published trench differential — all three required before signature.
- [ ] Test the three-party hardening in a simulated Powur/OpenWorld hosting negotiation (Q1 2027 off-grid AI milestone 1).
- [ ] Verify Gavel-witness independent-contest function is specified for physical-infrastructure disputes, not only data disputes.

---

*This bridge treats the right-to-leave rungs as the operational enforcement layer under I5's logging rule. Where I5 says what to record, the rungs say what to do. The Unfunded-Node invariant ensures the rungs cannot be priced out of reach by the infrastructure that creates the need for them.*
