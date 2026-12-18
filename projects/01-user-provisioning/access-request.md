# IAM-1001 — New employee access request (fictional)
| Field | Value |
|---|---|
| Employee ID | NS-1001 |
| User | Jordan Riley |
| UPN | jordan.riley@example.invalid |
| Department / job | Security Operations / SOC Analyst |
| HR status | Active; start 2026-01-12 |
| Requestor | HR onboarding coordinator |
| Approvals | SOC manager and application owners (simulated) |
| Access needed | SOC-Reader security group; assigned email service; SOC app read access |
| Excluded | Global Administrator, endpoint administration, vulnerability remediation administration |
| Priority | Standard onboarding |
| SLA | Ready by start date (fictional policy) |

**Decision rationale:** Read access supports monitoring and triage. Elevated administrative rights require a separate privileged-access request.

**Acceptance:** Verify identity enabled, correct group, app-specific permissions, MFA compliance and evidence attached. No real tenant activity is represented.
