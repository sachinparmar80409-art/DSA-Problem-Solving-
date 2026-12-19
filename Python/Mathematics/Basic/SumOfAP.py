class Solution:
    def sumOfAP(self, n, a, d):
        # Calculate the sum of AP using the formula
        total = (n * (2 * a + (n - 1) * d)) // 2

        return total
