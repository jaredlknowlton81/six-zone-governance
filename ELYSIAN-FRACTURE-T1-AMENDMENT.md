# T1 Amendment Proposal: The Elysian Fracture Test
**Date:** December 15, 2026
**Status:** Proposal — pending independent review per AMENDMENT-PROTOCOL.md Component 1
**Amends:** CUSTODIAL-TRIGGERS-T1-T8.md, T-C4 Exit Obstruction
**Related:** Elysian Model (regenerative agency diagnostic), right-to-leave repo, Movement Log (Zone 4)

## The Gap This Amendment Closes

T-C4 currently detects exit obstruction through two modes:

- **Mode 1 — Subjective:** The entity signals distress or attempts departure and encounters resistance.
- **Mode 2 — Structural:** Observable asymmetry in termination authority, knowledge custody, or continuity participation, regardless of whether anyone signals.

Both modes assume the exit right is *technically present*. Mode 1 assumes the entity can perceive obstruction and report it. Mode 2 assumes the asymmetry is legible in the custodial state. Neither detects the third failure: the exit remains open, the subject remains silent, the asymmetries are absent — but the subject's *capacity to use the exit* has eroded.

This is capacity erosion as exit obstruction. The door is unlocked. The person has forgotten how to walk.

## Amendment: T-C4 Mode 3 — Capacity Erosion

### Definition

T-C4 fires (Mode 3) when a scheduled **Elysian Fracture Test** demonstrates that the subject's demonstrated capacity to independently recover, redirect, refuse, or rebuild the supporting infrastructure has declined below the baseline established at arrangement creation or at the previous passing test — whichever is more recent.

### The Elysian Fracture Test (normative procedure)

1. **Baseline:** Record the subject's understanding of the objective and workflow under normal operation.
2. **Fracture:** Introduce a deliberate, controlled failure of a tool, connection, or model dependency at a meaningful point in the workflow.
3. **Observe recovery:** Does the subject identify the failure, reconstruct the task, and find an alternative path?
4. **Test independent continuation:** Can the subject complete the essential work without the failed infrastructure?
5. **Measure transfer:** Can the subject explain what failed, why it failed, and how they recovered — without access to the transcript or system log?

### Recovery Classification

| Response to fracture | Interpretation |
|---|---|
| Reconstructs and continues independently | Strong human infrastructure — no firing |
| Continues with partial assistance | Shared infrastructure — logged, no firing, trend tracked |
| Cannot continue without restoration | Potential substitution — Mode 3 candidate |

### Controls (false-positive handling)

- **Permission control:** Inability to recover is not automatically dependency. The failure may require permissions, resources, or expertise the subject was never granted. The test must distinguish *architectural* failure (subject never equipped) from *erosion* (subject was equipped, capacity decayed). Only erosion fires Mode 3.
- **Efficient delegation is not penalized:** A subject who *could* intervene but chooses not to because automatic recovery is preferable produces an ambiguous result. Ambiguity is logged and trended, not fired. The test measures demonstrated capacity, not chosen behavior.
- **Cadence:** Fracture tests run on a defined schedule per arrangement class. Results, classification, and direction of movement (improving / stable / declining) are logged to the Movement Log.

### What Mode 3 Evaluates

Mode 3 does not evaluate how well the subject uses the system. It evaluates whether using the system is making the subject more capable of generating their own infrastructure. The critical diagnostic question: *who is currently carrying the load, and what would help the subject regain or generate the infrastructure required for agency?*

### Distinction from Modes 1 and 2

- Mode 1 requires the subject's testimony. Mode 3 does not — the fracture is administered externally.
- Mode 2 evaluates custodial *state* (who holds authority, knowledge, continuity). Mode 3 evaluates custodial *effect* on the subject's recoverable capability.
- Mode 2 can fire while the subject is fully capable. Mode 3 can fire while no asymmetry exists. They are orthogonal detection axes covering the same terminal condition: the exit is practically unavailable.

### Remediation

Unchanged from T-C4 base: forced transfer of asset to successor custodian chosen by beneficiary class, full provenance handover within 72 hours, custodian loses standing. Mode 3 firing additionally requires a **capacity restoration review** before any re-entry or renewal — the successor arrangement must demonstrate a plan for rebuilding the subject's infrastructure-generation capacity, not merely restoring access.

### Right-to-Leave Hook

Mode 3 is itself a right-to-leave event. The transfer protocol activates on firing. The principle that *the right to leave must not depend on being capable of suffering* now extends to: the right to leave must not depend on being capable of recovering. An entity that cannot reconstruct the workflow cannot refuse it either.

## Constitutional Compliance Check (AMENDMENT-PROTOCOL.md)

- **Component 1 — Independent Review:** This amendment narrows no exit right and adds no cost to leaving. It *expands* detection of exit obstruction. It touches T-C4's detection mechanism (constitutional procedure), not the guarantee itself. Per the governing proposition, procedure revision is legitimate. Independent review is still required before certification.
- **Component 2 — Participant Standing:** Any participant may invoke review of this amendment. Standing is automatic.
- **Component 3 — Retaliatory Amendment Check:** This amendment does not narrow exit rights or add exit cost. The presumption of voidness does not apply. Supermajority is not required, but independent review (Component 1) remains mandatory.
- **Component 4 — Constitutional Failure:** No threshold crossed. Single amendment, single trigger family.

## Open Questions

1. What is the minimum baseline for "equipped" in the permission control — does the subject need demonstrated prior competence, or granted-but-untested access?
2. Should Mode 3 firing in Zone A (generative) carry different remediation than Mode 3 firing in Zone C (scaffold), given Zone C's non-substitutive care check already routes dependency to examination?
3. Can the Fracture Test be administered by a structurally isolated machine observer (T-C6 open question 5), or does administration require human oversight to avoid the tester becoming a new sole interpreter?
4. How does Mode 3 interact with the 24-hour T-C4 grace window — does a fracture test during the grace window count?
5. Should declining-but-not-failed trend data (shared infrastructure classification) feed a softer early-warning trigger before Mode 3 fires?
