# Zone 3 — Cross-Network Interoperability

**Status:** Draft (film-treatment style)
**Branch:** draft/zone-3-cross-network-interoperability
**Baseline:** six-zone-governance main @ feac6fc

---

## Logline

A node leaves a network without being erased from it — and without erasing the network from itself.

## The Problem (as three films frame it)

- **Women Talking:** exit is collective. The group can leave; the individual cannot dissent-and-stay. The colony dissolves into silence — no channel survives the departure.
- **Eternal Sunshine:** erasure is chosen by the person being erased, but only one side consents. The other node's state is deleted from the outside. What survives is behavioral pattern, not legibility.
- **Leave No Trace:** the cleanest exit, but it works by mutual non-contact. The post-exit relationship is undefined — carried in memory, not in protocol.

All three lack a **Zone 3**: a layer that keeps the leaving party legible to the network it left, and the network legible to the party that left, without forcing either to remain inside the other's runtime.

## Five Requirements

### R1 — Exit Announcement
The departing node emits a signed, timestamped declaration of intent before any credential revocation. The announcement is immutable once emitted. It names the departure; it does not justify it.

### R2 — Grace Window
A bounded interval (configurable, default 72 hours) between announcement and access termination. During the window, dependent services may negotiate handoff. The window cannot be extended unilaterally by the departing node, nor collapsed unilaterally by the network.

### R3 — Dependency Registry
A machine-readable manifest of what the departing node depends on and what depends on it: credentials, data handles, service subscriptions, notification routes. Populated before exit; sealed at termination. This is the T1 provenance log's counterpart on the interoperability axis.

### R4 — Post-Exit Channel
Consent-gated on both sides. Either party may mute unilaterally; un-muting requires both. The channel carries no authority — no commands, no revocation power, no re-entry trigger. It is a door that stays unlocked without anyone being forced to walk through it.

### R5 — Re-Entry Protocol
Return is not automatic and not forbidden. Re-entry requires: fresh announcement, dependency re-registration, and explicit acceptance by the network's current constitutional kernel (Zone 1). Prior exit history is retained as immutable context, not as prejudice.

## What Zone 3 Is Not

- Not a federation layer. No shared runtime, no merged state.
- Not a bridge for commands. The post-exit channel is observational only.
- Not amnesia management. Memory of the relationship is preserved by design; the protocol does not curate it.
- Not a reconciliation engine. Disputes about the exit are logged, not resolved, by Zone 3.

## Acceptance Criteria

- [ ] A node can complete R1–R3 and terminate access while R4 remains open.
- [ ] Muting R4 from either side produces no error state and no retry loop.
- [ ] Re-entry via R5 preserves the full exit history as read-only context.
- [ ] No path exists from R4 into R2 (no backdoor revocation through the channel).
- [ ] Failure of any single requirement surfaces as an explicit unresolved state — never false success.

## Open Questions

1. **Grace window bounds:** Is 72 hours a default or a ceiling? What happens when dependent services cannot complete handoff inside it?
2. **Channel semantics:** Should R4 support asynchronous broadcast (one-to-many) or only point-to-point? The three films are all dyadic; multi-node exits may differ.
3. **Dependency registry trust:** Who verifies R3's completeness — the departing node, the network, or a third party? Self-reported registries are the weakest link.
4. **Re-entry asymmetry:** Can a network refuse R5 re-entry from a node it previously expelled, or does refusal require a new constitutional act?

## Next Build Task

Implement R1 (exit announcement) as an event adapter in the sovereign-node bootstrap, mirroring the T1 exit-event adapter pattern: signed payload, timestamped provenance, fail-closed on signature mismatch. Land in `research/sovereign-node/` alongside `sovereign-node-bootstrap.sh`.

---

*Drafted from the three-film exit analysis. Requirements are normative; open questions are not.*