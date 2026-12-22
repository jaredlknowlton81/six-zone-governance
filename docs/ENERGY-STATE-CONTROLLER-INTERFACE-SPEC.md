# Energy-State Controller Interface Spec v0.1

## Purpose

Define how the physical energy-state controller reads a member's Participation Lifecycle state and translates it into concrete power, water, and compute behaviors — without the controller itself holding governance authority.

## Core Invariant

The controller is **read-only** with respect to governance. It consumes lifecycle-state events as input. It never originates, modifies, or vetoes them. Authorization decisions remain in the governance layer; the controller executes only what the signed event record permits.

Formal statement: for any member state change event E, the controller's action set A(E) is a pure function of E's explicit scope and preserved fields. A(E) contains no actions outside E.scope ∪ E.preserved.

## State-to-Behavior Map

### Explore
- Power: circuit-level access to shared common loads only. No dedicated circuit allocation. Metered at community-pool rate.
- Water: access to communal points only. No independent service connection.
- Compute: guest credentials, session-scoped, zero persistent storage quota. Data ephemeral — purged on session end unless explicitly exported.
- Anti-cascade: Explore state produces no entitlement records. Exiting Explore leaves zero residual authorization.

### Commit
- Power: dedicated circuit assigned, individually metered. Critical-load protection flag set.
- Water: independent service connection provisioned. Allocation documented in the shared-treatment ledger.
- Compute: scoped credentials issued. Personal data partition created with portability export path.
- Anti-cascade: each domain's entitlement is recorded as an independent authorization object. No cross-domain references in the initial grant.

### Participate
- Power: full allocated service. Consumption visible in transparent allocation dashboard.
- Water: full allocated service. Sanitation dependencies modeled but not coupled to other members' entitlements.
- Compute: independent workloads and resource quotas. Revocation of access never destroys personal data.
- Anti-cascade: participation in one domain does not appear as a dependency in any other domain's authorization path.

### Suspend
- Power: circuit remains energized. Consumption billing pauses or shifts to minimal standby rate per explicit policy. No disconnection.
- Water: service connection remains open. No shutoff. Allocation ledger marks member as suspended, not absent.
- Compute: credentials retained but workloads frozen. Personal data partition untouched and exportable at any time.
- Anti-cascade: suspension is a classified state with a declared return path. The controller must not treat it as absence. Seat-holding logic (governance) is outside controller scope — the controller only preserves physical entitlements.
- Distinction from absence: an unclassified gap triggers a grace-period protocol. A declared suspension does not.

### Transition
- Power: circuit re-scoped per the transition diff. Old allocation released only after new allocation confirms. No window where both are absent.
- Water: re-scoped per diff. Same no-gap rule.
- Compute: credentials migrated per diff. Old credential revoked only after new credential confirms functional. Personal data partition preserved across the move.
- Anti-cascade: the transition diff is checked for collateral effects before any action commits. If the delta touches an entitlement outside the from-role and to-role scopes, the transition halts pending explicit resolution.

### Exit
- Power: circuit de-energized only if scoped in the exit event. Critical loads on shared infrastructure are never affected by one member's exit.
- Water: connection terminated only if scoped. No retaliatory shutoff of essential water based on governance or labor exit.
- Compute: scoped credentials revoked. Personal data partition exported or retained per the member's instruction before revocation completes.
- Anti-cascade: dependent services receive notification only. Zero automatic revocations outside explicit scope. Collateral Revocations = 0 is the pass condition.

### Re-enter
- Power: prior circuit eligibility restored from provenance log without renegotiation, subject to current physical availability.
- Water: prior connection eligibility restored. Re-provisioning follows standard onboarding, not a new admission process.
- Compute: prior data partition restored. New credentials issued fresh; history is visible but not a condition of access.
- Anti-cascade: re-entry creates new authorization objects. It does not resurrect stale ones. The provenance log is read-only input.

## Safety Exceptions

The only permitted cross-domain actions are independently documented safety interventions:
- Electrical hazard requiring circuit isolation
- Water contamination requiring service shutdown
- Compute security incident requiring credential freeze

Each requires a signed cause record distinct from any lifecycle event. A lifecycle event alone can never trigger a safety exception.

## Failure States

- Controller cannot read lifecycle state: default to last-known-good entitlement set. Never default to zero access for survival-layer services.
- Controller receives contradictory events: reject both, log conflict, surface to governance layer for resolution. Do not resolve locally.
- Controller action fails mid-execution: roll back to pre-event state. Partial execution is not a valid terminal state.
- Unresolvable conflict: error toward unresolved. The controller must never manufacture a permissive or restrictive state to clear its queue.

## Acceptance Criteria

1. A member in Suspend retains power, water, and data access through a full governance cycle with zero intervention.
2. An Exit event scoped to land_governance leaves power, water, and compute entitlements functional.
3. A Transition event that would couple two domains is rejected before commit.
4. A safety exception without an independent cause record is rejected.
5. Controller downtime never results in survival-layer service loss for any member in Commit, Participate, Suspend, or Transition states.
6. The controller passes the Exit Isolation Test (EIT v0.2) vectors one through four, plus the concurrent cascade meta-test.

## Cross-References

- Participation Lifecycle Spec — state definitions and transition rules
- Dispute Layer Spec — zero-revocation container; controller must not consume dispute records as authorization input
- Transition Event and EIT v0.2 Test Vectors — pass conditions this interface must satisfy
- Sovereign Node Governance Spec — T1 adapter event schema this controller consumes
- Energy-State Buffer Failure Semantics — existing failure-handling baseline this spec extends
