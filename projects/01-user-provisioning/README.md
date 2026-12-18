# Enterprise user provisioning

> **Portfolio case study — fictional enterprise.** Design and sample artifacts are published; live configuration, screenshots and production outcomes are not claimed.

**Objective:** translate approved business access into verifiable, least-privilege account assignments. Scope: Entra ID and Microsoft 365, with application provisioning checkpoints for Qualys, Zoho Mail, Action1 and Defender where applicable. The application matrix includes optional vendor-specific lab paths; Microsoft 365 and Zoho Mail are alternative mail scenarios unless separately approved.

## Business scenario

Northstar Services (fictional) hires Jordan Riley, a SOC analyst. The Security Operations manager approves standard SOC-reader access, not administrative rights. The HR record and application owner authorization are the sources of truth.

## Deliverables

- [Sample service desk access request](access-request.md)
- [Application entitlement and approval matrix](application-access.csv)
- [Ticket resolution example (simulated)](ticket-resolution.md)
- [Test plan](test-plan.csv) — expected outcomes and fields for observed results
- [Evidence register](evidence-register.csv) — blank collection template for an authorized lab

## Implementation runbook

1. Validate HR identity, manager, start date, unique account name and approved access request; stop if any field or approval is missing.
2. In an authorized test tenant, create the employee account using the approved naming convention. Set identity attributes and manager relationship. Allocate only required licensed services.
3. Assign the approved SOC security group. Verify resulting app roles and inherited permissions. Use application-owner approved roles for each downstream application; do not assume that directory group membership automatically grants access.
4. Deliver initial credential or activation invitation through an approved secure channel; verify MFA registration under company policy. Never write credentials or invitation links into the ticket.
5. Test sign-in with the lab identity and validate an allowed read-only action plus a denied admin action; capture redacted evidence.
6. Record each app status. Escalate failures to the application owner; close the request only after verification and manager acknowledgement.

## Validation and acceptance

All mandatory access must match the approved request. No privileged roles, unexpected groups, incomplete downstream provisioning, or credentials in evidence. Failed tests remain open until remediated.

## Risk and control considerations

Duplicate accounts, over-provisioning and delayed activation are primary risks. Use manager and app-owner approvals, independent verification, MFA and auditable ticket closure. For reversal, remove only newly assigned entitlements, revoke active sessions if appropriate, and disable a newly created account only with authorization.

## References

- [Microsoft Entra governance deployment guide](https://learn.microsoft.com/entra/architecture/governance-deployment-intro)
- [Microsoft Entra group management](https://learn.microsoft.com/en-us/entra/fundamentals/how-to-manage-groups)

[Back to the IAM portfolio](../../README.md)
