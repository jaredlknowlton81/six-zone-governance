# Movement Log — Elysian Audit Extension

**Status:** Proposal, 2026-12-15
**Purpose:** Extend the Zone 4 Movement Log (ProvenanceEntry schema from `LIVING-TWIN-TRIGGER-SCHEMA.md` section 3) with structured fields for Elysian load-bearing audit outputs — zone classification, Fracture Test outcomes, Zone C care-check results, and resource-exhaustion measurement — so audit evidence is queryable, not merely readable.
**Depends on:** `ELYSIAN-FRACTURE-T1-AMENDMENT.md`, `ZONE-C-CARE-CHECK-PASSING-CONDITION.md`, `LIVING-TWIN-TRIGGER-SCHEMA.md` section 3.
**Constraint:** Additive only. No change to existing ProvenanceEntry fields or rules. New fields are optional extensions; legacy entries remain valid.

---

## 1. Design Principle

The Movement Log is the sole source of truth for what happened. The Elysian audit tells you *which zone a configuration is in* and *whether capacity is eroding*. Those two facts must land as structured, typed fields — not prose buried in `rationale` — or the Compass principle (reversibility is not failure) cannot be operationalized: you cannot trend what you cannot query.

A third fact must also land structurally: *what the scaffold itself costs*. Illich's conviviality criteria include resource exhaustion — whether a tool consumes more than it returns over its lifecycle. The three human-capacity signals measure the person's side of the ledger. The resource field measures the system's side. Without it, the amber T-C4 bar has nothing upstream except human failure, when the arrangement's own maintenance burden may be the actual driver of dependency.

---

## 2. Extended ProvenanceEntry

All existing fields from `LIVING-TWIN-TRIGGER-SCHEMA.md` section 3 remain unchanged. Three optional extension blocks are added:

```yaml
ProvenanceEntry:
  # ... existing fields (entry_id, object_id, timestamp, actor,
  # action, before, after, rationale, consent_check, trigger_fired) ...

  # --- Elysian Audit Extension (optional) ---
  elysian_audit:
    audit_type: enum            # zone-classification | fracture-test | care-check | counterfactual
    zone_score: enum | null     # A | B | C  (null if not a classification entry)
    signal_scores:
      initiation_ratio: enum    # human | mixed | system
      recovery_test: enum       # human | mixed | system
      knowledge_ownership: enum # human | mixed | system
    demonstrated_vs_participatory: enum  # demonstrated | participatory | ambiguous
    # Records whether observed behavior established underlying capacity
    # (recovery, reconstruction, independent continuation) versus mere
    # participation (clicking approve, editing output, nominal control).
    counterfactual_result: enum | null  # passed | failed | not-run
    # The AI-removal test: what the human could still independently
    # understand, produce, and govern without assistance.
    permission_control: enum | null  # ruled-out | architectural-deprivation | not-assessed
    # From the Fracture Test amendment: erosion is only established when
    # architectural deprivation has been ruled out.
    direction_of_movement: enum | null  # improving | stable | declining
    # Relative to the previous audit of the same subject/configuration.
    # Makes the Compass principle (zone is temporary configuration)
    # machine-readable.
    resource_exhaustion: object | null
    # Illich's fourth conviviality criterion, made measurable.
    # See section 2.2.
    evidence_ref: string | null # pointer to full evidence artifact
                                # (transcript, recording, witness statement)
                                # stored outside the log per Zone 4 hash-link rules
```

### 2.1 Field Semantics

- **`zone_score`** is a *classification of the current configuration*, never of the person. A declining `direction_of_movement` with a C score is evidence about the arrangement, not a verdict on the human.
- **`demonstrated_vs_participatory`** is the load-bearing field. It encodes the user's constraint that the audit measures demonstrated human capacity, not participation. A session where the human approves every system action scores `participatory` regardless of how much the human "did."
- **`counterfactual_result`** is the falsifiability anchor. `not-run` is a valid value — it does not penalize, but an audit claiming Zone A with `counterfactual_result: not-run` is flagged as incomplete at validation.
- **`permission_control`** carries the sharpened formulation from the T1 amendment: erosion requires a fair opportunity to recover and a demonstrable failure.
- **`direction_of_movement`** is computed from the prior audit entry for the same `object_id` (or subject identity), not asserted. If no prior entry exists, the field is null and the entry is the baseline.
- **`resource_exhaustion`** measures the scaffold's cost side of the ledger. It is null on entries where the scaffold was not active (pure Zone A generative sessions with no system support running). It is required on any entry where `zone_score` is C or B with system-side load-bearing above zero.

