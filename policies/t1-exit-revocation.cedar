// T1 Exit Revocation Policy — Cedar forbid template.
//
// Active while an exit run is in progress for this principal.
// Denies the exiting participant every action on every resource.
// The Python adapter (src/cedar_revoke.py) renders the
// participant-specific line at evaluation time.
//
// Honest label: SPEC. Requires the Cedar CLI or cedarpy
// to evaluate. Not yet wired to a live identity store.

forbid (
    principal == Node::"PARTICIPANT_ID_PLACEHOLDER",
    action,
    resource
);
