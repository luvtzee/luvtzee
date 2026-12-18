# User access review & certification

> **Portfolio case study — fictional enterprise.** Design and sample artifacts are published; live configuration, screenshots and production outcomes are not claimed.

**Objective:** perform a structured access recertification using owner decisions, evidence and remediation tracking. The supplied campaign and metrics are simulated, not a real completed corporate review.

## Business scenario

Northstar Services (fictional) performs a quarterly review of Finance and SOC entitlements. The inventory contains six assignments; examples include transfer-related stale access, a privileged assignment pending validation and an explicitly approved exception.

## Deliverables

- [Simulated access certification decisions](certification-register.csv)
- [Remediation and escalation queue](remediation-tracker.csv)
- [Campaign metrics and control summary](campaign-summary.md)
- [Test plan](test-plan.csv) — expected outcomes and fields for observed results
- [Evidence register](evidence-register.csv) — collect redacted evidence in an authorized lab

## Implementation runbook

1. Define the campaign scope, snapshot time, entitlement owners, reviewers, due date and decision policy. Include direct and inherited access, app accounts and exceptions.
2. Reconcile the access export to HR status and role baseline. Send each reviewer the minimum data needed to certify their scope.
3. Require owners to approve, remove, or escalate uncertain access; document business rationale. Never treat a missing reviewer response as approval.
4. Assign remediation tickets for removal decisions, record target deadlines, and verify access is actually revoked. Escalate conflicts or overdue reviews. Require a risk owner, justification and expiry for exceptions.
5. Generate a campaign summary, reconcile all decisions and unresolved tickets, and obtain appropriate sign-off. Retain redacted evidence and review the next cycle.

## Validation and acceptance

All six synthetic review rows must be accounted for. Based on the supplied fixture: four final decisions (three retain, one remove), two pending, yielding 66.7% decision completion; one approved retain is time-limited. Removal is planned, not confirmed executed.

## Risk and control considerations

Prioritize privileged, terminated and stale access. The reviewer must be authorized and independent where required. Distinguish certification completion from remediation completion and ensure expired exceptions are re-evaluated.

## References

- [Microsoft Entra governance deployment guide](https://learn.microsoft.com/entra/architecture/governance-deployment-intro)
- [Microsoft PIM access reviews](https://learn.microsoft.com/entra/id-governance/privileged-identity-management/pim-perform-roles-and-resource-roles-review)

[Back to the IAM portfolio](../../README.md)
