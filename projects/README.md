# Identity & Access Management portfolio

**Anthony Omudu · Identity security · Access governance**

Seven enterprise IAM case studies organized around the fictional Northstar Services company. Each project provides implementation runbooks, synthetic sample records, acceptance tests, and an evidence collection template. No production data or undocumented professional experience is claimed.

| Case study | Main deliverable | Status |
|---|---|---|
| [01 — Enterprise user provisioning](01-user-provisioning/README.md) | Approved request, application matrix, ticket exemplar | Documentation published |
| [02 — JML lifecycle](02-jml-lifecycle/README.md) | HR event feed and entitlement delta | Documentation published |
| [03 — RBAC](03-rbac/README.md) | Python entitlement analysis and SoD detection | Offline tests passed (4/4) |
| [04 — MFA and Conditional Access](04-mfa-conditional-access/README.md) | Policy proposal, pilot and rollback | Documentation published |
| [05 — Access certification](05-access-certification/README.md) | Review campaign, metrics and remediation | Synthetic analysis |
| [06 — Sentinel identity monitoring](06-sentinel-monitoring/README.md) | KQL queries and offline Python triage | Offline tests passed (3/3); KQL live test pending |
| [07 — Privileged access and PIM](07-privileged-access/README.md) | Role inventory, activation request and policy | Documentation published |

## Reproduce the automated checks

Python 3.10+ and its standard library are sufficient.

```bash
git clone https://github.com/luvtzee/luvtzee.git
cd luvtzee/projects/03-rbac
python3 -m unittest -v
python3 audit_rbac.py
cd ../06-sentinel-monitoring
python3 -m unittest -v
python3 triage.py
```

## Portfolio documentation standards

- Record a request ID, precise scope, approval and business rationale.
- Work only in authorized environments; use a test tenant for configuration exercises.
- Capture actual positive and negative validation with UTC timestamps; do not present expected outcomes as observed.
- Never commit passwords, authentication codes, QR codes, secret keys, tokens, real employee PII, client details or confidential logs. Redact screenshots before publishing.
- Document failure, corrective action and final verification, rather than representing incomplete work as resolved.

[Shared IAM ticket and evidence templates](shared/README.md) · [Return to the profile](../README.md)