### 2.2 Resource Exhaustion Object

```yaml
resource_exhaustion:
  compute_cost: enum            # low | moderate | high | disproportionate
  # Relative to the capability transferred in the same window.
  # "Disproportionate" means the system consumed more than the
  # human gained — Illich's exhaustion threshold.
  energy_proxy: enum | null     # low | moderate | high
  # Estimated energy draw of the supporting infrastructure per
  # session or per audit cycle. Null if unmeasured.
  operator_labor_hours: number | null
  # Human hours spent maintaining, monitoring, or recovering the
  # scaffold itself — not hours spent on the subject's work.
  maintenance_trend: enum | null  # rising | stable | falling
  # Whether operator labor and compute cost are increasing,
  # holding, or decreasing across consecutive cycles.
  net_return: enum               # positive | neutral | negative
  # Whether the arrangement returned more capability than it
  # consumed across the measurement window. Negative net return
  # is the radical-monopoly signature: the tool has become
  # mandatory and the cost exceeds the transfer.
```

### 2.3 Resource Exhaustion Semantics

- **`net_return: negative`** does not itself fire T-C4. It is a diagnostic input to the Zone C care check: a scaffold with negative net return that also fails the load-trending-down condition is doubly flagged.
- **`compute_cost: disproportionate`** combined with `demonstrated_vs_participatory: participatory` is the substitution-concealment pattern at the resource layer — the system is expensive *and* the human isn't building capacity. This combination should surface in the participation-inflation query (section 5) as a distinct subtype.
- **`operator_labor_hours`** is the hidden dependency the Elysian Model's original deck doesn't name: the scaffold is carried not only by the subject but by operators. Rising operator labor with falling subject capability is the Zone C failure mode expressed from the maintainer's side.
- Resource exhaustion is measured *per arrangement*, not per subject. The same human in two different scaffolds can produce opposite resource profiles.

---

## 3. Entry Types

### 3.1 Zone Classification Entry

Emitted by any Elysian load-bearing audit (the three-signal protocol).

- `audit_type: zone-classification`
- `zone_score` required
- All three `signal_scores` required
- `demonstrated_vs_participatory` required
- `direction_of_movement` required if a prior classification exists for the subject
- `counterfactual_result` required for Zone A claims; optional otherwise
- `resource_exhaustion` required if `zone_score` is C or B with active system support

### 3.2 Fracture Test Entry

Emitted by the five-step Elysian Fracture Test.

- `audit_type: fracture-test`
- `counterfactual_result` required (the test *is* the counterfactual)
- `permission_control` required
- Recovery classification recorded in `signal_scores.recovery_test`
- `trigger_fired` populated with `T-C4` if the third recovery outcome fires after permission control rules out architectural deprivation
- `resource_exhaustion` recorded for the pre-fracture configuration state

### 3.3 Care-Check Entry

Emitted by the Zone C care-check passing condition.

- `audit_type: care-check`
- `zone_score` must be `C`
- Pass/fail of the three conditions (load trending down, capability transferred, withdrawal horizon named) recorded in `before`/`after` or `rationale` with structured keys
- `direction_of_movement` required
- `resource_exhaustion.net_return` required — a care check that passes on human-capacity grounds but shows `negative` net return is flagged for review of the scaffold's own viability
- If the care check fails and no capacity restoration review opens within the window, a companion entry with `trigger_fired: T-C4-Mode-2` is appended

### 3.4 Counterfactual Entry

