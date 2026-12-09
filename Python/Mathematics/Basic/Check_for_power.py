# Given two positive integers x and y, determine if y is a power of x. If y is a power of x, return true. Otherwise, return false.

class Solution:
    def isPower(self, x, y):
      
        if x == 1:
            return y == 1

        power = 1

        while power < y:
            power = power * x

        if power == y:
            return True
        else:
            return False
