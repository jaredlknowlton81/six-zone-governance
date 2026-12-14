# Living Digital Twin — Trigger & Consent Schema

**Status:** Draft spec, 2026-12-14
**Purpose:** Map the six-zone governance model (T1–T8 trigger registry) onto a property digital twin so consent, provenance, and exit rights are schema invariants, not UI features.
**Context:** Companion to `CUSTODIAL-TRIGGERS-T1-T8.md` and `SPEC.md`. Inspired by Agri-Sim (five-acre open-source twin) and the off-grid AI/robotics research track.

---

## 1. Core Principle

The twin is a **governed system**, not a monitoring dashboard. Every object in the twin carries consent metadata, every state change is a provenance event, and no automated action can override owner refusal. This encodes Zone 0 (manual override) and Zone 5 (consent) as data constraints rather than interface conventions.

---

## 2. Twin Object Schema

Every physical or logical entity in the twin (solar array, well pump, greenhouse, sensor node, battery bank, water tank, compute node, robot) is a **TwinObject**:

```yaml
TwinObject:
  id: string                    # stable UUID
  type: enum                    # energy | water | climate | compute | actuator | sensor | structure
  zone: enum                    # 0-human-core | 1-energy-spine | 2-land | 3-animals | 4-network | 5-governance
  name: string
  location: GeoPoint            # lat/lon or local grid coords

  # --- Consent & Ownership (Local Governance zone) ---
  consent:
    owner_of_record: string     # human identity pointer (see PROOF-OF-PERSONHOOD-IDENTITY-LAYER.md)
    created_by: string          # who decided this object should exist
    readers: [string]           # who may read its data
    actors: [string]            # who may trigger actions on it
    sharing_policy: enum        # private | federated-opt-in | federated-opt-out
    manual_override: always     # INVARIANT: never revocable by automation

  # --- State ---
  state:
    current: object             # type-specific live readings
    last_updated: timestamp
    source: enum                # sensor | simulation | manual-entry

  # --- Provenance (Movement Log) ---
  event_stream: [ProvenanceEntry]  # append-only, see section 3
```

### 2.1 The T1 Invariant

`consent.manual_override: always` is a **schema-level constraint**, not a configuration option. Validation rejects any TwinObject where this field is absent, false, or conditional. This directly encodes T1 (exit obstruction): no object in the twin can lock its owner out of manual control, regardless of automation state, network connectivity, or AI recommendation.

---

## 3. Provenance Entry Format (Movement Log)

The twin's event stream is the Movement Log. Every mutation — configuration change, purchase, sensor reading batch, scenario simulation, remediation action — is one entry:

```yaml
ProvenanceEntry:
  entry_id: string
  object_id: string             # which TwinObject this refers to
  timestamp: iso8601
  actor: string                 # human or agent identity
  action: enum                  # created | updated | deleted | read | simulated | acted | remediated
  before: object | null         # state snapshot prior to change
  after: object | null          # state snapshot after change
  rationale: string             # why the change was made
  consent_check: enum           # passed | failed | overridden-by-owner
  trigger_fired: string | null  # T1-T8 ID if a trigger rule activated
```

**Rules:**
- Entries are append-only. No UPDATE or DELETE on the stream.
- `consent_check: failed` entries are retained (they are evidence, not errors).
- The stream is the sole source of truth for the time-travel mode (past/present/future).

---

## 4. Trigger-to-Rule Mapping

### T1 — Exit Obstruction
- **Maps to:** `consent.manual_override` invariant (section 2.1).
- **Fires when:** Any attempt to disable, hide, or condition manual override on an object.
- **Action:** Hard reject at validation. Log as ProvenanceEntry with `consent_check: failed`.

### T2 — Consent Withdrawal
- **Maps to:** `sharing_policy` transitions and `readers`/`actors` list mutations.
- **Fires when:** Owner removes themselves or another party from an object's access lists.
- **Action:** Immediate revocation of read/act access. Cascade check on dependent objects (e.g., removing consent from a sensor node cascades to any dashboard consuming it).

