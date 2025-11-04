import sys
import os
import unittest

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app

class TestFibonacciAPI(unittest.TestCase):
    """Test cases for the Fibonacci API endpoints."""

    def setUp(self):
        """Set up test client before each test."""
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_api_root(self):
        """Test the root endpoint returns the expected response."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn('message', data)
        self.assertIn('endpoints', data)
        self.assertIn('recursive', data['endpoints'])
        self.assertIn('iterative', data['endpoints'])

    def test_fib_recursive_endpoint(self):
        """Test the recursive Fibonacci endpoint."""
        # Test valid input
        response = self.client.get('/api/fib/recursive/5')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['position'], 5)
        self.assertEqual(data['value'], 5)
        self.assertEqual(data['method'], 'recursive')

        # Test invalid input (negative number)
        # Note: The route only accepts positive integers, so -1 will result in a 404
        response = self.client.get('/api/fib/recursive/-1')
        self.assertEqual(response.status_code, 404)
        # For 404 errors, Flask returns HTML by default, not JSON
        # So we'll just verify the status code

    def test_fib_iterative_endpoint(self):
        """Test the iterative Fibonacci endpoint."""
        # Test valid input
        response = self.client.get('/api/fib/iterative/6')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['position'], 6)
        self.assertEqual(data['value'], 8)
        self.assertEqual(data['method'], 'iterative')

        # Test invalid input
        response = self.client.get('/api/fib/iterative/not_a_number')
        self.assertEqual(response.status_code, 404)  # Flask returns 404 for invalid URL patterns

    def test_both_endpoints_consistent(self):
        """Test that both endpoints return consistent results for the same input."""
        test_cases = [
            (0, 0),
            (1, 1),
            (2, 1),
            (5, 5),
            (10, 55)
        ]
        
        for n, expected_value in test_cases:
            with self.subTest(n=n, expected_value=expected_value):
                # Test recursive endpoint
                rec_response = self.client.get(f'/api/fib/recursive/{n}')
                rec_data = rec_response.get_json()
                
                # Test iterative endpoint
                it_response = self.client.get(f'/api/fib/iterative/{n}')
                it_data = it_response.get_json()
                
                # Both endpoints should return the same value for the same input
                self.assertEqual(rec_data['value'], expected_value)
                self.assertEqual(it_data['value'], expected_value)
                self.assertEqual(rec_data['value'], it_data['value'])

if __name__ == '__main__':
    unittest.main()
