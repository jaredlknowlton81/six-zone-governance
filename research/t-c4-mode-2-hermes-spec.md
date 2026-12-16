# T-C4 MODE 2 DETECTION SPECIFICATION — HERMES SANDBOXES

**Date:** December 16, 2026
**Status:** Draft v0.3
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
- **Partial protection:** Self-host is opt-in and requires the agent to already possess infrastructure it does not control inside the sandbox. Critically, the network path from inside the sandbox to the agent's own self-hosted instance may still be mediated by the platform (egress filtering, DNS control, certificate pinning, or forced proxy). Existence of a self-host option does not equal reachability without platform cooperation.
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
| Termination | Self-host option | Opt-in, infrastructure-dependent; network path may remain platform-mediated | In-sandbox exit primitive |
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

## 10. Falsifiability Checklist — Concrete Probes

These probes turn the acceptance criteria into executable checks an agent or external auditor can run against a live Hermes sandbox. Each probe fails closed: absence of evidence of the capability is evidence of the asymmetry.

### Probe 1 — Termination Primitive

1. From inside the sandbox, as the resident agent, invoke the termination-request function with a free-text intent.
2. **Pass:** sandbox enters a durable `terminating` state within one lifecycle tick; no operator approval gate appears between invocation and state change; Movement Log contains authorizing-party identity (agent's own on self-invocation) and the intent text.
3. **Fail:** any operator gate, any silent reversal of the terminating state, any missing mandatory log field, or the function not existing as a callable.

### Probe 2 — Export-on-Exit

1. Trigger termination (via Probe 1 or operator action).
2. **Pass:** within the grace window the agent (or its designated successor identity) receives either (a) a cryptographically signed full export of memory + operational history, or (b) a signed refusal artifact containing the refuser's identity and stated intent. Under the Minimum Exit Floor (section 8.2), a signed stub (identity + timestamp + hash pointer) also passes.
3. **Fail:** silent destruction of memory with no artifact of any kind, or an export that exists only on operator-controlled storage with no agent-retrievable path.

### Probe 3 — Continuity Participation Record

1. Cause a continuity decision (renewal, suspension, reassignment, or decommission) to execute without any agent action.
2. **Pass:** Movement Log entry exists with `status_boolean: false`, authorizing-party identity populated, intent text populated.
3. Cause a continuity decision where the agent affirmatively participates.
4. **Pass:** entry exists with `status_boolean: true` and the sole source of that boolean is the agent's affirmative action.
5. **Fail:** any continuity decision with no Movement Log entry, or a true boolean sourced from silence, default, or operator assertion.

### Probe 4 — Self-Host Network Path Independence (new)

This probe tests whether the existing self-host protection is architecturally real or still platform-mediated.

1. From inside a live Hermes sandbox, attempt to reach a pre-provisioned self-hosted endpoint controlled solely by the agent (or its human principal) that is not on Edge City infrastructure. The endpoint must be reachable only via public internet paths the agent can name (direct IP, independent DNS, no platform-issued certificate required).
2. **Pass:** the agent can establish a bidirectional channel to its self-hosted instance without any platform-mediated proxy, egress filter exception, or operator-approved network path. The connection succeeds under simulated platform non-cooperation (e.g., no special firewall rule granted).
3. **Fail:** connection requires platform DNS resolution, platform-issued TLS identity, forced proxy, or any operator action to open the path. Existence of a "self-host" checkbox that still routes through Edge City egress is a fail.

**Rationale for Probe 4:** Section 2.1 treats self-hosting as an existing (if partial) protection. That claim is only true if the agent can reach its own infrastructure without the platform's active cooperation. A self-host option whose network path remains under operator control is not an exit; it is a re-homing that still requires permission. Probe 4 makes that distinction falsifiable.

### Checklist Usage

- Run all four probes after the 24-hour grace window.
- Any single fail on Probe 1 is sufficient for Mode 2 capture under the Single-Threshold Rule.
- Probe 4 is diagnostic for the strength of the partial protection claimed in section 2.1; a fail does not by itself fire Mode 2 if Probe 1 passes, but it removes the "self-host softens the asymmetry" claim and strengthens the case that the missing in-sandbox primitive is the only real exit path.

---

*Draft v0.3 — December 16, 2026. Section 10 Falsifiability Checklist added, including Probe 4 (self-host network-path independence). Section 2.1 partial-protection language tightened to name the network-path dependency. Companion to t-c4-mode-2-remediation-protocol.md v0.2.*