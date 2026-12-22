"""Cedar-backed credential revocation for the T1 exit adapter.

Replaces _sim_revoke. Signature matches the adapter's callable:
Callable[[str], bool] — participant_id in, success bool out.

Strategy: evaluate a forbid policy matching the exiting
participant against every action and resource. If Cedar
returns DENY, revocation is effective — nothing the
participant holds authorizes anymore.

Honest label: SPEC. Evaluates via the Cedar CLI in a
temp directory. Swap for cedarpy or a hosted PDP when
the identity layer goes live.
"""

from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path


def cedar_revoke(participant_id: str) -> bool:
    """Return True iff Cedar denies the participant all actions."""
    policy = (
        f'forbid (\n'
        f'    principal == Node::"{participant_id}",\n'
        f'    action,\n'
        f'    resource\n'
        f');'
    )
    request = {
        "principal": f'Node::"{participant_id}"',
        "action": 'Action::"any"",
        "resource": 'Node::"any"",
        "context": {},
    }
    schema = (
        'entity Node;\n'
        'action any appliesTo {\n'
        '    principal: [Node],\n'
        '    resource: [Node]\n'
        '};'
    )
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / "policy.cedar").write_text(policy)
        (td / "request.json").write_text(json.dumps(request))
        (td / "schema.cedarschema").write_text(schema)
        try:
            result = subprocess.run(
                ["cedar", "authorize",
                 "--policies", str(td / "policy.cedar"),
                 "--schema", str(td / "schema.cedarschema"),
                 "--request-json", str(td / "request.json")],
                capture_output=True, text=True, timeout=10,
            )
        except FileNotFoundError as e:
            raise RuntimeError(
                "cedar CLI not found on PATH") from e
        except subprocess.TimeoutExpired as e:
            raise RuntimeError("cedar evaluation timed out") from e
    # DENY means the forbid matched → revocation effective.
    return "DENY" in result.stdout


if __name__ == "__main__":
    print(cedar_revoke("participant-alpha"))
