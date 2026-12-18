import unittest
from audit_rbac import analyze, read_csv, BASE

class RBACTests(unittest.TestCase):
    def test_fixture(self):
        rows = analyze(*(read_csv(BASE / file) for file in (
            "role-matrix.csv", "identities.csv", "sod-rules.csv")))
        self.assertEqual(set(rows), {
            ("NS-1001", "MISSING", "SOC-Reader"),
            ("NS-1002", "EXCESS", "Payment-Approve"),
            ("NS-1004", "EXCESS", "Payment-Approve"),
            ("NS-1004", "SOD_CONFLICT", "SOD-01"),
            ("NS-1005", "EXCESS", "Global-Administrator"),
        })
    def test_empty_entitlement(self):
        rows = analyze([{"role":"R","entitlement":"X"}],
                       [{"identity":"U","role":"R","entitlement":""}], [])
        self.assertEqual(rows, [("U","MISSING","X")])
    def test_unknown_role(self):
        self.assertEqual(analyze([], [
            {"identity":"U","role":"Unknown","entitlement":"X"}], []),
            [("U","UNKNOWN_ROLE","Unknown")])
    def test_inconsistent_role(self):
        with self.assertRaises(ValueError):
            analyze([], [{"identity":"U","role":"A","entitlement":"X"},
                         {"identity":"U","role":"B","entitlement":"X"}], [])

if __name__ == "__main__":
    unittest.main()
