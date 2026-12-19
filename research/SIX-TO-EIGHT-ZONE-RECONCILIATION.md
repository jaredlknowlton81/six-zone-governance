# Six-to-Eight Zone Reconciliation

**Date:** December 19, 2026
**Status:** Draft — provisional, pending human ratification
**Purpose:** Map SPEC.md locked-baseline six-zone vocabulary to the eight-zone governance table derived from Agent Village V2 findings. Resolves the coexistence problem flagged in AGENT-VILLAGE-V2-SIX-ZONE-CROSSWALK.md.

---

## 1. Structural Insight: This Is a Split, Not a Rename

The original six-zone design (SPEC.md, locked baseline December 12, 2026) treats governance as **concentric layers** — each zone wraps the next. The eight-zone design treats governance as **functional responsibilities** — each zone owns a distinct constitutional duty that cannot be absorbed into another.

Two of the eight zones (Exit and Remedy, Escalation and Recourse) have **no SPEC predecessor**. They were not renamed from anything. They became visible only when the Agent Village V2 stress test asked whether a resident could actually leave. That is the origin of the entire restructuring.

---

## 2. The Mapping

| SPEC Zone (baseline) | Eight-Zone Home | Disposition |
|---|---|---|
| Zone 1: Constitutional Kernel | Cross-cutting layer underwriting all eight zones | **Not a zone — a substrate.** Same role the Three Invariants (I-1 through I-3) already occupy. Retained as I-1/I-2/I-3 plus C-1 through C-7. |
| Zone 2: Local Sovereignty | Zone 1 (Identity and Membership) + Zone 5 (Resources and Infrastructure) | **Split.** Membership/sovereignty core folds into Zone 1. Infrastructure-bridge content scatters into Zone 5. |
| Zone 3: Cross-Network Interoperability | Zone 3 (Consent and Permissions) | **Clean map.** Scope, expiry, revocation, silent-transfer prevention all survive intact. |
| Zone 4: Movement Log and Provenance | Consumed by Zone 6 (Accountability and Oversight) | **Demoted to service.** No longer a zone; an infrastructure capability Zone 6 reads. |
| Zone 5: Local Governance and Consent | Zone 3 (consent half) + Zone 4 (collaboration half) | **Split.** Consent-gate mechanics join Zone 3. Community-level decision authority is the **orphan** — nothing in the eight-zone table covers it as its own responsibility. Open question. |
| Zone 6: Feedback Escalation and Remediation | Zone 6 (feedback/oversight) + Zone 8 (escalation) + Zone 7 (remediation reframed) | **Triple split.** T-1 through T-9 ride into Zone 6. T-10 through T-12 (purpose-metric divergence) define Zone 8's human-system framing. T-1 (exit obstruction) gains its natural home in Zone 7. Remediation is reframed from post-failure remedy to a **parallel, non-blocking** process inside Zone 7's exit state machine. |

### Net-new zones (no SPEC predecessor)

| New Zone | Born From |
|---|---|
| Zone 1: Identity and Membership | Agent Village V2 ambient-intent findings; SPEC Zone 2's membership core |
| Zone 2: Personal Agency | Hermes role definition; resident-side representation |
| Zone 4: Collaboration | ODIN role definition; collective coordination |
| Zone 5: Resources and Infrastructure | RT-8 resource-coercion red-team finding; **evidence gap** — V2 never measured resource guarantees |
| Zone 7: Exit and Remedy | Stress-test finding that exit could be blocked by remediation, permissions, or gate recovery |
| Zone 8: Escalation and Recourse | T-10 through T-12 purpose-metric divergence; must not reverse a completed exit |

---

## 3. Where Agent Village V2's Empirical Findings Live

