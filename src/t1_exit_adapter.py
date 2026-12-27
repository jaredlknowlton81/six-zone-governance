"""T1 Exit-Event Adapter — canonical executable bridge.

Status: CANONICAL (promoted 2026-12-26, revision 3.1).
Maps the T1 acceptance criteria from SOVEREIGN-NODE-GOVERNANCE-SPEC.md
(Section 7, Seam 5) into an executable sequence. The schema is the
authority; this adapter is the bridge. Cited by P6.8 (Non-Waiver) in
docs/P6-REVIEWER-INDEPENDENCE-AMENDMENT.md as the executable T1 bridge.

Acceptance criteria (all must hold):
  1. initiate exit
  2. timestamped provenance
  3. credential revocation
  4. dependent-service notification
  5. verified access termination
  6. immutable audit commit
  7. explicit unresolved state on failure — never false success

Honest label: SIMULATED by default. Pass --backend cedar to swap
in the Cedar policy engine for revocation; other callables remain
simulated until their real adapters land. Simulated steps are not
certified — the UNRESOLVED terminal state and xfail-by-default test
spec (research/sovereign-node/t1-exit-event-adapter-test-spec.md in
pi-brain) enforce that distinction.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import time
from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Callable, Optional


class ExitState(Enum):
    NOT_STARTED = "not_started"
    INITIATED = "initiated"
    PROVENANCE_STAMPED = "provenance_stamped"
    CREDENTIALS_REVOKED = "credentials_revoked"
    SERVICES_NOTIFIED = "services_notified"
    ACCESS_VERIFIED = "access_verified"
    AUDIT_COMMITTED = "audit_committed"
    COMPLETE = "complete"          # only reachable if every step succeeded
    UNRESOLVED = "unresolved"      # terminal on any failure; never certified


@dataclass
class AuditEntry:
    step: str
    timestamp_ns: int
    payload_hash: str
    success: bool
    raw_error: Optional[str] = None

    def seal(self) -> str:
        """Hash-link this entry to the prior chain head."""
        body = json.dumps(asdict(self), sort_keys=True)
        return hashlib.sha256(body.encode()).hexdigest()


@dataclass
class ExitRun:
    run_id: str
    state: ExitState = ExitState.NOT_STARTED
    audit: list[AuditEntry] = field(default_factory=list)
    chain_head: str = "genesis"
    meaningful_exit_pass: Optional[bool] = None

    def _append(self, step: str, success: bool, payload: dict,
                error: Optional[str] = None) -> None:
        entry = AuditEntry(
            step=step,
            timestamp_ns=time.time_ns(),
            payload_hash=hashlib.sha256(
                json.dumps(payload, sort_keys=True).encode()).hexdigest(),
            success=success,
            raw_error=error,
        )
        entry_hash = entry.seal()
        # chain: each entry hashes the prior head in, so truncation is detectable
        self.chain_head = hashlib.sha256(
            f"{self.chain_head}{entry_hash}".encode()).hexdigest()
        self.audit.append(entry)

    def _fail(self, step: str, payload: dict, error: str) -> None:
        """Any failure lands here. Unresolved is terminal and never certified."""
        self._append(step, False, payload, error)
        self.state = ExitState.UNRESOLVED


class T1ExitAdapter:
    """Seven-step exit sequence. Fail-closed at every seam."""

    def __init__(
        self,
        revoke_credentials: Callable[[str], bool],
        notify_service: Callable[[str, str], bool],
        verify_termination: Callable[[str], bool],
        stamp_provenance: Callable[[str], dict],
    ):
        self._revoke = revoke_credentials
        self._notify = notify_service
        self._verify = verify_termination
        self._stamp = stamp_provenance

    def run_exit(self, participant_id: str,
                 dependent_services: list[str]) -> ExitRun:
        run = ExitRun(run_id=f"exit-{participant_id}-{time.time_ns()}")

        # 1. Initiate
        run.state = ExitState.INITIATED
        run._append("initiate", True, {"participant": participant_id})

        # 2. Timestamped provenance (Zone 4)
        try:
            prov = self._stamp(participant_id)
            required = {"memory_portable", "memory_provenance_intact",
                        "identity_portable", "infrastructure_intact"}
            if not required.issuperset(prov.keys()):
                raise ValueError(f"provenance missing fields: "
                                 f"{required - prov.keys()}")
            run._append("provenance_stamp", True, prov)
            run.state = ExitState.PROVENANCE_STAMPED
            run.meaningful_exit_pass = all(prov.values())
        except Exception as e:
            run._fail("provenance_stamp", {}, str(e))
            return run

        # 3. Credential revocation (Zone 3 — no credential persists)
        try:
            ok = self._revoke(participant_id)
            if not ok:
                raise RuntimeError("revocation returned false")
            run._append("credential_revocation", True,
                         {"participant": participant_id})
            run.state = ExitState.CREDENTIALS_REVOKED
        except Exception as e:
            run._fail("credential_revocation", {}, str(e))
            return run

        # 4. Dependent-service notification (fires EVEN IF revocation failed
        #    upstream — but here revocation succeeded, so notify normally)
        notified = []
        for svc in dependent_services:
            try:
                ok = self._notify(svc, participant_id)
                notified.append(ok)
                run._append("service_notification", ok,
                             {"service": svc, "participant": participant_id})
            except Exception as e:
                run._fail("service_notification",
                          {"service": svc}, str(e))
                return run
        if not all(notified):
            run._fail("service_notification", {"results": notified},
                      "one or more notifications returned false")
            return run
        run.state = ExitState.SERVICES_NOTIFIED

        # 5. Verified access termination
        try:
            terminated = self._verify(participant_id)
            if not terminated:
                raise RuntimeError("access still live after revocation")
            run._append("access_verification", True,
                         {"participant": participant_id})
            run.state = ExitState.ACCESS_VERIFIED
        except Exception as e:
            run._fail("access_verification", {}, str(e))
            return run

        # 6. Immutable audit commit (Zone 4 — survives the node)
        run._append("audit_commit", True,
                     {"chain_head": run.chain_head,
                      "entry_count": len(run.audit)})
        run.state = ExitState.AUDIT_COMMITTED

        # 7. Complete ONLY if every step succeeded and the meaningful-exit
        #    test passed. Otherwise unresolved.
        if run.meaningful_exit_pass:
            run.state = ExitState.COMPLETE
        else:
            run.state = ExitState.UNRESOLVED
        return run


# ---------------------------------------------------------------------------
# Simulated backends. cedar_revoke swaps in via --backend cedar.
# ---------------------------------------------------------------------------

def _sim_stamp(pid: str) -> dict:
    return {"memory_portable": True, "memory_provenance_intact": True,
            "identity_portable": True, "infrastructure_intact": True}


def _sim_revoke(pid: str) -> bool:
    return True


def _sim_notify(svc: str, pid: str) -> bool:
    return True


def _sim_verify(pid: str) -> bool:
    return True


def _build_revoke(backend: str) -> Callable[[str], bool]:
    if backend == "cedar":
        from cedar_revoke import cedar_revoke
        return cedar_revoke
    if backend == "sim":
        return _sim_revoke
    raise ValueError(f"unknown backend: {backend}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="T1 Exit Adapter runner")
    parser.add_argument("--backend", choices=["sim", "cedar"], default="sim",
                        help="revocation backend (default: sim)")
    parser.add_argument("--participant", default="participant-alpha")
    parser.add_argument("--services", default="irrigation,inference",
                        help="comma-separated dependent services")
    args = parser.parse_args()

    revoke_fn = _build_revoke(args.backend)
    adapter = T1ExitAdapter(revoke_fn, _sim_notify, _sim_verify, _sim_stamp)
    services = [s.strip() for s in args.services.split(",") if s.strip()]
    result = adapter.run_exit(args.participant, services)
    print(result.state.value, result.meaningful_exit_pass,
          len(result.audit), f"backend={args.backend}")
