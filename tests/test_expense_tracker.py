import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src import expense_manager, budget_manager


class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.data_dir = Path(self.temp.name)
        self.expense_file = self.data_dir / "expenses.json"
        self.budget_file = self.data_dir / "budgets.json"
        self.patcher = patch("src.storage.DATA_DIR", self.data_dir)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)
        self.expense_file.write_text("[]", encoding="utf-8")
        self.budget_file.write_text(json.dumps({
            "categories": ["Food", "Travel"],
            "budgets": {}
        }), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_add_and_list_expense(self):
        item = expense_manager.add_expense("2026-12-31", "food", 120, "Lunch")
        self.assertEqual(item["id"], "1")
        self.assertEqual(expense_manager.list_expenses()[0]["amount"], 120.0)

    def test_reject_invalid_date(self):
        with self.assertRaises(ValueError):
            expense_manager.add_expense("31-12-2026", "Food", 100)

    def test_filter_by_month(self):
        expense_manager.add_expense("2026-12-01", "Food", 50)
        expense_manager.add_expense("2026-11-01", "Travel", 80)
        self.assertEqual(len(expense_manager.expenses_for_month("2026-12")), 1)

    def test_delete_expense(self):
        item = expense_manager.add_expense("2026-12-31", "Food", 50)
        self.assertTrue(expense_manager.delete_expense(item["id"]))
        self.assertEqual(expense_manager.list_expenses(), [])

    def test_budget_report(self):
        expense_manager.add_expense("2026-12-02", "Food", 60)
        budget_manager.set_budget("Food", "2026-12", 100)
        food = budget_manager.budget_report("2026-12")[0]
        self.assertEqual(food["spent"], 60.0)
        self.assertEqual(food["remaining"], 40.0)


if __name__ == "__main__":
    unittest.main()
