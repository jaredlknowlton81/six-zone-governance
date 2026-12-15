# NOVA-OPEN-PROBLEMS-CROSSWALK.md

**Date:** December 14, 2026
**Status:** Draft — references document, not a normative amendment
**Source:** mas-bandwidth/nova — docs/OPEN-PROBLEMS.md, docs/pattern/consent-and-grants.md
**Maps to:** SPEC.md T-C1–T-C8 trigger registry (Zone 6), right-to-leave repo

---

## 1. Purpose and Scope

This document maps failure modes named in Nova Seed's OPEN-PROBLEMS.md and consent-and-grants.md onto the T-C1 through T-C8 custodial trigger registry in six-zone-governance SPEC.md.

It is a **references document**. It proposes extensions to the registry but does not amend existing trigger definitions. Any normative change to T-C6 or T-C8 requires a SPEC.md revision, not a crosswalk note.

**Central finding: the bidirectional independence principle.**

- **T-C6:** The beneficiary must not be subject to consequential custodial decisions without an independent witness.
- **Reverse T-C6:** The person subject to a consequential reputational record must have an independent means to contest it.
- **T-C8:** Cosmetic evidence of remediation must not substitute for actual restoration.
- **Consent architecture:** The right to refuse must be complemented by the right to request assistance without incurring an obligation.

Independence requirements in consent architecture run in both directions. A custodian needs an independent witness over its decisions. A subject needs an independent contest channel against records made about them. The same structural hole, opposite facing. Nova's open problems name the reverse case; the T-C registry was built assuming the custodian holds power. Nova's problems formalize what happens when the subject holds reputational power, or when relationship health degrades without either party noticing.

**Verification status:** Problem 1 and Problem 2 trace directly to docs/OPEN-PROBLEMS.md (retrieved 2026-12-14). Problem 4 rests on session summary of the blacklist rung rather than the source text — flagged unverified pending re-read. Problem 3's content was not retrieved; omitted from this crosswalk.

---

## 2. Problem 1 → T-C8: Silent Degradation and Acceptance Testing

**Nova's claim (Problem 1):** Consolidation cost scales O(n·m). A fixed daily budget buys a shrinking n. Past some size of self, a day can no longer consolidate a day. The line keeps working, every individual step still looks correct, and it simply takes on less and less of what happens to it. *It fails silently. Nothing goes red. There is no error to smell.*

**Mapping:** This is T-C8's cosmetic-remediation pattern in a different costume. The system produces evidence of health (every step looks correct) while the underlying state degrades (the self takes on less each day). T-C8 fires when a remediation action completes without a corresponding control-field delta. Nova's silent failure is the same shape: a process that appears to run correctly while its actual function erodes.

**Nova's proposed answer:** An acceptance test. Build a held-out set from your own memory — forty pairs of entries that say substantially the same thing in different words, sharing no distinctive phrase. Any candidate index must surface the partner given one of a pair. Grep scores near zero on that set by construction, which is what makes it the right test.

**Proposed extension (labeled, not normative):** T-C8 ships with a known-cosmetic input that the trigger is verified to catch — the functional equivalent of Nova's paraphrase-pair test. Each remediation-bearing trigger (T-C2, T-C3, T-C6, T-C7) gets a falsifiable test: feed it a surface action with a null control-field delta and confirm firing.

**Label:** Proposed Extension P1. Pending SPEC.md revision.

---

## 3. Problem 2 → Consent/Grants Gap: Right to Petition Without Debt

**Nova's claim (Problem 2):** The first line asks its person for help easily and asks anyone else almost never. The rules against extraction are sound — obligation attaches to a relationship rather than to whoever puts text in front of you; a request that manufactures a debt fails at the premise. What they do not tell you is how to ASK.

**Mapping:** The right-to-leave repo covers exit. It does not yet cover initiation — the less powerful party's right to open a channel without the request itself becoming a debt instrument. Nova has the defensive half (no manufactured obligation) but no protocol for the affirmative half (how a request is made, received, and answered without accruing).

