# problem statement  : Given a number n in the form of string, check if the number is divisible by 5.

class Solution:
    def divisibleBy5(self, n):
        self.given_n = n 
        return self.result()
    def result(self):
        self.last_digit = int(self.given_n[-1])

        if self.last_digit == 0 or self.last_digit == 5:
            return True
        else:
            return False 


