# The Exit Cost Test → T1 Exit-Event Adapter Mapping

Companion to the assessment in [FILM-MAPPINGS.md](../FILM-MAPPINGS.md) and the first build task in [SOVEREIGN-NODE-GOVERNANCE-SPEC.md](SOVEREIGN-NODE-GOVERNANCE-SPEC.md). Created 2026-12-21.

## The Shared Premise

The Exit Cost Test infographic stages a dystopian society where exit is formally permitted but practically impossible. The T1 exit-event adapter exists to solve the inverse problem: making exit not just permitted but provably executed.

One is a warning about what happens when exit is theater. The other is the specification for exit that cannot be theater.

## Mapping

| Infographic Element | T1 Acceptance Criterion |
|---|---|
| Formal permission to leave (the right on paper) | Initiate-exit trigger — the event that starts the sequence |
| Actual capacity to leave (the missing piece) | The remaining six criteria: timestamped provenance, credential revocation, dependent-service notification, verified access termination, immutable audit, explicit unresolved state on failure |
| Bureaucratic obstruction (the gap the scene dramatizes) | Explicit unresolved state on failure — never false success. The system must be able to say "exit did not complete" rather than silently pretending it did |
| Institutional control of the exit process | The open question below |

## The Key Difference

In the infographic, the authority being exited from also controls the exit mechanism. Every step of departure is subject to the same institutional discretion that the departure is meant to escape. That is the failure mode.

T1's design response is evidence over discretion: each acceptance criterion produces an artifact (timestamp, revocation record, notification log, termination verification, audit entry) that exists independent of any claim the exiting authority might make. The exit is real because it is witnessed in records, not because the system says it is real.

## What the Infographic Still Exposes

T1 closes the gap between formal and actual exit for the mechanical steps. It does not close the gap for the conditions under which exit becomes necessary. The infographic's deeper point — that a system can be structured so that leaving is always the wrong choice, always too costly, always punished — is a governance problem, not an engineering one. The adapter makes the door real. It cannot make the room worth staying in or the hallway safe.

## Open Question

Can instrumentation fully close the gap the infographic identifies, or does some version of the dystopian failure mode persist in any system where the exit mechanism is controlled by the same authority being exited from? T1 answers the mechanical half. The constitutional half — whether the authority that built the exit path can also be the authority that blocks it — remains the standing research question for the Sovereign Node project.
