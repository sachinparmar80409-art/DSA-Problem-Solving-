
# Problem: Check whether a number is a Perfect Number.


# Approach 1:
# First, I tried solving this problem with my own logic.
# I created a method to find all the factors and stored
# them in a list. Then I calculated their sum.
#
# The logic worked, but I got TLE on GFG because I was
# checking every number from 1 to n-1.


class Solution:

    def isPerfect(self, n):
        self.given_n = n
        self.factors_()
        return self.sum_factors()

    def factors_(self):
        self.python_list = []

        for i in range(1, self.given_n):
            if self.given_n % i == 0:
                self.python_list.append(i)
            else:
                pass

    def sum_factors(self):
        self.sum_of_factors = 0

        for i in self.python_list:
            self.sum_of_factors = self.sum_of_factors + i

        if self.sum_of_factors == self.given_n:
            return True
        else:
            return False


# ---------------------------------------------------------
# Approach 2: Optimized Approach
#
# After getting TLE, I discussed the problem with ChatGPT
# and learned about using factor pairs.
#
# Instead of checking all numbers up to n-1, we can check
# only up to the square root of n.
# Whenever we find a factor, we also get its corresponding
# factor using n // i.
#
# This reduces the time complexity from O(n) to O(sqrt(n)).
# We also don't need a list to store the factors.


class Solution:

    def isPerfect(self, n):
        self.given_n = n
        self.sum_factors()

        if self.sum_of_factors == self.given_n:
            return True
        else:
            return False

    def sum_factors(self):
        self.sum_of_factors = 0

        for i in range(1, int(self.given_n ** 0.5) + 1):

            if self.given_n % i == 0:

                self.sum_of_factors = self.sum_of_factors + i

                if i != self.given_n // i:
                    self.sum_of_factors = (
                        self.sum_of_factors + self.given_n // i
                    )

        # Removing the number itself from the sum.
        self.sum_of_factors = self.sum_of_factors - self.given_n

        if self.sum_of_factors == self.given_n:
            return True
        else:
            return False
