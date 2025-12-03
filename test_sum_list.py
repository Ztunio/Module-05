import unittest
from sum_list import sum_list

class TestSumList(unittest.TestCase):
    def test_sum_of_integers(self):
        data = [1, 2, 3, 4]
        result = sum_list(data)
        self.assertEqual(result, 10)

    def test_sum_of_negative_numbers(self):
        data = [-1, -2, -3]
        result = sum_list(data)
        self.assertEqual(result, -6)

    def test_empty_list(self):
        data = []
        result = sum_list(data)
        self.assertEqual(result, 0)

    def test_incorrect_expected_value(self):
        #Intentionally created a failure to test.
        data = [1, 2, 3]
        result = sum_list(data)
        self.assertEqual(result, 7)
