# MFA & Conditional Access policy design

> **Portfolio case study — fictional enterprise.** Design and sample artifacts are published; live configuration, screenshots and production outcomes are not claimed.

**Objective:** reduce unauthorized sign-in risk through staged, testable authentication policy changes. Includes a proposal, rollback plan and a decision matrix—not a production deployment.

## Business scenario

Northstar Services (fictional) needs MFA for standard employees accessing cloud apps and stricter authentication for privileged roles. IT must avoid accidental tenant lockout. The pilot uses authorized test users only.

## Deliverables

- [Proposed policy specification](policy-design.md)
- [Change approval and rollback plan](change-and-rollback.md)
- [Expected policy evaluations](decision-matrix.csv)
- [Test plan](test-plan.csv) — expected outcomes and fields for observed results
- [Evidence register](evidence-register.csv) — collect redacted evidence in an authorized lab

## Implementation runbook

1. Confirm license eligibility, appropriate admin authorization, authentication method policy, test accounts and a documented recovery process. Coordinate with security and change management.
2. Inventory existing policies and their overlapping scopes. Identify a dedicated pilot group and test emergency administrative access before changes.
3. Define a pilot Conditional Access policy requiring MFA for targeted users and resources. Design exclusions carefully, especially emergency accounts when enforcement restricts access. Do not broadly exempt ordinary users or service identities without separate review.
4. Start with report-only mode; evaluate sign-in log policy outcomes, use What If analysis when available, and run the test matrix. Report-only results are evaluation evidence, not proof that access is blocked.
5. Request approval and enable enforcement for the isolated pilot, validate positive and negative cases, and monitor failures. Roll out to further groups in staged waves only with approval.
6. Document actual policy configuration, sign-in results, exception owners and review date. Roll back to report-only or disabled for the affected pilot policy if predefined failure criteria are met by the authorized administrator.

## Validation and acceptance

Pilot users can authenticate with a permitted factor; blocked or missing authentication is handled as expected in the enforced policy; emergency access remains independently tested; results for excluded users are documented. Report-only does not grant or deny access by itself.

## Risk and control considerations

Avoid global enforcement before impact assessment. Never publish MFA QR codes, recovery codes, credentials, real tenant IDs or authentication tokens. MFA does not eliminate phishing; use phishing-resistant methods where appropriate and supported.

## References

- [Emergency access account guidance](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access)

[Back to the IAM portfolio](../../README.md)
