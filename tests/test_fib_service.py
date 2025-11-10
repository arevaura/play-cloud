import sys
import os
import unittest

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.fib_service import FibonacciService

class TestFibonacciService(unittest.TestCase):
    """Test cases for the FibonacciService class."""

    def test_fib_recursive_base_cases(self):
        """Test the base cases for the recursive Fibonacci implementation."""
        self.assertEqual(FibonacciService.fib_recursive(0), 0)
        self.assertEqual(FibonacciService.fib_recursive(1), 1)

    def test_fib_recursive_positive_numbers(self):
        """Test the recursive Fibonacci implementation with positive numbers."""
        self.assertEqual(FibonacciService.fib_recursive(2), 1)
        self.assertEqual(FibonacciService.fib_recursive(5), 5)
        self.assertEqual(FibonacciService.fib_recursive(10), 55)

    def test_fib_recursive_negative_input(self):
        """Test that recursive Fibonacci raises ValueError for negative input."""
        with self.assertRaises(ValueError):
            FibonacciService.fib_recursive(-1)

    def test_fib_iterative_base_cases(self):
        """Test the base cases for the iterative Fibonacci implementation."""
        self.assertEqual(FibonacciService.fib_iterative(0), 0)
        self.assertEqual(FibonacciService.fib_iterative(1), 1)

    def test_fib_iterative_positive_numbers(self):
        """Test the iterative Fibonacci implementation with positive numbers."""
        self.assertEqual(FibonacciService.fib_iterative(2), 1)
        self.assertEqual(FibonacciService.fib_iterative(5), 5)
        self.assertEqual(FibonacciService.fib_iterative(10), 55)
        # Test a larger number to ensure the iterative method can handle it
        self.assertEqual(FibonacciService.fib_iterative(20), 6765)

    def test_fib_iterative_negative_input(self):
        """Test that iterative Fibonacci raises ValueError for negative input."""
        with self.assertRaises(ValueError):
            FibonacciService.fib_iterative(-1)

    def test_both_implementations_agree(self):
        """Test that both implementations return the same results."""
        test_cases = [
            (0, 0),
            (1, 1),
            (2, 1),
            (5, 5),
            (10, 55),
            (15, 610)
        ]
        for n, expected in test_cases:
            with self.subTest(n=n, expected=expected):
                self.assertEqual(FibonacciService.fib_recursive(n), expected)
                self.assertEqual(FibonacciService.fib_iterative(n), expected)

if __name__ == '__main__':
    unittest.main()
