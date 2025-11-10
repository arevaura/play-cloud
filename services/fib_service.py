class FibonacciService:
    @staticmethod
    def fib_recursive(n: int) -> int:
        """
        Calculate the nth Fibonacci number using recursion.
        
        Args:
            n: The position in the Fibonacci sequence
            
        Returns:
            int: The nth Fibonacci number
        """
        if n < 0:
            raise ValueError("Input must be a non-negative integer")
        if n == 0:
            return 0
        if n == 1:
            return 1
        return FibonacciService.fib_recursive(n - 1) + FibonacciService.fib_recursive(n - 2)

    @staticmethod
    def fib_iterative(n: int) -> int:
        """
        Calculate the nth Fibonacci number using iteration.
        
        Args:
            n: The position in the Fibonacci sequence
            
        Returns:
            int: The nth Fibonacci number
        """
        if n < 0:
            raise ValueError("Input must be a non-negative integer")
        if n == 0 or n == 1:
            return n
        prev2 = 0
        prev1 = 1
        for _ in range(2, n + 1):
            next_val = prev1 + prev2
            prev2 = prev1
            prev1 = next_val
        return prev1
