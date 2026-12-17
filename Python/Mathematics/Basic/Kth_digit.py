# Given two numbers a and b, find kth digit from right of ab.


class Solution:
    def kthDigit(self, a, b, k):
        number = a ** b
        digits = str(number)

        return int(digits[-k])
