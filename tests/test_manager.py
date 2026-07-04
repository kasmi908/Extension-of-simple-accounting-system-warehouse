import unittest

from accounting_system import Manager


class ManagerTests(unittest.TestCase):
    def setUp(self):
        self.manager = Manager(initial_balance=1000)

        @self.manager.assign("sale")
        def sale(self, amount):
            self.balance += amount
            self.history.append(("sale", amount))
            return self.balance

        @self.manager.assign("purchase")
        def purchase(self, amount):
            self.balance -= amount
            self.history.append(("purchase", amount))
            return self.balance

        @self.manager.assign("balance")
        def balance(self):
            return self.balance

    def test_sale_and_purchase_update_balance(self):
        self.assertEqual(self.manager.execute("sale", 200), 1200)
        self.assertEqual(self.manager.execute("purchase", 150), 1050)

    def test_balance_reports_current_balance(self):
        self.assertEqual(self.manager.execute("balance"), 1000)

    def test_assign_registers_operations(self):
        self.assertIn("sale", self.manager.operations)
        self.assertIn("purchase", self.manager.operations)
        self.assertIn("balance", self.manager.operations)


if __name__ == "__main__":
    unittest.main()
