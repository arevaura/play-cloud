class Fibonacci:
  def fib_recursive(self, n: int) -> int:
    if n == 0:
      return 0
    if n == 1:
      return 1
    return self.fib_recursive(n - 1) + self.fib_recursive(n - 2)

  def fib_iterative(self, n: int) -> int:
    if n == 0 or n == 1:
      return n
    prev2 = 0
    prev1 = 1
    for i in range(2, n + 1):
      next = prev1 + prev2
      prev2 = prev1
      prev1 = next
    return prev1
