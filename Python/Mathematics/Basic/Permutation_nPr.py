# Problem: Calculate nPr (Permutation).
# Used the permutation formula: nPr = n! / (n-r)!
# Implemented the solution independently without external help.


class Solution:
    def nPr(self, n: int, r: int) -> int:
        self.n = n 
        self.r = r 
        self.factorial_of_n()
        self.factorial_ofNR()
        return self.final_result()
    def factorial_of_n(self): 
        self.factorial_of_N = 1
        for i in range(1,self.n+1): 
            self.factorial_of_N = self.factorial_of_N * i 
    def factorial_ofNR(self): 
        self.factorial_denominator = 1 
        factorial_value = self.n - self.r
        for j in range(1,factorial_value+1): 
            self.factorial_denominator = self.factorial_denominator* j 
    def final_result(self): 
        result = (self.factorial_of_N)//(self.factorial_denominator)

        return result                 


