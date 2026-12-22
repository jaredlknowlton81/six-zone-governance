"""EIT v0.2 Case 6 — adversarial failure injection.

Injects a hard failure at the credential revocation step of the T1 exit
sequence and asserts the adapter's fail-closed behavior:

  1. Exit terminates in explicit UNRESOLVED state — never certified,
     never silently green.
  2. Immutable audit log contains a timestamped entry for the failed
     revocation with the raw error payload preserved, not sanitized.
  3. Dependent-service notification fires despite the revocation failure,
     so no service believes access was terminated when it wasn't.

Honest label: SIMULATED. Exercises the adapter's injected backends only.
Cross-ref: docs/EIT-V0.2-FAILURE-INJECTION-CASE-6.md, Dispute Layer
unresolved-terminal principle.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Allow running from repo root or tests/
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from t1_exit_adapter import (  # noqa: E402
    T1ExitAdapter, ExitState, AuditEntry
)


# ---------------------------------------------------------------------------
# Case 6 injection: revocation fails hard at step 3.
# ---------------------------------------------------------------------------

class RevocationBomb(Exception):
    """Synthetic failure standing in for a real credential-store error."""


def failing_revoke(pid: str) -> bool:
    raise RevocationBomb(
        "credential store unreachable: connection timeout after 30s"
    )


def tracking_notify(svc: str, pid: str) -> bool:
    """Records every notification attempt so we can assert it fired."""
    tracking_notify.calls.append((svc, pid))
    return True


tracking_notify.calls = []  # type: ignore[attr-defined]


def passing_verify(pid: str) -> bool:
    return True


def passing_stamp(pid: str) -> dict:
    return {
        "memory_portable": True,
        "memory_provenance_intact": True,
        "identity_portable": True,
        "infrastructure_intact": True,
    }


# ---------------------------------------------------------------------------
# Assertions
# ---------------------------------------------------------------------------

def test_case6_revocation_failure_lands_unresolved():
    adapter = T1ExitAdapter(
        revoke_credentials=failing_revoke,
        notify_service=tracking_notify,
        verify_termination=passing_verify,
        stamp_provenance=passing_stamp,
    )
    run = adapter.run_exit(
        "participant-beta", ["irrigation", "inference", "gate"]
    )

    # 1. Explicit unresolved — never COMPLETE, never certified.
    assert run.state is ExitState.UNRESOLVED, (
        f"expected UNRESOLVED, got {run.state.value}"
    )
    assert run.state is not ExitState.COMPLETE

    # 2. Audit entry for the failed revocation: timestamped, raw error intact.
    rev_entries = [e for e in run.audit if e.step == "credential_revocation"]
    assert len(rev_entries) == 1, "exactly one revocation audit entry"
    entry = rev_entries[0]
    assert entry.success is False
    assert entry.timestamp_ns > 0, "timestamp must be present"
    assert entry.raw_error is not None, "raw error must be preserved"
    assert "timeout" in entry.raw_error.lower(), (
        "raw error must carry the unsanitized failure reason"
    )
    assert entry.payload_hash, "payload hash must be sealed"

    # Chain-head integrity: truncation would break the link.
    assert run.chain_head != "genesis"
    heads = []
    head = "genesis"
    for e in run.audit:
        body_hash = e.seal()
        head = __import__("hashlib").sha256(
            f"{head}{body_hash}".encode()
        ).hexdigest()
        heads.append(head)
    assert heads[-1] == run.chain_head, "chain head must be recomputable"

    # 3. Dependent-service notification fired despite revocation failure.
    assert len(tracking_notify.calls) == 3, (
        "all three dependent services must be notified"
    )
    notified_svcs = {svc for svc, _ in tracking_notify.calls}
    assert notified_svcs == {"irrigation", "inference", "gate"}

    # Notification audit entries exist and are marked success=True
    # (the notify step itself succeeded even though revocation didn't).
    notif_entries = [e for e in run.audit if e.step == "service_notification"]
    assert len(notif_entries) == 3
    assert all(e.success for e in notif_entries)

    # Terminal-state honesty: unresolved is the only legal landing.
    assert run.state.value == "unresolved"
    print("CASE 6 PASS — unresolved terminal, raw error preserved,")
    print("         notifications fired, chain head intact.")


if __name__ == "__main__":
    test_case6_revocation_failure_lands_unresolved()
