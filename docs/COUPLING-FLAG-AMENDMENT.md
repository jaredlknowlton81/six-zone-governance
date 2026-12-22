# Amendment: Coupling Flags vs Cascade Blocks
## Anti-Cascade Section Clarification — December 22, 2026

**Target:** SPEC.md Section 3 (anti-cascade invariant) and docs/ENERGY-STATE-CONTROLLER-INTERFACE-SPEC.md (Anti-cascade enforcement)
**Source:** EIT v0.2 simulator run (tests/eit_simulator.py) — Vector 2 surfaced a distinct failure mode.

---

## The Distinction

The anti-cascade invariant (`ΔA_i ⇔ ΔA_j`) as originally stated covers **cascade blocks**: an authorization change in domain i that would automatically propagate to domain j outside the event's explicit scope. The controller simulates downstream effects and blocks the actuation.

Vector 2 of the EIT simulator revealed a second, quieter failure mode that the invariant as stated does not catch:

**Coupling flags.** An entitlement is *scoped under* another domain — e.g., a water entitlement bound to the labor-commitment domain. When labor is revoked, the water entitlement does not get explicitly revoked. It simply stops being resolvable, because its scope binding points at a now-inactive domain. No cascade occurred. No block fired. The entitlement froze.

This is a different failure from collateral revocation:

| Property | Cascade block | Coupling flag |
|----------|--------------|---------------|
| Mechanism | Explicit revocation propagates | Scope binding becomes dangling |
| Detection | Simulation shows collateral ΔA_j | Entitlement survives but is unresolvable |
| Symptom | Wrong thing revoked | Right thing silently frozen |
| Fix | Block the actuation | Rebind scope before revocation, or require written acceptance |

## Rule

**Coupling must be evaluated before scope rebinding, never after.**

When a transition or exit event includes a domain that another entitlement is bound under:

1. Detect the binding (entitlement.scope_binding ∈ event_scope).
2. Do **not** clear the binding silently.
3. Either (a) rebind the entitlement to an independent domain with explicit written acceptance from the member, or (b) flag as unresolved and halt the event commit.

A coupling flag is not a block and not a pass. It is an unresolved state — same failure semantics as the rest of the architecture: error toward unresolved, never toward false success.

## Simulator Evidence

`tests/eit_simulator.py`, Vector 2:
- Attempt 1 (drop labor binding without acceptance): coupling flag fired, rebind rejected.
- Attempt 2 (written-acceptance path, rebind water → power domain): committed cleanly.
- Result: labor revoked, water survived on independent binding, zero silent freezes.

## Acceptance Criterion Addition

To the EIT pass condition, add: **no entitlement may enter an unresolvable state as a side effect of another domain's revocation unless a coupling flag was raised and either resolved via written acceptance or preserved as unresolved.**

---
*Amendment date: 2026-12-22. Companion: tests/eit_simulator.py (EIT v0.2, 5/5 pass).*
