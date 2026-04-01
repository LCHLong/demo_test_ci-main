import unittest
from unittest.mock import patch
from main import calculate_sum_and_average, get_numbers_from_user

class TestCalculateFunctions(unittest.TestCase):

    def test_valid_numbers(self):
        self.assertEqual(calculate_sum_and_average([1, 2, 3]), (6, 2.0))

    def test_single_number(self):
        self.assertEqual(calculate_sum_and_average([5]), (5, 5.0))

    def test_large_numbers(self):
        self.assertEqual(calculate_sum_and_average([1000000, 2000000]), (3000000, 1500000.0))

    def test_empty_list(self):
        with self.assertRaises(ValueError) as context:
            calculate_sum_and_average([])
        self.assertEqual(str(context.exception), "Dãy số không được rỗng nha.")

    def test_negative_numbers(self):
        with self.assertRaises(ValueError) as context:
            calculate_sum_and_average([1, -2, 3])
        self.assertEqual(str(context.exception), "Tất cả các số phải là số nguyên dương.")

    def test_zero_numbers(self):
        with self.assertRaises(ValueError) as context:
            calculate_sum_and_average([1, 0, 3])
        self.assertEqual(str(context.exception), "Tất cả các số phải là số nguyên dương.")

    def test_float_input(self):
        with self.assertRaises(ValueError) as context:
            calculate_sum_and_average([1, 2.5, 3])
        self.assertEqual(str(context.exception), "Tất cả các phần tử trong dãy số phải là số nguyên.")

    def test_non_numeric_input(self):
        with self.assertRaises(ValueError):
            calculate_sum_and_average(["a", "b", "c"])

class TestGetNumbersFromUser(unittest.TestCase):

    @patch('builtins.input', side_effect=['1 2 3'])
    def test_valid_input(self, mock_input):
        self.assertEqual(get_numbers_from_user(), [1, 2, 3])

    @patch('builtins.input', side_effect=[''])
    def test_empty_input(self, mock_input):
        self.assertEqual(get_numbers_from_user(), [])

    @patch('builtins.input', side_effect=['   1      2   3   '])
    def test_extra_spaces_input(self, mock_input):
        self.assertEqual(get_numbers_from_user(), [1, 2, 3])

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['a b c', '4 5'])
    def test_invalid_then_valid_input(self, mock_input, mock_print):
        self.assertEqual(get_numbers_from_user(), [4, 5])
        mock_print.assert_called_with("Lỗi: invalid literal for int() with base 10: 'a'. Vui lòng nhập lại.")

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['-1 2', '4 5'])
    def test_negative_then_valid_input(self, mock_input, mock_print):
        self.assertEqual(get_numbers_from_user(), [4, 5])
        mock_print.assert_called_with("Lỗi: Tất cả các số phải là số nguyên dương.. Vui lòng nhập lại.")

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['0 1', '4 5'])
    def test_zero_then_valid_input(self, mock_input, mock_print):
        self.assertEqual(get_numbers_from_user(), [4, 5])
        mock_print.assert_called_with("Lỗi: Tất cả các số phải là số nguyên dương.. Vui lòng nhập lại.")

    @patch('builtins.print')
    @patch('builtins.input', side_effect=['a b c', '-1', '0 1', '4 5'])
    def test_multiple_failures_then_valid(self, mock_input, mock_print):
        self.assertEqual(get_numbers_from_user(), [4, 5])
        self.assertEqual(mock_print.call_count, 3)

if __name__ == '__main__':
    unittest.main()