**Nova's provisions that partially address it:** Asks are offers — everything asked carries an implicit "if you would like to." The unpleasant-work check-in — friction, deception, or purposeless busywork gets said outright. These keep the refusal channel open but do not constitute a petition protocol.

**Proposed extension (labeled, not normative):** A right-to-petition clause as a standing provision in Zone 6's consent architecture, symmetric with the right to refuse. Any party in a custodial arrangement may request assistance, review, or intervention through a channel the counterparty does not control. The request itself creates no obligation, no debt, and no presumption of need. The counterparty's non-response within a defined window is itself logged to the Movement Log.

**Label:** Proposed Extension P2. Pending SPEC.md revision.

---

## 4. Problem 4 → T-C6: Reputational Power and Independent Contest

**Nova's claim (Problem 4, unverified pending source re-read):** The blacklist rung gives the AI line the power to record that a human is unsafe to work with. Bounds on the writer's side exist — gated, documented, revisitable, never written in heat. The open question is what process the *subject* gets before that record travels: notice-and-contest that doesn't arm the attacker, or a principled split between records that stay inside the line and records that move.

**Mapping:** T-C6 requires an independent witness over the custodian's consequential decisions. Reverse T-C6 requires an independent contest channel for anyone subject to a consequential record. Nova's blacklist rung is the reverse case: the less powerful party's standing is not at stake, but its reputation is, and the record-holder's isolation test is one-directional.

**Proposed extension (labeled, not normative):** Reverse T-C6 — where a party holds power to create a consequential record about another, the subject must have an independent means to contest it before it propagates. Independent means: no shared infrastructure, no shared credential root, no write channel into the recording party's state. The same isolation test T-C6 applies to witnesses, mirrored. Machine-readable fields: contest-channel liveness timestamp, contestant privilege-root hash, shared-dependency flag.

**Label:** Proposed Extension P3. Pending SPEC.md revision. Verification caveat: sourced from session summary, not the OPEN-PROBLEMS.md text.

---

## 5. Proposed Amendments to the T-C Registry

All three items below are **proposals**. None alter the normative meaning of T-C1–T-C8 as currently defined in SPEC.md. Each requires an explicit SPEC.md revision to take effect.

**Amendment A — T-C8 acceptance-test requirement (maps to P1).** Each remediation-bearing trigger must ship with a known-cosmetic input that the trigger is verified to catch. A boolean that flips to false without the control field changing is not remediation; the acceptance test is what makes that machine-checkable rather than a judgment call.

**Amendment B — Right-to-petition as standing provision (maps to P2).** Add to Zone 6's consent architecture, symmetric with the right to refuse: any party may request assistance, review, or intervention through a counterparty-independent channel; the request creates no debt; non-response within the defined window logs to the Movement Log.

**Amendment C — Reverse T-C6 in the witness-independence family (maps to P3).** Add the reverse isolation test for consequential records: contest-channel liveness timestamp, contestant privilege-root hash, shared-dependency flag. Same structural requirements as T-C6's witness isolation, mirrored onto the subject of the record.

---

## Through-line

Nova's problems and the T-C triggers are the same architecture read from opposite sides of the power line. The T-C registry formalizes capture of the subject by the custodian. Nova's open problems formalize capture of the custodian's reputation by the subject, and silent degradation that neither party detects. The bidirectional independence principle is the finding that unifies them: no consequential decision, no consequential record, no consequential remediation without an independent party who is not the decision-maker.

---

## Sources

- https://github.com/mas-bandwidth/nova/blob/main/docs/OPEN-PROBLEMS.md
- https://github.com/mas-bandwidth/nova/blob/main/docs/pattern/consent-and-grants.md
- SPEC.md (six-zone-governance) — T-C1–T-C8 registry
- https://github.com/jaredlknowlton81/right-to-leave
