# INC-6101 — Sign-in anomaly (synthetic)

**Priority:** Medium pending corroboration | **Status:** Simulated triage, no confirmed compromise.

| UTC time | Observation |
|---|---|
| 10:01–10:08 | Five unsuccessful sign-ins for jordan.riley@example.invalid from 192.0.2.10 |
| 10:10 | One successful sign-in after the cluster |
| 10:00–10:05 | Separate identity shows a success before five failures; does not satisfy the later-success query |

**Hypotheses:** legitimate user retry, shared IP activity, or unauthorized access; no conclusion based on the sample alone.

**Next actions:** check authentication details, Conditional Access outcomes, device context and related audit events; verify user activity with approved contact procedure; escalate to IR if indicators corroborate compromise. If authorized, consider session revocation and appropriate account protection. Evidence needed: timeline, query output, user verification, decisions and resolution.

Offline reproduction: `python3 triage.py` and `python3 -m unittest -v` from this folder. Real logs must not be exported to a public repository.
