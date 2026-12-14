class Solution:
    def oppositeFaceOfDice(self, n):
        self.n= n 
        return self.result()
    def result(self): 
        self.opposite_number = 7 - self.n
        return self.opposite_number    
