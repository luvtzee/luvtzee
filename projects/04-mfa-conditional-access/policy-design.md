# Proposed Conditional Access design (fictional)

| Policy | Target | Control | Initial state |
|---|---|---|---|
| CA-101 | Pilot employee security group; designated lab cloud apps | Require MFA | Report-only |
| CA-102 | Authorized pilot privileged administrators; lab admin apps | Require an approved phishing-resistant authentication strength where supported | Report-only |

**Exclusions:** emergency access identities excluded from policies that would block or restrict emergency sign-in; verify independently. Other exclusions are time-limited, documented and reviewed; non-interactive/workload identity controls are evaluated separately.

**Owners:** IAM designs; security reviews; designated admin implements; service owners approve the impact; help desk supports users.

**Preconditions:** appropriate licensing, method registration, baseline sign-in review, tested emergency account access, approval and communication. Policy names and scope are illustrative, not exported settings.
