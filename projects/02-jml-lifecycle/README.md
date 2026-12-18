# Joiner · Mover · Leaver lifecycle management

> **Portfolio case study — fictional enterprise.** Design and sample artifacts are published; live configuration, screenshots and production outcomes are not claimed.

**Objective:** design event-driven identity lifecycle controls that prevent stale and excessive access. This case study uses a fictional HR event register and simulated before/after entitlements.

## Business scenario

At fictional Northstar Services, Jordan joins SOC, Avery transfers from accounts payable to financial reporting, and Casey leaves the company. Each activity must align with an effective date and an authorized change record.

## Deliverables

- [Synthetic HR event feed](hr-events.csv)
- [Expected state-transition record](entitlement-delta.csv)
- [Lifecycle control workflow](workflow.md)
- [Test plan](test-plan.csv) — expected outcomes and fields for observed results
- [Evidence register](evidence-register.csv) — blank collection template for an authorized lab

## Implementation runbook

1. Joiner: reconcile HR record, obtain manager/owner authorization, create identity, assign roles and validate least privilege before closure.
2. Mover: compare old and new job roles; schedule removal and addition using approved effective date. Remove incompatible payment-authority access before granting conflicting access; review group inheritance and app-specific assignments.
3. Leaver: at authorized termination time, block sign-in and revoke sessions where supported; remove group, app and privileged assignments; disable downstream accounts; transfer ownership and preserve records per retention/legal-hold policy. Confirm tokens and application sessions separately; revocation may not be immediate.
4. Record timestamps and access differences. Reconcile HR events against identity and app inventories; escalate overdue or failed actions.
5. Verify no stale permissions; obtain business-owner sign-off before closure. Preserve all evidence without credentials or personal data.

## Validation and acceptance

For each event, compare actual post-change entitlements to the target state and document unexplained differences. No leaver may retain active interactive access. No mover may retain incompatible rights. Test unapproved or late events as exceptions.

## Risk and control considerations

Fictional targets: urgent offboarding by effective time, standard movers within one business day, joiners by start date. These are example internal service targets, not universal requirements. Restrict direct grants and define exception expiry. A rehire requires new approvals; do not restore historic access wholesale.

## References

- [Microsoft Entra governance deployment guide](https://learn.microsoft.com/entra/architecture/governance-deployment-intro)
- [Microsoft Entra group management](https://learn.microsoft.com/en-us/entra/fundamentals/how-to-manage-groups)

[Back to the IAM portfolio](../../README.md)
