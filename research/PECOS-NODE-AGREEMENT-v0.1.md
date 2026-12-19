# Pecos Node Agreement — Draft v0.1
**Status:** Working draft. Red-team complete on paper; not yet reviewed by counsel or a node operator.
**Lineage:** Co-operatives UK model rules (capital, exit, asset lock, disposal threshold) grafted onto Texas Electric Cooperative Corporation Act (Utilities Code ch. 161) and Business Organizations Code ch. 251. Continuous-consent language adapted from the right-to-leave pattern. Three-power frame: coordination authority, rule ownership, asset title held separately.
**Research context:** Track 3 artifact from the organizational AI gap / comparative model sequence. Companion to the Pecos solar-GPU prototype economics (Track 2).

---

## Section 1 — Agent Authority Clause

1. All orchestration agents operate exclusively under rules published to every member, version-controlled, and amendable only by special resolution (two-thirds majority).
2. Every agent action that allocates a workload, sets or changes a price, schedules maintenance, or withholds a task generates a log entry containing the action, the affected node, the timestamp, the rule version invoked, and a reason code in plain language.
3. Each node operator receives real-time visibility into all log entries concerning their node through an interface they control, not one the platform controls.
4. Any operator may override any agent decision affecting their physical node, effective immediately without notice for safety, security, or suspected malfunction, and with twenty-four hours' notice for any other reason. Override does not require justification to the agent or the network, but the operator's reason is appended to the log.
5. Override frequency is monitored solely as a diagnostic signal for envelope miscalibration (see Section 2), surfaced to the operator privately. It never triggers penalty, deprioritization, or exclusion.
6. No agent may penalize, deprioritize, or exclude a node based on the frequency of its operator's overrides.
7. An operator may suspend an agent's authority over their node for any duration, and the network must reroute workloads without sanction.
8. Consent to agent coordination is continuous, not contractual — reaffirmed by non-exercise of the override right, withdrawn by its exercise.
9. On termination of membership, all agent access to that node's data, credentials, and control interfaces ceases within one hour, with a cryptographic attestation of revocation delivered to the operator.
10. Any dispute over whether an agent acted within its published rules is resolved by member mediation first, arbitration only by mutual consent.

## Section 2 — Delegation Lattice

### A. Local Autonomy Envelope

1. Each node operator publishes a signed envelope defining categories of agent action executable without notice: thermal and power-event response, short-term workload suspension, security isolation, routine maintenance scheduling within pre-agreed windows.
2. Actions inside the envelope generate log entries under the standard schema but carry zero escalation weight.
3. The envelope is versioned alongside the rules; amending it requires the operator's signature, not a network vote.
4. Any agent action outside the envelope, or any action that recurs identically across three or more nodes within twenty-four hours, is classified novel or high-severity and routes to network review. Review examines the rule version invoked and the envelope boundary, never the operator's override count.
5. Override frequency is monitored solely as a diagnostic signal for envelope miscalibration, surfaced to the operator privately, with a recommendation to widen or narrow categories.

### B. Novel or High-Severity Path

Decisions outside the envelope surface for human review. Human intervention is the backstop, not the routine path — consistent with energy-sector HITL design practice, where high routine override rates produce alarm fatigue and destroy the value of the agent layer.

## Section 3 — Operator Mirror (Obligations and Protections)

### B. Operator Obligations

1. The operator maintains the physical node in working condition, supplies contracted power and connectivity within stated tolerances, and grants agent access only through the published credential interface.
2. The forty-eight-hour safety response window is satisfied by remote authorization through the published interface as the default path. Physical presence is the fallback only when remote access is technically unavailable. The operator may pre-designate a delegate for physical response at signing; that designation carries the same continuous-consent status as primary membership and is revocable at any time without notice.
3. The operator does not modify, reconfigure, or bypass agent software outside the published interface, and reports suspected malfunction within forty-eight hours.
4. The operator contributes documented operating data — uptime, energy draw, thermal readings, utilization — to the shared network ledger under a schema the members set, with raw data remaining the operator's property. The schema is frozen at signing and amendable only by member vote.
5. The operator participates in member mediation when invoked, in good faith, within fourteen days of notice.
6. The operator's liability is limited to direct physical damage caused by gross negligence; no consequential damages, no network-wide liability for another node's failure.
7. The operator may suspend power delivery to the node for grid emergencies or personal safety without network penalty, provided the suspension is logged and does not exceed seventy-two hours without member notification.
8. On insolvency or sale of the property, the operator's successor may assume the node agreement within sixty days or the node exits under Section 1, clause 9.
9. The operator honors the twelve-month post-exit liability window for obligations incurred during membership — scoped to obligations the member voted to approve, evidenced by the published vote record. Obligations approved by majority vote without the member's participation are the network's sole responsibility after exit. A quarterly published ledger of all network-wide costs and the vote authorizing each is a standing disclosure requirement. This contractual overlay defers to the statutory ceiling in Texas Utilities Code section 161.060 (member liability limited to personally contracted debts and unpaid membership fees).
10. The operator may not assign, sublease, or encumber the node without member notification and, for transfers exceeding the disposal threshold (one-third of the last published balance sheet), special resolution.

