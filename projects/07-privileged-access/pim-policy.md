# Privileged role policy — fictional design

| Control | Proposed standard |
|---|---|
| Eligibility | Business owner's request and resource owner authorization |
| Activation | Time-limited; example maximum one hour for pilot |
| Authorization | Independent approver and ticket justification |
| Authentication | Policy-specified strong auth where supported |
| Scope | Minimum role permissions and eligible supported resource scope |
| Monitoring | Audit activation events and actions; alert on unusual use |
| Review | Quarterly or on job change; remove stale assignments |
| Recovery | Separate tested emergency access accounts |

**Remediation:** prioritize standing administrative grants; validate legitimate dependencies and reduce access only through authorized change control. Monitor and document expiry and actual access revocation. No secrets, real identities or configuration exports appear in this portfolio.