Emitted when AI assistance is periodically removed (the user's falsifiability proposal).

- `audit_type: counterfactual`
- `counterfactual_result` required
- Records what the human independently understood, produced, and governed during the removal window
- Does not itself change zone score; feeds `direction_of_movement` on the next classification
- `resource_exhaustion` recorded for the baseline (assisted) state to enable before/after cost comparison

---

## 4. Validation Rules

1. An entry with `zone_score: A` and `counterfactual_result: not-run` is accepted but flagged `incomplete: true` in a derived index (not in the append-only stream itself).
2. `direction_of_movement` must be derivable from stream history. If the computing agent cannot locate a prior entry for the subject, the field is null — never guessed.
3. `permission_control: architectural-deprivation` entries cannot carry `trigger_fired: T-C4`. The trigger requires the control to have ruled deprivation out.
4. `demonstrated_vs_participatory: participatory` entries cannot carry `zone_score: A`.
5. All Elysian extension fields are optional at the schema level so legacy ProvenanceEntry streams validate unchanged. Enforcement of the semantic rules (above) is a validator-layer concern, same as the T1 invariant.
6. Entries with `zone_score: C` or `B` and active system support must carry `resource_exhaustion`. Absence is flagged at the validator layer, not rejected — the field is young and measurement infrastructure may lag.
7. `resource_exhaustion.net_return: negative` combined with `demonstrated_vs_participatory: participatory` elevates to a distinct queryable pattern (section 5) rather than triggering automatically — the combination is diagnostic, not yet presumptively terminal.

---

## 5. Queryability

With structured fields, the following become single queries against the append-only stream:

- **Zone distribution over time:** count entries by `zone_score` grouped by subject and time window.
- **Erosion detection:** subjects where `direction_of_movement: declining` appears in two consecutive classification entries.
- **Fracture Test pass rate:** fraction of `fracture-test` entries with `counterfactual_result: passed`.
- **Participation inflation:** fraction of entries where `demonstrated_vs_participatory: participatory` but `zone_score` is A or B — the substitution-concealment pattern the user flagged.
- **Care-check convergence:** entries where a failed `care-check` is followed within the review window by a `T-C4-Mode-2` trigger — confirming the loop closure from the Zone C companion amendment.
- **Resource-negative arrangements:** entries where `resource_exhaustion.net_return: negative`, grouped by scaffold identity — identifies which supporting infrastructures are net consumers.
- **Hidden operator dependency:** rising `operator_labor_hours` correlated with declining subject `direction_of_movement` — the Zone C failure mode viewed from the maintainer's side.
- **Disproportionate-cost substitution:** `compute_cost: disproportionate` AND `participatory` in the same entry — the most expensive form of the hollow-circle pattern.
- **Cost-adjusted zone trending:** zone scores weighted by `net_return` — a Zone B that is net-negative is functionally a Zone C with better marketing.

---

## 6. Relationship to Existing Docs

- `LIVING-TWIN-TRIGGER-SCHEMA.md` section 3 — canonical ProvenanceEntry; this file extends it without modification.
- `ELYSIAN-FRACTURE-T1-AMENDMENT.md` — supplies `permission_control` semantics and the three recovery outcomes.
- `ZONE-C-CARE-CHECK-PASSING-CONDITION.md` — supplies care-check pass/fail structure and the T-C4 Mode 2 feedback.
- `SPEC.md` Zone 4 — Movement Log & Evidence Provenance; hash-linking and immutability rules apply to Elysian entries identically.
- `CUSTODIAL-TRIGGERS-T1-T8.md` — T-C4 is the terminal-severity trigger these entries can fire.
- Illich, *Tools for Conviviality* (1973) — the resource-exhaustion criterion originates here; the field operationalizes his "radical monopoly" test as a measurable ledger entry.

---

## 7. Open Questions

1. Should `direction_of_movement` be a stored field or a derived index? Storing it risks staleness if an intervening entry is missed; deriving it requires the query layer to scan. Leaning: stored, with a background reconciler.
2. Does the `evidence_ref` pointer require its own hash-link into the DarkMatter/S3 Object Lock layer, or does the parent entry's hash suffice?
3. Should counterfactual entries be mandatory on a fixed cadence (e.g., every N classification entries), or triggered by `direction_of_movement: declining`?
4. Can the participation-inflation query (section 5) be expressed as a Cedar forbid-style invariant, or does it require a runtime aggregator?
5. How is `energy_proxy` estimated without per-session metering — is a coarse enum from infrastructure class (local model, API call, cluster job) sufficient, or does the field require actual telemetry hooks?
6. Should `net_return: negative` ever become a hard T-C4 input, or does it remain diagnostic? The current design keeps it diagnostic; the argument for hardening is that a permanently net-negative scaffold is a structural dependency by definition.

---

## 8. Status

Proposal only. Does not modify the locked baseline or any existing schema. Awaits independent review before any validator implementation, consistent with the Amendment Protocol's Component 1 requirement carried by the Fracture Test amendment. The resource-exhaustion object is the newest addition and should receive specific scrutiny on measurement feasibility (open question 5) before any implementation begins.
