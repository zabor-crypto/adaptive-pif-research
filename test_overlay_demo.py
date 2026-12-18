import unittest

from overlay_demo import Book, Mandate, rebalance, scenario_expected_shortfall


class OverlayDemoTest(unittest.TestCase):
    mandate = Mandate(max_short=4, no_trade_band=1, contract_multiplier=10,
                      margin_bps=1_200, fee_per_contract=125)

    def test_fill_reserves_margin_and_charges_a_separate_fee(self):
        before = Book(200_000, 50, 0)
        after, margin = rebalance(before, self.mandate, 3, 1, 2, 2_000)
        self.assertEqual(after, Book(199_625, 50, -3))
        self.assertEqual(margin, 7_200)
        self.assertEqual(scenario_expected_shortfall(after, self.mandate,
                                                     [(-350, -250), (-250, -200), (120, 100)], 2), 8_250)

    def test_no_trade_band_preserves_cash_and_position(self):
        current = Book(200_000, 50, -3)
        after, _ = rebalance(current, self.mandate, 4, 1, 2, 2_000)
        self.assertEqual(after, current)

    def test_rejects_bad_execution_time_funding_and_cap(self):
        current = Book(200_000, 50, 0)
        with self.assertRaisesRegex(ValueError, "follow"):
            rebalance(current, self.mandate, 3, 1, 1, 2_000)
        with self.assertRaisesRegex(ValueError, "insufficient cash"):
            rebalance(Book(1_000, 50, 0), self.mandate, 3, 1, 2, 2_000)
        with self.assertRaisesRegex(ValueError, "outside"):
            rebalance(current, self.mandate, 5, 1, 2, 2_000)
