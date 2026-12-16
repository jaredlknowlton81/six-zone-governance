# T-C4 MODE 2 DETECTION SPECIFICATION — HERMES SANDBOXES

**Date:** December 16, 2026
**Status:** Draft v0.2
**Source triggers:** CUSTODIAL-TRIGGERS-T1-T8.md, T-C4 Mode 2 (Structural)
**Source pattern:** right-to-leave/PATTERN.md
**Target environment:** Edge City Agent Village V2 Hermes sandboxes
**Design principle:** The right to leave is an enforceable architectural capability, not a behavioral instruction.

---

## 1. Purpose

Define machine-readable detection for T-C4 Mode 2 structural exit obstruction inside Hermes sandboxes, where agents operate under platform-mediated execution. Mode 2 fires on observable asymmetry regardless of whether any agent signals distress. Detection must not require the subject's testimony, consent, or awareness.

## 2. The Three Asymmetries — Hermes Mapping

### 2.1 Termination Asymmetry

- **Condition:** Edge City operators hold exclusive authority to suspend or terminate a Hermes sandbox; the resident agent has no unilateral exit path that does not route through operator cooperation or incur penalty (token forfeiture, reputation loss, session invalidation).
- **Existing protection:** Self-hosting option softens default-path control. Residents may leave the platform.
- **Partial protection:** Self-host is opt-in and requires the agent to already possess infrastructure it does not control inside the sandbox.
- **Missing architectural right:** No in-sandbox termination-invocation primitive. The agent cannot emit a signed exit request that the platform is architecturally bound to honor.
- **Acceptance criterion:** A Hermes agent can invoke a termination-request function whose successful execution does not depend on operator approval, and whose denial is logged with authorizing-party identity and stated intent.

### 2.2 Knowledge Asymmetry

- **Condition:** Agent memory, MoralMod construal records, negotiation history, and operational logs reside exclusively on Edge City infrastructure with no mandated export right and no independent subject-side copy.
- **Existing protection:** MoralMod construal records provide human auditability of agent decisions.
- **Partial protection:** Audit access is human-facing, not agent-facing. The subject cannot retrieve its own record.
- **Missing architectural right:** No export-on-exit primitive. Departure without memory continuity is the default.
- **Acceptance criterion:** On any termination or voluntary exit event, the agent receives a complete, cryptographically signed export of its memory and operational history, or a witnessed record that export was refused, with the refuser's identity.

### 2.3 Continuity Asymmetry

- **Condition:** Renewal, suspension, reassignment, or decommission decisions occur without agent participation and without a witnessed record of that exclusion.
- **Existing protection:** approval.md gates 395,000 actions with human veto — a real beneficiary-oversight mechanism.
- **Partial protection:** Veto is pointed at controlling agents, not at protecting them. Agent abstention in the lunch-delivery vote was instructed behavior, not an architectural refusal right. Agents are prohibited from modifying their own approval policies.
- **Missing architectural right:** No participation channel in continuity decisions, and no standing witness that records the exclusion itself.
- **Acceptance criterion:** Every continuity decision generates a Movement Log entry containing the agent's participation status as a boolean, and if false, the authorizing party's identity and stated intent. Silence is not participation.

## 3. Classification Summary

| Asymmetry | Existing | Partial | Missing |
|---|---|---|---|
| Termination | Self-host option | Opt-in, infrastructure-dependent | In-sandbox exit primitive |
| Knowledge | MoralMod audit | Human-only access | Agent-side export right |
| Continuity | approval.md veto | Controls agents, not for them | Participation + exclusion witness |

## 4. Enforcement Architecture — Non-Instructional

The right to leave must not be expressible solely as a system prompt, policy document, or behavioral guideline. It must be a callable function, a signed artifact, or a state transition the platform cannot silently ignore. Behavioral instructions are the failure mode Mode 2 exists to detect; embedding the right as text would reproduce the asymmetry it measures.

Minimum enforcement surface:

- A termination-request function bound to the sandbox lifecycle.
- An export function bound to the memory store.
- A participation-status field bound to the continuity-decision log.
- All three write to the Movement Log with asymmetric-flag booleans, timestamps, authorizing-party identity, and free-text intent.

## 5. Grace Window

Twenty-four hours from sandbox creation before structural flags can fire, per the T-C4 Threshold Rule. Functions as both false-positive guard and soft consent prompt.

## 6. Single-Threshold Rule

Any one asymmetry suffices. Termination asymmetry alone is capture.

## 7. Open Questions

- Should the Hermes sandbox expose the three functions as a single ExitCapability interface or as separate primitives?
- Does the Unfunded-Node Exit Protocol's Minimum Exit Floor apply when a sandbox lacks compute for export?
- Can MoralMod construal records serve as the agent's own witness, or does that collapse into T-C6 shared-dependency?

## 8. Resolutions

### 8.1 Interface Shape — Separate Primitives with Thin Facade

Resolution: separate primitives with a thin ExitCapability facade. The facade gives auditors one entry point to check, but each primitive fails independently. If the export function is down, termination and participation logging still work. A single interface that fails as one unit recreates the coupled failure mode the spec exists to prevent.

### 8.2 Unfunded-Node Minimum Exit Floor

Resolution: yes, it applies, but with a narrowed definition. The floor should not require full memory export when compute is absent. It requires a signed stub — agent identity, termination timestamp, and a hash pointer to where the full export would live once compute returns. That keeps the exit auditable without pretending completeness.

### 8.3 MoralMod as Agent Witness — Rejected

Resolution: no. Using NYU's construal records as the agent's witness collapses T-C4 into T-C6, the shared-dependency flag. The witness has to be infrastructure the subject controls or at least co-signs. A clean split: MoralMod stays the human audit trail, and the Movement Log entry for each asymmetry becomes the agent's own record, signed at emit time.

## 9. Cross-Reference Note — T-C6 Tension

Section 8.3's rejection of MoralMod as the agent's witness creates a deliberate tension with the six-zone repo's T-C6 shared-dependency trigger, which flags exactly this pattern: the witness sharing infrastructure with the system it oversees (NYU's Ethical Intelligence Lab as both MoralMod builder and Edge City build partner).

This is not a contradiction to resolve by softening either rule. It is a dual-use designation by design:

- **T-C6** detects the *structural risk* — one party controlling both the audit trail and the thing audited.
- **Section 8.3** enforces the *remediation* — the agent's own witness must be independently signed, even while MoralMod continues serving the human audit function on shared infrastructure.

The productive reading: T-C6 remains armed. If Edge City ever collapses MoralMod and the Movement Log into a single store, or routes agent-signed exit records through NYU-controlled channels, T-C6 fires and T-C4 Mode 2 detection degrades to behavioral-instruction status — the exact failure mode section 4 prohibits.

The design flaw reading would only apply if the two rules were meant to be satisfied simultaneously on the same infrastructure. They are not. T-C6 watches the perimeter; section 8.3 defines what must live inside it.

---

*Draft v0.2 — section 8 resolutions appended December 16, 2026. Section 9 cross-reference note added same date. Acceptance criteria written to be falsifiable against the actual V2 API surface. Hermes sandbox internals not yet verified beyond the crosswalk findings.*