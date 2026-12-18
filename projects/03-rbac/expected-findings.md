# Expected findings (synthetic)

| Identity | Finding | Proposed decision |
|---|---|---|
| NS-1001 | Missing SOC-Reader | Verify approved request; assign via group |
| NS-1002 | Stale Payment-Approve | Approve removal and confirm financial reporting remains accessible |
| NS-1004 | Excess Payment-Approve and SoD-01 conflict | Prioritize owner review; remove unauthorized approval right |
| NS-1005 | Excess Global-Administrator | Prioritize privileged-role review and remove unauthorized role via authorized administrator |

Run `python3 -m unittest -v` from this directory. Compare the actual output to the expected five findings. Record execution results in evidence register; actual business decisions remain illustrative.
