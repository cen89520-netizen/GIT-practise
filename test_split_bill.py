import unittest

from split_bill import EXPENSES, MEMBERS, balances, make_report, settle, split_shares


class SplitBillTests(unittest.TestCase):
    def test_shares(self):
        self.assertEqual(split_shares(MEMBERS, EXPENSES), {"小安": 1900, "小柏": 1900, "小晴": 1900})

    def test_remainder_is_not_lost(self):
        shares = split_shares(["A", "B", "C"], [{"payer": "A", "item": "茶", "amount": 100}])
        self.assertEqual(shares, {"A": 34, "B": 33, "C": 33})

    def test_balances_sum_to_zero(self):
        self.assertEqual(sum(balances(MEMBERS, EXPENSES).values()), 0)

    def test_settle(self):
        self.assertEqual(settle(MEMBERS, EXPENSES), [("小晴", "小安", 1050), ("小柏", "小安", 650)])

    def test_unknown_payer(self):
        with self.assertRaises(ValueError):
            settle(MEMBERS, [{"payer": "路人", "item": "飲料", "amount": 50}])

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            make_report(MEMBERS, [{"payer": "小安", "item": "飲料", "amount": -50}])

    def test_no_expenses(self):
        self.assertIn("不用轉帳", make_report(MEMBERS, []))


if __name__ == "__main__":
    unittest.main()
