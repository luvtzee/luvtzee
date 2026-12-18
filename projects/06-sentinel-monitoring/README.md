# Microsoft Sentinel identity security monitoring

> **Portfolio case study — fictional enterprise.** Design and sample artifacts are published; live configuration, screenshots and production outcomes are not claimed.

**Objective:** triage suspicious sign-in patterns using Kusto Query Language (KQL) and a reproducible offline simulation. The dataset contains reserved documentation IP addresses and fictional users.

## Business scenario

Northstar Services (fictional) wants a detection for clustered unsuccessful sign-ins and repeated failures followed by a success. This is a triage signal, not proof of account compromise.

## Deliverables

- [Two reusable KQL detection examples](detections.kql)
- [Synthetic sign-in fixture](sample-signins.csv)
- [Offline Python detection simulator](triage.py)
- [Automated fixture and ordering tests](test_triage.py)
- [Sample incident triage report](incident-report.md)
- [Verified offline test results](verification.md)
- [Test plan](test-plan.csv) — expected outcomes and fields for observed results
- [Evidence register](evidence-register.csv) — collect redacted evidence in an authorized lab

## Implementation runbook

1. In an authorized workspace, ensure the Entra sign-in log data source is configured, the table is populated, and analyst access and retention are approved. Confirm field names and data types before use.
2. Read the KQL queries. Query A identifies identities and IPs with at least five failures in a 15-minute bin. Query B identifies a prior-failure pattern followed by a success within the same bin, using explicit time ordering.
3. For an offline demonstration, run `python3 triage.py` against the synthetic CSV fixture. It mirrors the fixed-bin logic; it does not deploy a Sentinel rule.
4. In a lab, validate thresholds against benign patterns, identify false positives and tune. Correlate findings with device, app, MFA, Conditional Access, risk indicators and audit logs where available.
5. Record incident severity and confidence, contact the identity owner through approved means, and escalate credible compromise to the incident response team. Containment actions require authorization. Preserve case timeline and evidence.
6. Re-query after authorized remediation and document disposition, including evidence limitations.

## Validation and acceptance

The sample produces two high-failure clusters, one with a later success; a successful event before failures does not qualify as a later success. Unit tests demonstrate boundary and ordering behavior. Production KQL execution and detection tuning remain to be validated.

## Risk and control considerations

Fixed time bins can miss activity spanning bin boundaries. ResultType nonzero is an unsuccessful sign-in indicator, not proof of bad passwords or malicious activity. Avoid decisions based only on geolocation or IP; shared egress and legitimate typing errors can generate false positives.

## References

- [Azure Monitor SignInLogs query examples](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/queries/signinlogs)
- [Microsoft Entra activity logs in Log Analytics](https://learn.microsoft.com/en-us/azure/active-directory/reports-monitoring/howto-analyze-activity-logs-log-analytics)

[Back to the IAM portfolio](../../README.md)
