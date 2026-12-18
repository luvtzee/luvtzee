"""Read-only RBAC comparison using fictional CSV data. Python 3.10+."""
import csv
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent

def read_csv(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))

def analyze(matrix, identities, rules):
    baseline = defaultdict(set)
    actual = defaultdict(set)
    roles = {}
    for row in matrix:
        baseline[row["role"]].add(row["entitlement"])
    for row in identities:
        uid, role = row["identity"], row["role"]
        if uid in roles and roles[uid] != role:
            raise ValueError(f"Inconsistent role for {uid}")
        roles[uid] = role
        if row["entitlement"]:
            actual[uid].add(row["entitlement"])
    findings = []
    for uid in sorted(roles):
        role = roles[uid]
        if role not in baseline:
            findings.append((uid, "UNKNOWN_ROLE", role))
            continue
        for permission in sorted(actual[uid] - baseline[role]):
            findings.append((uid, "EXCESS", permission))
        for permission in sorted(baseline[role] - actual[uid]):
            findings.append((uid, "MISSING", permission))
        for rule in rules:
            if {rule["left"], rule["right"]} <= actual[uid]:
                findings.append((uid, "SOD_CONFLICT", rule["rule_id"]))
    return findings

def main():
    findings = analyze(*(read_csv(BASE / file) for file in (
        "role-matrix.csv", "identities.csv", "sod-rules.csv")))
    print("identity | finding | entitlement_or_rule")
    for row in findings:
        print(" | ".join(row))
    print(f"Total findings: {len(findings)}")

if __name__ == "__main__":
    main()
