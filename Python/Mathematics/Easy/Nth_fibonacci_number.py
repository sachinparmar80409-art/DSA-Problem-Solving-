
# Fibonacci Number

# Approach 1: Recursion (Initial Attempt)
# I first tried solving this problem on my own by applying
# the Fibonacci formula: F(n) = F(n-1) + F(n-2).
# However, this approach resulted in TLE because the same
# Fibonacci numbers were calculated repeatedly.

class Solution:
    def nthFibonacci(self, n: int) -> int:
        if n <= 1:
            return n

        return self.nthFibonacci(n - 1) + self.nthFibonacci(n - 2)


# Approach 2: Iteration (Optimized Approach)
# After getting TLE in my first approach, I discussed the
# problem with GPT and learned a more efficient approach.
# Instead of calculating previous Fibonacci numbers repeatedly,
# I maintained two variables and updated them in each iteration.
# This avoids repeated calculations and improves efficiency.

class Solution:
    def nthFibonacci(self, n: int) -> int:
        if n <= 1:
            return n

        a, b = 0, 1

        for i in range(2, n + 1):
            a, b = b, a + b

        return b
