"""SQLite verify backend for T1 exit adapter.

First real verify_termination backend. Replaces _sim_verify with a
local session table: rows are active sessions keyed by participant.
verify returns True only when zero live rows remain for that
participant. Schema is minimal — one table, no ORM — so it runs
on the homestead node's constrained storage without dependencies
beyond the Python standard library.

Honest label: REAL local state. Not simulated. The table is the
source of truth for "access still live."
"""

from __future__ import annotations

import sqlite3
import time
from pathlib import Path
from typing import Callable


_DEFAULT_DB = Path(__file__).resolve().parent.parent / "data" / "sessions.db"


class SessionStore:
    """Minimal session ledger. One table: sessions(participant, service, opened_ns, closed_ns)."""

    def __init__(self, db_path: Path = _DEFAULT_DB):
        self._db_path = db_path
        db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(db_path))
        self._conn.execute(
            "CREATE TABLE IF NOT EXISTS sessions ("
            "participant TEXT NOT NULL, "
            "service TEXT NOT NULL, "
            "opened_ns INTEGER NOT NULL, "
            "closed_ns INTEGER)"
        )
        self._conn.commit()

    def open_session(self, participant: str, service: str) -> None:
        self._conn.execute(
            "INSERT INTO sessions (participant, service, opened_ns, closed_ns) "
            "VALUES (?, ?, ?, NULL)",
            (participant, service, time.time_ns()),
        )
        self._conn.commit()

    def close_session(self, participant: str, service: str) -> None:
        self._conn.execute(
            "UPDATE sessions SET closed_ns = ? "
            "WHERE participant = ? AND service = ? AND closed_ns IS NULL",
            (time.time_ns(), participant, service),
        )
        self._conn.commit()

    def live_sessions(self, participant: str) -> int:
        row = self._conn.execute(
            "SELECT COUNT(*) FROM sessions "
            "WHERE participant = ? AND closed_ns IS NULL",
            (participant,),
        ).fetchone()
        return row[0]

    def close(self) -> None:
        self._conn.close()


def sqlite_verify(store: SessionStore) -> Callable[[str], bool]:
    """Build the verify callable the adapter expects: (participant) -> bool.

    Returns True only when the participant has zero open sessions.
    A non-zero count means access is still live — the adapter's
    step 5 raises and routes to unresolved.
    """
    def _verify(participant_id: str) -> bool:
        return store.live_sessions(participant_id) == 0
    return _verify


if __name__ == "__main__":
    # Smoke test: open two sessions, verify fails; close both, verify passes.
    store = SessionStore(Path("/tmp/t1_verify_smoke.db"))
    verify = sqlite_verify(store)
    store.open_session("participant-alpha", "irrigation")
    store.open_session("participant-alpha", "inference")
    print("with live sessions:", verify("participant-alpha"))  # expect False
    store.close_session("participant-alpha", "irrigation")
    store.close_session("participant-alpha", "inference")
    print("after close:", verify("participant-alpha"))  # expect True
    store.close()