# Role-based access control & least privilege

> **Portfolio case study — fictional enterprise.** Design and sample artifacts are published; live configuration, screenshots and production outcomes are not claimed.

**Objective:** detect over-entitlement, missing baseline rights, and separation-of-duties conflicts using an offline Python audit. Includes a synthetic role-to-entitlement matrix, identity export and expected findings.

## Business scenario

The fictional Finance and SOC departments use role-based permissions. An AP analyst has both invoice creation and payment approval (a conflict); a moved employee has a stale payment approval. An SOC analyst lacks an approved read entitlement.

## Deliverables

- [Role entitlement baseline](role-matrix.csv)
- [Synthetic effective entitlement export](identities.csv)
- [Incompatible entitlement pairs](sod-rules.csv)
- [Offline Python analysis script](audit_rbac.py)
- [Runnable standard-library unit tests](test_audit_rbac.py)
- [Expected findings and remediation decisions](expected-findings.md)
- [Verified offline test results](verification.md)
- [Test plan](test-plan.csv) — expected outcomes and fields for observed results
- [Evidence register](evidence-register.csv) — blank collection template for an authorized lab

## Implementation runbook

1. Have resource owners map each role to required permissions and identify incompatible permission combinations.
2. Export effective entitlements from a test environment (including direct, nested group, app and role-based assignments), normalize to the CSV schema, and keep identifiers synthetic for this public portfolio.
3. Run the offline analyzer from this folder: `python3 audit_rbac.py`. It prints exact deviations; it does not change any external identity system.
4. Review findings with managers/resource owners. Remove unauthorized entitlements only after approved remediation; add missing access only when approved. Re-export and compare.
5. Retain mapping version, export UTC time, reviewer decisions and evidence. Implement approved temporary exceptions separately with an expiry and owner.

## Validation and acceptance

The fixture is designed to produce three excess grants, one missing entitlement and one SoD conflict. A passing script test is not equivalent to live access validation. Review any unexpected results and the accuracy of the inventory.

## Risk and control considerations

An effective entitlement inventory may be incomplete or delayed; verify direct grants, inherited roles and app-native permissions. Treat the output as an analytical flag, not an automatic access-removal decision.

## References

- [Microsoft Entra governance deployment guide](https://learn.microsoft.com/entra/architecture/governance-deployment-intro)
- [Microsoft Entra group management](https://learn.microsoft.com/en-us/entra/fundamentals/how-to-manage-groups)

[Back to the IAM portfolio](../../README.md)
