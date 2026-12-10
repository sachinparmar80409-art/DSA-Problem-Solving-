# Finding the absolute value of a given number using Python's built-in abs() function.

class Solution:
    def absolute(self, n):
        self.n = n 
        return self.absolute_value()
        
        
    def absolute_value(self): 
        absolute_value = abs(self.n)
        return absolute_value
