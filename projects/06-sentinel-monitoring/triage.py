"""Offline fixed-window sign-in analysis. No external access."""
import csv
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent

def read_events(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))

def parse_utc(value):
    timestamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if timestamp.tzinfo is None:
        raise ValueError("Timestamp must include UTC offset")
    return timestamp.astimezone(timezone.utc)

def detect(events, threshold=5):
    buckets = defaultdict(list)
    for event in events:
        ts = parse_utc(event["TimeGenerated"])
        window = ts.replace(minute=(ts.minute // 15) * 15, second=0, microsecond=0)
        key = (event["UserPrincipalName"], event["IPAddress"], window)
        buckets[key].append((ts, event["ResultType"]))
    findings = []
    for key, values in sorted(buckets.items()):
        failures = [ts for ts, result in values if result != "0"]
        if len(failures) < threshold:
            continue
        last_failure = max(failures)
        successes = [ts for ts, result in values if result == "0" and ts > last_failure]
        findings.append((*key, len(failures), min(successes) if successes else None))
    return findings

if __name__ == "__main__":
    for uid, ip, window, failures, later_success in detect(read_events(BASE / "sample-signins.csv")):
        print(f"{uid} | {ip} | {window.isoformat()} | failures={failures} | later_success={later_success is not None}")
