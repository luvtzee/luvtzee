# Privileged access management & PIM

> **Portfolio case study — fictional enterprise.** Design and sample artifacts are published; live configuration, screenshots and production outcomes are not claimed.

**Objective:** reduce standing high-privilege access with accountable, scoped, just-in-time assignments and review. This is an implementation design and sample request, not a claim of production PIM administration.

## Business scenario

Northstar Services (fictional) needs a help desk administrator to perform a time-limited privileged task. Instead of standing administrative rights, the resource owner approves an eligible scoped role with a one-hour lab activation and mandatory review.

## Deliverables

- [Synthetic administrative role inventory](role-inventory.csv)
- [Privileged activation request and approval example](activation-request.md)
- [Policy and control specification](pim-policy.md)
- [Test plan](test-plan.csv) — expected outcomes and fields for observed results
- [Evidence register](evidence-register.csv) — collect redacted evidence in an authorized lab

## Implementation runbook

1. Inventory existing privileged accounts, roles, active and eligible assignments, owners and business purposes. Confirm licensing and authorization; preserve monitored emergency access.
2. Define separation between daily identity and administrative identity where appropriate. Choose the narrowest appropriate supported role and scope; avoid Global Administrator for routine tasks.
3. In a test tenant, configure supported PIM role settings for activation duration, approval, justification and applicable authentication requirements. Establish designated approvers and notification routing.
4. Assign eligible access only after documented approval. Have the authorized lab user request activation using the ticket ID and justification. Approver validates task, scope and expiry before granting the request.
5. Verify assignment, audit activity, permitted operation and denial of out-of-scope operation. After expiry or deactivation, verify privileged action is no longer permitted; consider session/token timing and application behavior.
6. Perform periodic privileged access reviews, approve or deny ongoing eligibility based on current job requirement, remediate stale assignments and retain evidence.

## Validation and acceptance

Test activation without approval (must not succeed), compliant activation, denied out-of-scope action, expiry, and reviewer denial. Verify effective access rather than relying solely on role status.

## Risk and control considerations

Privileged roles vary by scope and platform. Temporary assignment does not guarantee immediate termination of every active session. Require independent approver, ticketing and monitoring. Emergency access is separate, secured and regularly tested.

## References

- [Microsoft Entra PIM overview](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-getting-started)
- [Activate Microsoft Entra roles in PIM](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-how-to-activate-role)
- [Emergency access account guidance](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access)

[Back to the IAM portfolio](../../README.md)
