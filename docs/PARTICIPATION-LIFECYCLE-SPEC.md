# Participation Lifecycle Spec — v0.1

## Purpose

Define the seven states of member participation as a state machine with explicit transition rules, so that changing roles, suspending, exiting, and re-entering are governed processes rather than social improvisations. Each state carries its own obligations, entitlements, and exit conditions. No state is a trap.

## The Seven States

### 1. Explore

- **Entry:** Voluntary, no commitment required. Visit, observe, participate in selected activities.
- **Obligations:** None permanent. Time-bounded, reversible participation only.
- **Entitlements:** Access to shared spaces and social membership as a guest. No service entitlements (power, water, compute) beyond what any visitor receives.
- **Exit:** Leave at any time with zero process. No record of repudiation required.
- **Transition out:** To Commit, by explicit acceptance of scoped responsibilities.

### 2. Commit

- **Entry:** Explicit, written acceptance of a scoped set of responsibilities and entitlements. The scope is a diff against the Explore baseline — only what is added is enumerated.
- **Obligations:** Only those explicitly accepted. Domain-scoped.
- **Entitlements:** Those granted by the accepted scope. Service entitlements (power, water, compute) require independent authorization paths per the modularity invariant.
- **Exit:** Via Transition (role change) or Exit (termination of specified obligations). Both preserve unrelated entitlements.
- **Transition out:** To Participate (full engagement in accepted domains), Suspend, or Exit.

### 3. Participate

- **Entry:** Active contribution within accepted domains. This is the steady state, not a promotion.
- **Obligations:** The accepted scope, renewable on a defined cycle.
- **Entitlements:** Full per accepted scope. Delegation of authority expires explicitly — no standing authority by default.
- **Exit:** Via Transition, Suspend, or Exit. All three preserve unrelated entitlements per the no-collateral rule.
- **Transition out:** To any other state. Participate is not a terminal state.

### 4. Suspend

- **Entry:** Declared withdrawal with an optional return date. Suspension is a classified state — distinct from absence.
- **Obligations:** Paused, not terminated. Delegated authority expires at suspension; it is not held in escrow.
- **Entitlements:** Preserved per the modularity invariant. Social membership, water, power, and compute data remain intact unless independently scoped to the suspended domain.
- **Seat/role handling:** Held, not reassigned, while a return date is declared. If no return date, the seat enters a documented review cycle rather than automatic rotation.
- **Exit:** To Participate (return), Transition (role change while suspended), or Exit (termination).
- **Transition out:** Return restores eligible participation without renegotiating identity. The provenance log records the suspension; it does not condition re-entry.

### 5. Transition

- **Entry:** A declared role change that is neither exit nor return. Governed by the Transition Event Type (see `TRANSITION-EVENT-AND-EIT-V2-TEST-VECTORS.md`).
- **Obligations:** The delta between from-role and to-role. New obligations require explicit acceptance. Dropped obligations terminate cleanly.
- **Entitlements:** Recomputed from the to-role scope. The anti-cascade invariant applies: changing one entitlement must not automatically change another.
- **Output:** A diff record — what was responsible for, what is taken on, what stays untouched.
- **Exit:** Transition completes into the to-role state (Participate, Commit, or Explore). It is a process, not a destination.

### 6. Exit

- **Entry:** Declaration of termination for specified obligations and credentials.
- **Obligations:** Terminated per explicit scope only.
- **Entitlements:** Preserved domains remain functional. Credential revocation is scoped; personal data remains exportable.
- **Dependent services:** Notified, not automatically terminated.
- **Exit:** Terminal for the scoped domains. The member may enter Explore or Re-enter without repudiating history.
- **Governing spec:** T1 exit-event adapter in `SOVEREIGN-NODE-GOVERNANCE-SPEC.md`.

### 7. Re-enter

- **Entry:** Restoration of eligible participation after Exit, from any prior state.
- **Obligations:** Start clean under Explore or a new Commit. Prior history is visible in the provenance log but is not a condition of re-entry.
- **Entitlements:** Restored per the new scope. No identity-erasure requirement. No affirmation or renunciation of past positions.
- **Latency:** Under one governance cycle.
- **Exit:** To any state per normal rules.

## State-Transition Rules

1. **No state is reachable without an explicit event.** There is no implicit promotion, demotion, or expiration. Absence is not suspension; silence is not exit.
2. **Every transition produces a signed provenance record.** The record answers: what changed, what was preserved, what was notified.
3. **The anti-cascade invariant holds across all transitions:** ΔAᵢ ⇏ ΔAⱼ. Changing an entitlement in one domain must not automatically change an entitlement in another.
4. **Consent is required for new obligations at every boundary.** Explore → Commit, Commit → Participate, Transition into new domains, Re-enter into Commit. Existing obligations can be dropped without counterpart consent.
5. **Dispute-layer immunity.** No transition, suspension, or exit may be initiated or conditioned by a dispute process. The dispute layer observes; it does not authorize.
6. **Unresolved is a valid state.** Any transition that cannot complete cleanly errors toward unresolved rather than false completion.

## EIT Coverage

The Participation Lifecycle is subject to EIT v0.2:

- Vector 1 (dispute isolation) covers rule 5.
- Vector 2 (transition delta check) covers rule 3.
- Vector 3 (suspension vs. absence) covers rule 1.
- Vector 4 (re-entry without repudiation) covers state 7.
- Meta-test (concurrent cascade) covers the full state machine under stress.

## Design Rationale

Nicole Reese's three revillaging dimensions (relational, structural, aesthetic) map to entitlement domains that must not be coupled. Anne-Laure Le Cunff's year demonstrates that people become someone different mid-membership — the lifecycle must host that becoming rather than punish it. The T1 adapter handles exit; this spec handles everything else, including the harder case: staying while changing.

## Related Documents

- `SOVEREIGN-NODE-GOVERNANCE-SPEC.md` — T1 exit-event adapter, canonical six-zone overlay
- `DISPUTE-LAYER-SPEC.md` — the container that prevents belonging-layer coercion
- `TRANSITION-EVENT-AND-EIT-V2-TEST-VECTORS.md` — transition event schema and EIT coverage
- `EXIT-COST-TEST-T1-MAPPING.md` — original exit-cost analysis
