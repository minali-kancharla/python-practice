import unittest

from loops.transaction_summary import summarize_transactions
from dictionaries.category_frequency import count_categories
from classes_and_inheritance.dataset import Dataset, dataset

class TestTransactionSummary(unittest.TestCase):
    def test_normal_input(self):
        transactions = [10, 20, 30]
        expected_output = {
            "total": 60,
            "count": 3,
            "average": "20.00"
        }
        self.assertEqual(summarize_transactions(transactions), expected_output)
    def test_single_transaction(self):
        transactions = [5]
        expected_output = {
            "total": 5,
            "count": 1,
            "average": "5.00"
        }
        self.assertEqual(summarize_transactions(transactions), expected_output)
    def test_empty_input(self):
        transactions = []
        expected_output = "Error: All transactions must be numeric values."
        self.assertEqual(summarize_transactions(transactions), expected_output)
    def test_negative_transaction(self):
        transaction = [-5, 4, 2]
        expected_output = "Error: All transactions must be numeric values."
        self.assertEqual(summarize_transactions(transaction), expected_output)
    def test_invalid_type(self):
        transactions = [10, "20", 30]
        expected_output = "Error: All transactions must be numeric values."
        self.assertEqual(summarize_transactions(transactions), expected_output)

class TestCategoryFrequency(unittest.TestCase):
    def test_multiple_categories(self):
        categories = ["Stocks", "Bonds", "Stocks"]
        expected_output = {"stocks": 2, "bonds": 1}
        self.assertEqual(count_categories(categories), expected_output)
    def test_single_category(self):
        categories = ["Tech", "Tech", "Tech"]
        expected_output = {"tech": 3}
        self.assertEqual(count_categories(categories), expected_output)
    def test_empty_list(self):
        categories = []
        expected_output = {}
        self.assertEqual(count_categories(categories), expected_output)
    def test_case_insensitivity_and_whitepsace(self):
        categories = ["Tech", " tech "]
        expected_output = {"tech": 2}
        self.assertEqual(count_categories(categories), expected_output)
    def test_non_string_category(self):
        categories = ["tech", 123]
        expected_output = "TypeError: All categories must be strings."
        self.assertEqual(count_categories(categories), expected_output)
    def test_empty_string_category(self):
        categories = ["Tech", ""]
        expected_output = "ValueError: All categories must be strings."
        self.assertEqual(count_categories(categories), expected_output)

class TestDataset(unittest.TestCase):

    def test_calculate_mean(self):
        dataset = Dataset("Daily Returns")
        dataset.add_observation(0.02)
        dataset.add_observation(0.04)
        dataset.add_observation(0.06)
        self.assertEqual(dataset.calculate_mean(), 0.04)
        
    def test_empty_dataset(self):
        dataset = Dataset("Daily Returns")
        self.assertIsNone(dataset.calculate_mean())

    def test_single_observation(self):
        dataset = Dataset("Daily Returns")
        dataset.add_observation(0.05)
        self.assertEqual(dataset.calculate_mean(), 0.05)

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            Dataset("")

    def test_invalid_observation(self):
        dataset = Dataset("Daily Returns")
        with self.assertRaises(TypeError):
            dataset.add_observation("20")
    