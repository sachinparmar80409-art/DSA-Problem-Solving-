class Solution:
    def isPerfectSquare(self, n: int) -> bool:
        self.given_n  = n 
        return self.result()

    def result(self):
        import math 
        if math.isqrt(self.given_n) ** 2 == self.given_n:
            return True
        else:
            return False

        