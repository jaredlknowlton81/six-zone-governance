# Six-Zone Governance

A governance architecture for multi-agent systems where authority stays local, every inter-zone handoff requires consent, and exit obstruction is a first-class escalation trigger — not an afterthought.

## The Problem

Multi-agent systems are converging on technical enforcement (policy languages, identity infra, credential checks) but almost nobody has a unified registry for social escalation: what happens when an agent can't leave, when permissions persist after revocation, when multiple agents depart at once, when a governance arrangement fails. This spec is the first known attempt to treat those as one coherent system.

## The Six Zones

1. **Constitutional Kernel** — Non-negotiable guarantees. Protect autonomy and technical effectiveness. Prevent unauthorized overrides of foundational rights. (Maps to Cedar policy language: forbid rules no permit can override.)

2. **Local Sovereignty** — Community decision-making authority and infrastructure. Permission-committed bridges between local nodes. Explicitly authorized handoffs only. (Maps to Microsoft Entra automatic agent identities.)

3. **Cross-Network Interoperability** — Explicit scope, expiry, and revocation of permissions. Prevent silent authority transfer. (Maps to W3C Verifiable Credentials checked at gateway points.)

4. **Movement Log & Evidence Provenance** — Timestamped, hash-linked record of every observation, interpretation, decision, outcome, closure. (Maps to S3 Object Lock or DarkMatter sealed proof bundles.)

5. **Local Governance & Consent** — Every inter-zone handoff requires consent. Material protocol changes require explicit authorization. (Maps to Das EP-51 non-delegable owner veto.)

6. **Feedback, Escalation & Remediation** — Detect, timestamp, preserve, route, review, remediate, verify, close. Eight trigger types (T1–T8). (Maps to Gavel tiered autonomy plus Agentic Circuit Breaker.)

## Escalation Triggers (T1–T8)

| ID | Trigger | Core Condition |
|----|---------|---------------|
| T1 | Exit Obstruction | Participant cannot leave freely or without penalty |
| T2 | Permission Persistence | Permissions remain after expiry or revocation |
| T3 | Clustered Exits | Multiple agents leave within a relevant period |
| T4 | Viability Failure | Community or governance arrangement fails |
| T5 | Unresolved Reconciliation | Condition remains unresolved beyond requirements |
| T6 | Verified Contradiction | Contradiction verified or retry budget exhausted |
| T7 | Correlated Infrastructure Failure | Multiple failures in shared infrastructure |
| T8 | Policy Review Trigger | Three consecutive deadline overruns in 30 days |

## Governance Principles

1. Dialogue is not authorization.
2. No objection recorded does not mean authorization.
3. Authority remains local unless explicitly and narrowly delegated.
4. Majority decisions cannot override reserved local authority.
5. Material protocol changes require technically effective, explicit consent and non-punitive process.
6. Material protocol changes require explicit consent from the parties whose consent is required.
7. Escalation must be evidence-based, reviewable, and accountable.

## Status

Spec only. No implementation. Locked baseline December 12, 2026. Distinguishes confirmed facts (component capabilities, test counts) from project claims (roadmap phases, patent status).

Full spec: [SPEC.md](SPEC.md)

## License

MIT. See [LICENSE](LICENSE).

## Support

This work is sustained by sponsors and readers who want it to continue. [Sponsor](https://github.com/sponsors/jaredlknowlton81)