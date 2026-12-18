# Offline verification

Executed in Python in a temporary local workspace using the published fictional fixtures on December 17, 2026 (Chicago date).

**Result:** 3 of 3 unit tests passed.

```text
avery.reed@example.invalid | 198.51.100.20 | 2026-03-06T10:00:00+00:00 | failures=5 | later_success=False
jordan.riley@example.invalid | 192.0.2.10 | 2026-03-06T10:00:00+00:00 | failures=5 | later_success=True
```

Tests covered fixture results, fixed-bin boundary behavior and strict ordering for equal timestamps. Microsoft Sentinel KQL has not been executed in a live workspace. No sign-ins or external services were accessed.
