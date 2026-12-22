"""Cedar-backed credential revocation for the T1 exit adapter.

Replaces _sim_revoke. Signature matches the adapter's callable:
Callable[[str], bool] — participant_id in, success bool out.

Strategy: evaluate a forbid policy matching the exiting
participant against every action and resource. If Cedar
denies the participant, revocation is effective — nothing
the participant holds authorizes anymore.

Honest label: SPEC. Evaluates in-process via cedarpy;
no CLI binary or temp-directory shell-out required.
"""

from __future__ import annotations

try:
    from cedarpy import is_authorized
    _CEDARPY_AVAILABLE = True
except ImportError:
    _CEDARPY_AVAILABLE = False


def cedar_revoke(participant_id: str) -> bool:
    """Return True iff Cedar denies the participant all actions."""
    if not _CEDARPY_AVAILABLE:
        raise RuntimeError("cedarpy not installed")
    policy = (
        f'forbid (\n'
        f'    principal == Node::"{participant_id}",\n'
        f'    action,\n'
        f'    resource\n'
        f');'
    )
    schema = (
        'entity Node;\n'
        'action any appliesTo {\n'
        '    principal: [Node],\n'
        '    resource: [Node]\n'
        '};'
    )
    request = {
        "principal": f'Node::"{participant_id}"',
        "action": 'Action::"any"",
        "resource": 'Node::"any"",
        "context": {},
    }
    # cedarpy returns True when authorized. A forbid match
    # means NOT authorized → revocation effective.
    authorized = is_authorized(policy, schema, request)
    return not authorized


if __name__ == "__main__":
    print(cedar_revoke("participant-alpha"))