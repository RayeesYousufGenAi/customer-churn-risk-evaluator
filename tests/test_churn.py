import unittest

from churn_eval.scorer import score_account_risk


class TestChurnRisk(unittest.TestCase):
    def test_high_and_low_risk_accounts(self):
        high = score_account_risk(sla_breaches_30d=2, open_p1_tickets=1, weekly_active_pct=20.0)
        self.assertEqual(high["risk_tier"], "HIGH")

        low = score_account_risk(sla_breaches_30d=0, open_p1_tickets=0, weekly_active_pct=85.0)
        self.assertEqual(low["risk_tier"], "LOW")


if __name__ == "__main__":
    unittest.main()
