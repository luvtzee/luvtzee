import unittest
from triage import BASE, detect, read_events

class DetectionTests(unittest.TestCase):
    def test_fixture(self):
        findings = {uid: (count, later is not None)
                    for uid, _, _, count, later in detect(read_events(BASE / "sample-signins.csv"))}
        self.assertEqual(findings, {
            "avery.reed@example.invalid": (5, False),
            "jordan.riley@example.invalid": (5, True),
        })
    def test_split_across_windows(self):
        events = [{"TimeGenerated": f"2026-03-06T10:{minute}:00Z",
                   "UserPrincipalName": "lab@example.invalid",
                   "IPAddress": "192.0.2.1", "ResultType": "50126"}
                  for minute in ("13", "14", "15", "16", "17")]
        self.assertEqual(detect(events), [])
    def test_equal_timestamp_not_later(self):
        event = {"TimeGenerated": "2026-03-06T10:01:00Z",
                 "UserPrincipalName": "lab@example.invalid",
                 "IPAddress": "192.0.2.1", "ResultType": "50126"}
        rows = [event] * 5 + [{**event, "ResultType": "0"}]
        self.assertIsNone(detect(rows)[0][-1])

if __name__ == "__main__":
    unittest.main()