| V2 Finding | Eight-Zone Home |
|---|---|
| 412 ambient intents reduced to 192 approved | Zone 2 (Personal Agency) + Zone 3 (Consent) |
| 408 human decisions governing 395K gated actions | Zone 3 (Consent and Permissions) |
| ODIN coordination at scale, 31,538 negotiations | Zone 4 (Collaboration) |
| RT-8 resource coercion | Zone 5 (Resources and Infrastructure) — **unmeasured** |
| Exit/remediation conflict, Zone 3/Zone 7 conflict, gate recovery loopholes | Zone 7 (Exit and Remedy) |
| Representation accountability gap | Zone 2 (Personal Agency) + Zone 6 (Accountability) |
| ODIN agenda-setting creep | Zone 4 (Collaboration) boundary with Zone 8 (Escalation) |

---

## 4. Constitutional Invariant Reconciliation

Three numbering schemes currently coexist:

1. **I-1 through I-3** (THREE-INVARIANTS.md): dignity, non-reversibility, non-abandonment.
2. **C-1 through C-4** (crosswalk): representation fidelity, inference ratification, advisory rankings, non-circumventable gates.
3. **C-5, C-6** (red-team report): Principal Sovereignty, Resource Non-Coercion. **C-7 (Enforcement Independence) unconfirmed** — red-team report truncated before final sections.

**Proposed resolution:** Adopt C-1 through C-7 as the canonical constitutional layer. Retain I-1 through I-3 as the foundational substrate that C-1 through C-7 elaborate. Fold C-5 and C-6 into the locked baseline or explicitly defer C-7 pending retrieval of the truncated red-team section.

---

## 5. Zone 7 State Machine Status

Three competing specifications exist:

- ZONE-7-EXIT-REMEDY-PATHWAY.md: seven-step closure process
- Red-team report: different seven-step leave sequence
- Executive summary (Dec 19): three-state machine — EXIT_REQUESTED, EXIT_REMEDIATION, EXIT_VERIFIED

**Proposed resolution:** The three-state machine is canonical. The seven-step sequences are operational detail that must be expressible inside the three states without adding prerequisites. Administrative settlement and independent verification are parallel processes — neither blocks EXIT_REQUESTED from becoming effective.

Five essential resource domains preserved through exit: Housing, Livelihood, Memory, Identity, Infrastructure.

---

## 6. Zone 8 Dual Framing

- CANONICAL-REFERENCE.md defines Zone 8 as human-system governance (T-10 through T-12, purpose-metric divergence).
- Dec 19 summary defines Zone 8 as Escalation and Recourse that cannot reverse a completed exit.

**Proposed resolution:** Both framings are correct and complementary. T-10 through T-12 define *what* Zone 8 detects. The non-reversal rule defines *what Zone 8 cannot do*. Merge into one section.

---

## 7. Consequences Requiring Action

1. **Stale baseline:** SPEC.md locked baseline (Dec 12) predates the Dec 19 crosswalk. A Revision 5 is needed that either adopts eight-zone naming or explicitly demotes it to research status. Current coexistence is not compatible.
2. **Component status matrix:** CANONICAL-REFERENCE.md lists Zones 1–6 as locked baseline, Zone 7 as draft, Zone 8 as proposal — with no row for the eight-zone restructuring.
3. **Zone 5 orphan:** SPEC Zone 5's community-level decision authority has no eight-zone home. Either a ninth zone emerges or this content is absorbed into Zone 4 (Collaboration) with an explicit note.
4. **C-7 unconfirmed:** Retrieve the truncated section of the red-team report before ratifying the invariant set.

---

## 8. Recommended Next Steps

1. Human ratification of this reconciliation (or revision of it).
2. Produce Revision 5 of SPEC.md adopting the eight-zone vocabulary.
3. Update CANONICAL-REFERENCE.md component status matrix.
4. Retrieve C-7 from the red-team report.
5. Resolve the Zone 5 orphan question.
6. Collapse the three Zone 7 specifications into the three-state machine.
7. Merge Zone 8's dual framing.

---

*This file is the authoritative pointer for the provisional note in AGENT-VILLAGE-V2-SIX-ZONE-CROSSWALK.md.*