### T3 — Sovereignty Boundary
- **Maps to:** Cross-property data sharing in the federated layer.
- **Fires when:** A TwinObject's data is requested by a non-owner property or external system.
- **Action:** Policy check against `sharing_policy`. `private` → deny. `federated-opt-in` → require explicit owner grant per request. `federated-opt-out` → allow unless owner has opted out. Every check logged.

### T4 — Consent as Continuous Practice
- **Maps to:** Time-bound consent grants.
- **Fires when:** A sharing grant or actor permission reaches its expiry.
- **Action:** Auto-revoke. Notify owner. Require fresh grant to restore. No silent renewal.

### T5 — Feedback Threshold
- **Maps to:** Actual-versus-projected comparison engine.
- **Fires when:** Runtime metrics (energy, water, cost) deviate from simulation projection beyond a configured threshold (default: 15% over 7-day rolling window).
- **Action:** Open remediation workflow. Do not auto-execute.

### T6 — Remediation Proposal
- **Maps to:** Scenario mode in the twin UI.
- **Fires when:** T5 threshold crossed. System generates 1–3 reconfiguration proposals (e.g., resize battery, reroute irrigation schedule).
- **Action:** Present proposals to owner with projected impact. Require explicit consent before any change.

### T7 — Remediation Execution
- **Maps to:** Actuator objects with `actors` containing the executing agent.
- **Fires when:** Owner consents to a T6 proposal.
- **Action:** Execute change on the physical or simulated object. Log full before/after provenance. T1 invariant re-validated post-execution.

### T8 — Escalation
- **Maps to:** Unresolved T5–T7 chains.
- **Fires when:** A remediation workflow remains open beyond a timeout (default: 72 hours) or a T7 execution fails.
- **Action:** Escalate to human owner via notification channel (Zone 0 communication substrate). If no human response, system enters safe-state: all actuators to manual/off, no further automated actions.

---

## 5. Federated Layer Consent Flow

When Property A's twin requests data from Property B's twin:

1. Request hits Property B's T3 policy check.
2. `sharing_policy` evaluated. If opt-in, B's owner receives a grant request.
3. Grant is time-bound (T4). Expiry triggers auto-revoke.
4. Data transferred is a read-only snapshot — B retains write authority and can withdraw at any time (T2).
5. Every step is a ProvenanceEntry on both properties' streams.
6. B can invoke T1 at any point: sever the connection, and A's copy becomes stale with no path to refresh.

This is the **right-to-leave** primitive (`right-to-leave` repo) applied to property data: exit is always possible, never penalized, and the withdrawing party keeps full access to their own history.

---

## 6. Implementation Notes

- **Storage:** ProvenanceEntry stream → append-only log (TimescaleDB hypertable or equivalent). TwinObject state → mutable current-state table keyed by `object_id`, rebuilt from stream on demand for time-travel.
- **Validation:** A schema validator runs on every TwinObject write, enforcing the T1 invariant and consent field presence. Reject malformed objects before they enter state.
- **Simulation vs. reality:** Objects carry `state.source` (sensor | simulation | manual-entry). Simulated objects can be promoted to sensor-backed without schema migration — the provenance stream records the transition.
- **Anonymization:** Federated sharing strips `owner_of_record` and location precision below a configurable radius before data leaves the property boundary.

---

## 7. Open Questions

1. Should `consent.actors` support role-based groups (e.g., "any family member") or only explicit identities?
2. What is the minimum viable threshold set for T5 — per-object or per-property aggregate?
3. Does the T1 invariant extend to *simulated* objects, or only physical ones? (Leaning: both, since a sim that can't be manually overridden trains the wrong habit.)
4. How does the twin handle objects whose physical counterpart has no digital interface (a hand tool, a fence)?

---

## 8. Relationship to Existing Docs

- `CUSTODIAL-TRIGGERS-T1-T8.md` — canonical trigger definitions; this file is the application layer.
- `SPEC.md` — six-zone architecture; Zone 5 (Local Governance & Consent) is the home of sections 2 and 5.
- `zone5-consent-requirements-draft.md` — consent requirements; section 4 extends them into executable rules.
- `right-to-leave` repo — T1/T2 mechanics; section 5 is the federated instantiation.
