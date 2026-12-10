# Calculate the sum of two numbers under modulo M

class Solution:
    def sumUnderModulo(self, a: int, b: int, M: int) -> int:
        self.a = a 
        self.b = b 
        self.M = M
        return self.sumModulo()
    def sumModulo(self): 
        calculation = (self.a + self.b ) % self.M 
        return calculation     


