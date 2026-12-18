# Offline verification

Executed in Python in a temporary local workspace using the published fictional fixtures on December 17, 2026 (Chicago date).

**Result:** 4 of 4 unit tests passed.

```text
identity | finding | entitlement_or_rule
NS-1001 | MISSING | SOC-Reader
NS-1002 | EXCESS | Payment-Approve
NS-1004 | EXCESS | Payment-Approve
NS-1004 | SOD_CONFLICT | SOD-01
NS-1005 | EXCESS | Global-Administrator
Total findings: 5
```

Tests covered the fixture, empty entitlement, unknown role and inconsistent role handling. This is evidence of offline script behavior only. No live identity system was queried or modified.
