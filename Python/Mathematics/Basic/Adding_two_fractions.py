class Solution:
    def addFraction(self, num1: int, den1: int, num2: int, den2: int) -> list[int]:
        self.numerator1 = num1 
        self.denominator1 = den1
        self.denominator2 = den2
        self.numerator2 = num2
        return self.result()
    def result(self): 
        self.numerator = (self.numerator1*self.denominator2)+(self.numerator2*self.denominator1) 
        self.denominator = (self.denominator1*self.denominator2) 
        from fractions import Fraction
        self.ans = Fraction(self.numerator,self.denominator)
        return self.ans 


# obj = Solution()

# result = obj.addFraction(2, 3, 3, 4)

# print(result)      
        