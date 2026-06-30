import unittest
import logging
from src.analytics.ratios import (
    calculate_net_profit_margin, 
    calculate_roe, 
    calculate_operating_profit_margin, 
    calculate_roce, 
    calculate_roa
)

# Suppress logging during tests to keep output clean
logging.disable(logging.CRITICAL)

class TestRatios(unittest.TestCase):

    # 1. Net Profit Margin - Normal
    def test_npm_normal(self):
        self.assertEqual(calculate_net_profit_margin(50, 200), 25.0)

    # 2. Net Profit Margin - Zero Denominator
    def test_npm_zero_sales(self):
        self.assertIsNone(calculate_net_profit_margin(50, 0))

    # 3. ROE - Normal
    def test_roe_normal(self):
        self.assertEqual(calculate_roe(50, 400, 100), 10.0)

    # 4. ROE - Negative Equity/Reserves
    def test_roe_negative_equity(self):
        self.assertIsNone(calculate_roe(50, -500, 50))

    # 5. ROCE - Normal
    def test_roce_normal(self):
        self.assertEqual(calculate_roce(60, 300, 100, 200, 'Tech'), 10.0)

    # 6. ROA - Normal
    def test_roa_normal(self):
        self.assertEqual(calculate_roa(50, 500), 10.0)

    # 7. OPM - Normal
    def test_opm_normal(self):
        self.assertEqual(calculate_operating_profit_margin(20, 100, 20.0), 20.0)

    # 8. OPM - Cross-check mismatch
    def test_opm_mismatch(self):
        # This checks if the logic returns the correct computed value 
        # even when there is a mismatch
        self.assertEqual(calculate_operating_profit_margin(20, 100, 25.0), 20.0)

if __name__ == '__main__':
    unittest.main()