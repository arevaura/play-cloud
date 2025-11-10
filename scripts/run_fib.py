#!/usr/bin/env python3
"""
Script to calculate Fibonacci numbers using the FibonacciService.

This script is designed to be run from the GitHub Actions workflow,
but can also be run directly from the command line with FIB_N environment variable set.
"""

import os
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = str(Path(__file__).parent.parent)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from services.fib_service import FibonacciService

def main():
    """Main function to run the Fibonacci calculation."""
    try:
        # Get the input from environment variable
        fib_n_str = os.environ.get('FIB_N')
        if not fib_n_str:
            raise ValueError("FIB_N environment variable not set")
        
        # Convert to integer
        try:
            n = int(fib_n_str)
        except ValueError as e:
            raise ValueError(f"FIB_N must be an integer, got '{fib_n_str}'") from e
        
        # Validate input
        if n < 0:
            raise ValueError("FIB_N must be a non-negative integer")
        
        # Calculate and print result
        result = FibonacciService.fib_recursive(n)
        print(f"Fibonacci({n}) = {result}")
        
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