### C. Reciprocal Liability and Network Obligations

1. Agent-caused damage to the node or property is the network's liability, not the operator's, unless the operator's own breach of Section B contributed.
2. Operator-caused damage to other nodes or the network is the operator's liability, capped at the node's documented capital contribution.
3. Disputes over causation go to member mediation first, with an independent technical assessor appointed by mutual consent if mediation fails within thirty days.
4. No liability clause may waive the operator's right to the audit log or the cryptographic revocation attestation.
5. The network carries no liability for node downtime caused by grid events, weather, or utility action outside the operator's control, but must reroute workloads without sanction during such events.
6. Insolvency of the network triggers automatic credential revocation and log transfer under Section 1, clause 9, with no waiting period, converting the relationship from active to archival within the one-hour window.
7. A change in the network's business model, ownership, or control structure requires thirty days' notice to every member and re-ratification by member vote; absent re-ratification, exit rights activate immediately without penalty. Silence is not consent.
8. The network must maintain a funded reserve equal to six months of base payments across all active nodes, held in a named third-party account — a credit union, community bank, or regulated escrow agent, not the network's operating account — published quarterly with the account institution, balance, and custodian attestation. If the reserve falls below threshold for two consecutive quarters, members may collectively suspend agent authority network-wide until restored. (Contractual term stricter than Texas Utilities Code section 161.059, which leaves reserve amount and custodian to board discretion.)
9. No party may waive these allocations by contract of adhesion; any attempt is void.

## Section 4 — Economic Floor

1. The network guarantees a minimum monthly base payment to each active node, stated as a range — two hundred to four hundred dollars for a standard residential node, scaled by documented nameplate capacity — payable regardless of utilization. The per-kilowatt-hour surplus distribution sits on top of that floor, never replaces it.
2. The floor adjusts annually by member vote with ninety days' notice, but cannot be suspended or waived by the network unilaterally.
3. Node-level compensation is tied to node-level output. Individual performance is not decoupled from individual reward — the inverse of the Powur network-pooled bonus structure.
4. The network files no fixture filings or UCC-1s against node equipment. At signing, the network discloses all existing UCC filings against the equipment. Before taking any action affecting collateral subject to an existing perfected security interest, the network obtains consent from the secured party. The network's coordination authority never touches title to the hardware.

## Section 5 — Exit Mechanics (Texas-Compliant)

1. Voluntary withdrawal: ninety days' written notice. Under Texas Business Organizations Code section 251.202, the member offers withdrawal certificates to the board; the board has ninety days to purchase at par, and must do so if a majority of members vote to require the purchase. Combined with the notice period, this creates a clean six-month outer bound on exit.
2. Board suspension of withdrawals is permitted only when aggregate withdrawals in a fiscal year would exceed twenty percent of share capital or impair solvency — matching the FCA-style guardrail adapted to Texas cooperative practice.
3. Former members remain liable for pre-withdrawal debts for twelve months, scoped per Section 3, clause B9, and deferred to the Utilities Code 161.060 statutory ceiling.
4. Asset lock (default): on dissolution, after creditors are paid, residual assets transfer to another asset-locked body with similar objects. Co-ownership opt-out available by member vote: residuals split by documented capital contribution as sweat equity.
5. Disposal threshold: any transfer of assets exceeding one-third of the last published balance sheet requires special resolution. No agent, board, or single director can move the network's infrastructure.
6. On exit, the complete log archive transfers to the departing operator in portable form within thirty days. The log is the operator's property.
7. Withdrawal of membership does not affect the lender's security interest in the equipment. The Tesla loan (or any fixture-filed debt) survives network exit; the successor operator or buyer inherits the filing. The network's right to remove or repossess a node is subordinate to the secured party's rights under Texas Business and Commerce Code section 9.609.

---

## Amendment History

- **v0.1 (2026-12-19):** Initial complete draft. Four amendments from homeowner red-team folded in: economic floor (A1), clawback scope to voted obligations (A2), third-party reserve custody (A3), remote-response default (A4). Texas jurisdictional review completed: 161.060 liability ceiling respected, 251.202 withdrawal mechanics matched, 161.059 reserve discretion exceeded contractually, 9.334/9.609 secured-transactions subordination added. Secured-transactions clause (Section 4, clause 4) added after red-team identified the solar-loan collateral gap.

## Open Items

1. Ground the envelope categories against real operational distributions (ELGC 300K-request baseline is volume-only; no published override/severity data exists at any scale).
2. Draft the revenue settlement formula in full — per-kWh rate, surplus-pool mechanics, assessment cap — as a term-sheet attachment.
3. Counsel review under Texas cooperative and UCC law before any node operator sees it.
4. Agent economic position (agents execute but hold no stake) remains unaddressed — a potential fourth artifact under the right-to-leave pattern.

## Three-Power Verification

| Power | Holder | Bounded by |
|---|---|---|
| Coordination authority | Agents | Published, versioned rules (Section 1) |
| Rule ownership | Members, by vote | Special resolution for amendments (Section 1, clause 1) |
| Asset title | Node operator | Never leaves the operator; network holds no fixture filings (Section 4, clause 4) |

No single party combines all three. That is the entire point of the instrument.
