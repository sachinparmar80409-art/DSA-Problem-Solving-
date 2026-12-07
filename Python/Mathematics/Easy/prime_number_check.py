# First Approach:
# I initially tried solving this problem by iterating through
# all numbers from 1 to n and counting the total number of divisors.
# If a number had exactly two divisors, I considered it prime.
#
# However, this approach resulted in a Time Limit Exceeded (TLE)
# error on GFG because it required checking every number up to n.


# First Approach Code:

class Solution:
    def isPrime(self, n):
        divisors = 0

        for i in range(1, n + 1):
            if n % i == 0:
                divisors += 1

        return divisors == 2


# Optimized Approach:
# After discussing the problem with ChatGPT, I learned about
# the square root property of factors.
#
# If a number has a factor greater than its square root,
# its corresponding factor must be smaller than its square root.
# Therefore, we only need to check divisors up to sqrt(n).
#
# This reduces the time complexity from O(n) to O(sqrt(n)).
#
# I also learned that we can return False immediately when
# a divisor is found instead of checking the remaining numbers.
#
# This helped me understand how to optimize a brute-force approach
# rather than just writing code that works.


# Optimized Code:

class Solution:
    def isPrime(self, n):
        if n <= 1:
            return False

        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False

        return True


# Time Complexity: O(sqrt(n))
# Space Complexity: O(1)
